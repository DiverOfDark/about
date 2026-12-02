import fs from "node:fs";
import path from "node:path";
import { marked } from "marked";

export const SITE_URL = "https://kirillorlov.pro";

const POSTS_DIR = path.join(process.cwd(), "content", "blog");

export type Post = {
  slug: string;
  title: string;
  date: string;
  summary: string;
  html: string;
  minutes: number;
};

export type PostTeaser = Pick<Post, "slug" | "title" | "summary"> & { dateLabel: string };

function parseFrontMatter(raw: string): { meta: Record<string, string>; body: string } {
  const match = /^---\n([\s\S]*?)\n---\n?/.exec(raw);
  if (!match) return { meta: {}, body: raw };
  const meta: Record<string, string> = {};
  for (const line of match[1].split("\n")) {
    const kv = /^([A-Za-z][\w-]*):\s*(.*)$/.exec(line);
    if (kv) meta[kv[1]] = kv[2].trim().replace(/^(["'])(.*)\1$/, "$2");
  }
  return { meta, body: raw.slice(match[0].length) };
}

// Drafts and future-dated posts render in `next dev` only, so a post can be previewed
// before it is published.
const showUnpublished = process.env.NODE_ENV !== "production";

// A post goes live at 09:00 Berlin time on its date. The site is static and GitImage
// rebuilds it only on a new commit, so on that morning the "Announce posts" workflow
// (.github/workflows/social.yml) pushes an empty commit to make it appear.
export const RELEASE_HOUR = 9;

function berlinNow(): { date: string; hour: number } {
  const parts = new Intl.DateTimeFormat("en-CA", {
    timeZone: "Europe/Berlin", year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", hourCycle: "h23",
  }).formatToParts(new Date());
  const get = (type: string) => parts.find((p) => p.type === type)?.value ?? "";
  return { date: `${get("year")}-${get("month")}-${get("day")}`, hour: Number(get("hour")) };
}

function isPublished(meta: Record<string, string>): boolean {
  if (meta.status === "draft") return false;
  const now = berlinNow();
  const date = meta.date ?? "";
  return date < now.date || (date === now.date && now.hour >= RELEASE_HOUR);
}

export function getPosts(): Post[] {
  if (!fs.existsSync(POSTS_DIR)) return [];
  return fs
    .readdirSync(POSTS_DIR)
    .filter((file) => file.endsWith(".md"))
    .map((file) => {
      const { meta, body } = parseFrontMatter(fs.readFileSync(path.join(POSTS_DIR, file), "utf8"));
      return { file, meta, body };
    })
    .filter(({ meta }) => showUnpublished || isPublished(meta))
    .map(({ file, meta, body }) => ({
      // The file name, date included, is the URL: /blog/2026-11-13-some-title
      slug: file.replace(/\.md$/, ""),
      title: meta.title ?? file,
      date: meta.date ?? "",
      summary: meta.summary ?? "",
      html: marked.parse(body, { async: false }),
      minutes: Math.max(1, Math.round(body.split(/\s+/).length / 220)),
    }))
    .sort((a, b) => b.date.localeCompare(a.date));
}

export function getPost(slug: string): Post | undefined {
  return getPosts().find((post) => post.slug === slug);
}

export function formatDate(date: string): string {
  const parsed = new Date(`${date}T00:00:00Z`);
  if (Number.isNaN(parsed.getTime())) return date;
  return parsed.toLocaleDateString("en-GB", {
    day: "numeric",
    month: "long",
    year: "numeric",
    timeZone: "UTC",
  });
}

export function getTeasers(): PostTeaser[] {
  return getPosts().map(({ slug, title, summary, date }) => ({ slug, title, summary, dateLabel: formatDate(date) }));
}
