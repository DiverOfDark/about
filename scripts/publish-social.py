#!/usr/bin/env python3
"""Announce published blog posts on Telegram and LinkedIn, once each.

A post is announced when all of these hold:
  - content/blog/<slug>.md exists and its status is not "draft" or "scheduled";
  - content/social/<slug>.md exists, with a "## telegram" and/or "## linkedin" section
    (both texts link the post themselves: telegram as [words](url), linkedin as a plain URL);
  - content/social/<slug>.posted.json has no entry for that channel yet;
  - https://kirillorlov.pro/blog/<slug> answers 200 (the deploy is done).

A standalone post is a channel post with no blog post behind it: content/social/<slug>.md
starts with a "standalone: true" front matter and has no content/blog/<slug>.md. It goes
out as text only, on merge, or with "status: scheduled" and "date:" on that date from
09:00 Berlin time ("status: draft" holds it back). Its texts need no link to a post.
Images written in its notes, ![alt](/img/...), go along like a post's: they must be in
public/ and are served by the site, so it waits until they answer 200.

The texts are posted exactly as written in the social file, which is reviewed in
the same PR as the post. On Telegram, the post's images go along: one image is sent
as a photo and several as an album (up to 10), with the text as the caption. A text
longer than a caption may be (1024 characters) goes out as a plain message instead,
with the post as the preview card. On LinkedIn, the images are uploaded and posted
with the text (one image, or a gallery of up to 20), with their alt text; a post
without images, or an upload LinkedIn refuses, goes out with the post as the link card. After each successful post the channel is recorded in
<slug>.posted.json right away, so a rerun never posts twice.

Environment (a channel without its credentials is skipped with a warning):
  TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID
  LINKEDIN_TOKEN, LINKEDIN_PERSON_URN, LINKEDIN_TOKEN_EXPIRES (YYYY-MM-DD, for the warning)
  LINKEDIN_VERSION   LinkedIn API version, YYYYMM (default: the month two months back)
  DEPLOY_TIMEOUT     seconds to wait for post URLs, shared by all posts in a run (default 2400)

Usage: publish-social.py [--dry-run] [--no-wait]
       publish-social.py --release   publish the scheduled posts that are due: dated before
                                     today, or today from 09:00 Berlin time. Removes their
                                     "status: scheduled" line and prints their slugs; the
                                     workflow commits that, and GitImage builds the commit.
"""
import argparse
import datetime as dt
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BLOG = ROOT / "content" / "blog"
SOCIAL = ROOT / "content" / "social"
SITE = "https://kirillorlov.pro"


RELEASE_HOUR = 9  # Berlin time, on the post's date
UNPUBLISHED = ("draft", "scheduled")


def berlin_now() -> dt.datetime:
    try:
        from zoneinfo import ZoneInfo
        return dt.datetime.now(ZoneInfo("Europe/Berlin"))
    except Exception:  # no tz database: UTC is at most two hours off
        return dt.datetime.now(dt.timezone.utc)


def is_due(meta: dict, now: dt.datetime | None = None) -> bool:
    """A scheduled post whose time has come: dated before today, or today from 09:00 Berlin."""
    now = now or berlin_now()
    date, today = meta.get("date", ""), now.date().isoformat()
    return meta.get("status") == "scheduled" and (date < today or (date == today and now.hour >= RELEASE_HOUR))


def release_due(now: dt.datetime | None = None) -> list[str]:
    """Publish the due scheduled posts: drop their status line, like every published post."""
    released = []
    for post in sorted(BLOG.glob("*.md")):
        if is_due(front_matter(post), now):
            text = post.read_text()
            new = re.sub(r"\A(---\n(?:.*\n)*?)status:[ \t]*[\"']?scheduled[\"']?[ \t]*\n", r"\1", text, count=1)
            if new != text:
                post.write_text(new)
                released.append(post.stem)
    return released


def default_linkedin_version(today: dt.date | None = None) -> str:
    """The month two months back, as YYYYMM.

    LinkedIn ships a version every month and keeps each one for about a year, so this
    is always released and stays active. A fixed value stops working once it is sunset
    (202510 did on 2026-11-22: 426 NONEXISTENT_VERSION).
    """
    today = today or dt.date.today()
    months = today.year * 12 + today.month - 1 - 2
    return f"{months // 12}{months % 12 + 1:02d}"


LINKEDIN_VERSION = os.environ.get("LINKEDIN_VERSION") or default_linkedin_version()
CHANNELS = ("telegram", "linkedin")


def log(msg: str) -> None:
    print(msg, flush=True)


def warn(msg: str) -> None:
    # GitHub Actions shows ::warning:: lines on the run summary.
    print(f"::warning::{msg}", flush=True)


def front_matter(path: Path) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", path.read_text(), re.S)
    meta = {}
    for line in (m.group(1) if m else "").splitlines():
        kv = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
        if kv:
            meta[kv.group(1)] = re.sub(r'^(["\'])(.*)\1$', r"\2", kv.group(2).strip())
    return meta


def social_texts(path: Path) -> dict:
    """Sections "## telegram" and "## linkedin"; anything before the first one is notes."""
    texts, current = {}, None
    for line in path.read_text().splitlines():
        h = re.match(r"^##\s+(\w+)\s*$", line)
        if h:
            current = h.group(1).lower()
            texts[current] = []
        elif current:
            texts[current].append(line)
    return {k: "\n".join(v).strip() for k, v in texts.items() if k in CHANNELS and "\n".join(v).strip()}


def request(method: str, url: str, body=None, headers=None, form=False):
    data = None
    headers = dict(headers or {})
    if body is not None:
        if form:
            data = urllib.parse.urlencode(body).encode()
            headers["Content-Type"] = "application/x-www-form-urlencoded"
        else:
            data = json.dumps(body).encode()
            headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read()
            return r.status, dict(r.headers), (json.loads(raw) if raw.strip() else None)
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace")[:500]
        raise RuntimeError(f"{method} {url.split('?')[0]} -> {e.code}: {detail}") from None


def wait_for_deploy(url: str, deadline: float) -> bool:
    """Poll until the URL answers 200 or the run-wide deadline passes (always checks once)."""
    while True:
        try:
            with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=15) as r:
                if r.status == 200:
                    return True
        except (urllib.error.URLError, TimeoutError):
            pass
        if time.time() > deadline:
            return False
        log(f"  waiting for {url} ...")
        time.sleep(30)


# --- Telegram -------------------------------------------------------------

MD_LINK = re.compile(r"\[([^\]\n]+)\]\((https?://[^)\s]+)\)")


def telegram_text(text: str, url: str | None) -> str:
    """The text exactly as written, HTML-escaped; [words](https://...) becomes a link.

    Nothing is added: the author writes the link to the post into the text. A text
    without it is refused, so a forgotten link cannot go out.
    """
    if url and url not in text:
        raise ValueError(f"the telegram text has no link to {url}; add one, e.g. [Новый пост]({url})")
    return MD_LINK.sub(lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', html.escape(text, quote=False))


MD_IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)")
# Code spans and fenced blocks only show the syntax (as the README does); they are not images.
MD_CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)
CAPTION_LIMIT = 1024  # Telegram counts the caption after parsing, in UTF-16 units
ALBUM_LIMIT = 10


def post_images(post: Path) -> list[tuple[str, str]]:
    """(absolute URL, alt text) of the images in the post body, in order, without repeats."""
    images = []
    for alt, src in MD_IMAGE.findall(MD_CODE.sub("", post.read_text())):
        src = src if src.startswith(("http://", "https://")) else SITE + "/" + src.lstrip("/")
        if src not in [s for s, _ in images]:
            images.append((src, alt))
    return images


def caption_length(html_text: str) -> int:
    visible = html.unescape(re.sub(r"<[^>]+>", "", html_text))
    return len(visible.encode("utf-16-le")) // 2


def telegram_request(text: str, url: str | None, images: list[str]) -> tuple[str, dict]:
    """The Bot API method and body: photo, album, or a plain message with the post as preview.

    A standalone post (url None) goes out as a plain message without a preview card.
    """
    chat = os.environ.get("TELEGRAM_CHAT_ID", "")
    body = telegram_text(text, url)
    images = images[:ALBUM_LIMIT]
    if images and caption_length(body) <= CAPTION_LIMIT:
        if len(images) == 1:
            return "sendPhoto", {"chat_id": chat, "photo": images[0], "caption": body, "parse_mode": "HTML"}
        media = [{"type": "photo", "media": src} for src in images]
        media[0].update(caption=body, parse_mode="HTML")
        return "sendMediaGroup", {"chat_id": chat, "media": media}
    preview = {"url": url, "prefer_large_media": True} if url else {"is_disabled": True}
    return "sendMessage", {"chat_id": chat, "text": body, "parse_mode": "HTML", "link_preview_options": preview}


def post_telegram(text: str, url: str | None, images: list[str]) -> str:
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    method, body = telegram_request(text, url, images)
    try:
        _, _, res = request("POST", f"https://api.telegram.org/bot{token}/{method}", body)
    except RuntimeError as e:
        if method == "sendMessage":
            raise
        # Telegram fetches the images itself and refuses some (size, format); the text matters more.
        warn(f"telegram {method} failed, sending the text without images: {e.args[0].split(token)[-1][:300]}")
        method, body = telegram_request(text, url, [])
        _, _, res = request("POST", f"https://api.telegram.org/bot{token}/{method}", body)
    msg = res["result"][0] if isinstance(res["result"], list) else res["result"]
    username = (msg.get("chat") or {}).get("username")
    return f"https://t.me/{username}/{msg['message_id']}" if username else f"message {msg['message_id']}"


# --- LinkedIn -------------------------------------------------------------

def linkedin_text(text: str, url: str | None) -> str:
    """Posts API "little text": these characters must be escaped or the text is cut.

    LinkedIn shows URLs as they are, so a [words](url) link would go out literally.
    Nothing is added: the author writes the link to the post into the text, or it is refused.
    """
    if MD_LINK.search(text):
        raise ValueError("the linkedin text has a [words](url) link; LinkedIn shows those literally, write the plain URL")
    if url and url not in text:
        raise ValueError(f"the linkedin text has no link to {url}; add one, e.g. \"More details on my website: {url}\"")
    return re.sub(r"([\\|{}@\[\]()<>#*_~])", r"\\\1", text)


LINKEDIN_GALLERY_LIMIT = 20
LINKEDIN_ALT_LIMIT = 4086


def linkedin_headers() -> dict:
    return {
        "Authorization": f"Bearer {os.environ['LINKEDIN_TOKEN']}",
        "LinkedIn-Version": LINKEDIN_VERSION,
        "X-Restli-Protocol-Version": "2.0.0",
    }


def linkedin_upload_image(src: str) -> str:
    """Upload one image from the site to LinkedIn; returns its urn:li:image."""
    with urllib.request.urlopen(src, timeout=30) as r:
        data = r.read()
    _, _, res = request("POST", "https://api.linkedin.com/rest/images?action=initializeUpload",
                        {"initializeUploadRequest": {"owner": os.environ["LINKEDIN_PERSON_URN"]}},
                        headers=linkedin_headers())
    upload_url, urn = res["value"]["uploadUrl"], res["value"]["image"]
    # urllib labels a body without a Content-Type as a web form, and LinkedIn answers 400 to that.
    put = urllib.request.Request(upload_url, data=data, method="PUT",
                                 headers={"Authorization": linkedin_headers()["Authorization"],
                                          "Content-Type": "application/octet-stream"})
    try:
        urllib.request.urlopen(put, timeout=60).close()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"upload of {src} -> {e.code}: {e.read().decode(errors='replace')[:300]}") from None
    # LinkedIn processes the upload before a post may use it; wait a little for that.
    for _ in range(12):
        _, _, img = request("GET", f"https://api.linkedin.com/rest/images/{urllib.parse.quote(urn, safe='')}",
                            headers=linkedin_headers())
        if (img or {}).get("status") == "AVAILABLE":
            break
        time.sleep(5)
    return urn


def linkedin_content(url: str | None, title: str, summary: str, images: list[tuple[str, str]],
                     upload=None) -> dict | None:
    """One image, a gallery, (no images) the post as a link card, or None: text only."""
    images = images[:LINKEDIN_GALLERY_LIMIT]
    if not images:
        return {"article": {"source": url, "title": title, "description": summary}} if url else None
    upload = upload or linkedin_upload_image
    items = [{"id": upload(src), "altText": alt[:LINKEDIN_ALT_LIMIT]} for src, alt in images]
    return {"media": items[0]} if len(items) == 1 else {"multiImage": {"images": items}}


def post_linkedin(text: str, url: str | None, title: str, summary: str, images: list[tuple[str, str]]) -> str:
    def create(content: dict | None):
        body = {
            "author": os.environ["LINKEDIN_PERSON_URN"],
            "commentary": linkedin_text(text, url),
            "visibility": "PUBLIC",
            "distribution": {"feedDistribution": "MAIN_FEED", "targetEntities": [], "thirdPartyDistributionChannels": []},
            "lifecycleState": "PUBLISHED",
            "isReshareDisabledByAuthor": False,
        }
        if content:
            body["content"] = content
        return request("POST", "https://api.linkedin.com/rest/posts", body, headers=linkedin_headers())

    article = linkedin_content(url, title, summary, [])
    try:
        status, headers, _ = create(linkedin_content(url, title, summary, images))
    except (RuntimeError, urllib.error.URLError, KeyError) as e:
        # Only a refused upload or post gets here, so nothing was posted yet: the text matters more.
        if not images:
            raise
        warn(f"linkedin post with images failed, posting with the link card: {e}")
        status, headers, _ = create(article)
    urn = next((v for k, v in headers.items() if k.lower() == "x-restli-id"), None)
    return f"https://www.linkedin.com/feed/update/{urn}/" if urn else f"created ({status})"


def linkedin_expiry_warning() -> None:
    exp = os.environ.get("LINKEDIN_TOKEN_EXPIRES")
    if not exp:
        return
    days = (dt.date.fromisoformat(exp) - dt.date.today()).days
    if days < 10:
        warn(f"LinkedIn token expires in {days} days ({exp}): run scripts/linkedin-auth.py")


# --- main -----------------------------------------------------------------

def has_credentials(channel: str) -> bool:
    need = {"telegram": ("TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID"),
            "linkedin": ("LINKEDIN_TOKEN", "LINKEDIN_PERSON_URN")}[channel]
    return all(os.environ.get(n) for n in need)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="print what would be sent, send nothing")
    ap.add_argument("--no-wait", action="store_true", help="do not wait for the post URL")
    ap.add_argument("--release", action="store_true", help="publish the scheduled posts that are due")
    a = ap.parse_args()
    if a.release:
        for slug in release_due():
            print(slug)
        return 0
    timeout = int(os.environ.get("DEPLOY_TIMEOUT") or 2400)
    # One wait budget for the whole run, so a post that never goes live cannot use up
    # the job's time before later posts are checked; after it, each URL is tried once.
    deadline = time.time() + timeout
    linkedin_expiry_warning()

    failed = False
    for social in sorted(SOCIAL.glob("*.md")):
        if social.name == "README.md":
            continue
        slug = social.stem
        post = BLOG / f"{slug}.md"
        own = front_matter(social)
        standalone = own.get("standalone") == "true"
        if standalone and post.exists():
            warn(f"{social.name}: standalone, but there is a post {post.name}; remove one of them")
            failed = True
            continue
        if not standalone and not post.exists():
            warn(f"{social.name}: no post {post.name}")
            continue
        # A standalone post's schedule is its own: nothing to release on the site, it
        # simply goes out once due, and keeps its status line.
        meta = own if standalone else front_matter(post)
        if meta.get("status") == "draft":
            continue
        if meta.get("status") == "scheduled" and not (standalone and is_due(meta)):
            log(f"{slug}: scheduled for {meta.get('date')}, {RELEASE_HOUR}:00 Berlin time")
            continue
        state_file = SOCIAL / f"{slug}.posted.json"
        state = json.loads(state_file.read_text()) if state_file.exists() else {}
        todo = {c: t for c, t in social_texts(social).items() if c not in state}
        if not todo:
            continue

        url = None if standalone else f"{SITE}/blog/{slug}"
        images = post_images(social if standalone else post)
        log(f"{slug}: to post on {', '.join(todo)}")
        if a.dry_run:
            for channel, text in todo.items():
                try:
                    if channel == "telegram":
                        method, body = telegram_request(text, url, [s for s, _ in images])
                        pics = [m["media"] for m in body["media"]] if "media" in body else [body["photo"]] if "photo" in body else []
                        caption = body["media"][0]["caption"] if "media" in body else body.get("caption") or body["text"]
                        shown = f"[{method}] {' '.join(pics)}\n{caption}"
                    else:
                        content = linkedin_content(url, meta.get("title", slug), meta.get("summary", ""), images,
                                                   upload=lambda src: f"<upload {src}>") or {"text only": None}
                        kind = next(iter(content))
                        shown = f"[{kind}] " + " ".join(
                            f"{i['id']} (alt: {i['altText'][:40]}...)" for i in content.get("multiImage", {}).get("images", [content.get("media")]) if i
                        ) + "\n" + linkedin_text(text, url)
                except ValueError as e:
                    warn(f"{slug}: {e}")
                    failed = True
                    continue
                log(f"--- {channel} ---\n{shown}\n")
            continue
        waits = [url] if url else [src for src, _ in images]
        pending = [u for u in waits if not a.no_wait and not wait_for_deploy(u, deadline)]
        if pending:
            warn(f"{slug}: {pending[0]} is not live yet; will retry on the next run")
            failed = True
            continue

        for channel, text in todo.items():
            if not has_credentials(channel):
                warn(f"{slug}: no credentials for {channel}, skipped")
                continue
            try:
                if channel == "telegram":
                    link = post_telegram(text, url, [s for s, _ in images])
                else:
                    link = post_linkedin(text, url, meta.get("title", slug), meta.get("summary", ""), images)
            except Exception as e:  # one channel failing must not block the other
                warn(f"{slug}: {channel} failed: {e}")
                failed = True
                continue
            state[channel] = {"at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "link": link}
            state_file.write_text(json.dumps(state, indent=2) + "\n")
            log(f"  {channel}: {link}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
