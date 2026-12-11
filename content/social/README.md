# Social texts

One file per post, named like the post: `content/social/<slug>.md`. It is reviewed in the
same PR as the post. Once the post is published (`status` is not `draft` or `scheduled`)
and live on kirillorlov.pro, `.github/workflows/social.yml` posts each section exactly as
written.

To schedule a post, give it `status: scheduled` and date it (file name and `date:`) for the
day it should go out, then merge it any time before. The site leaves it out until then. On
that day from 09:00 Berlin time, the workflow removes the status line in a "Publish <slug>"
commit, GitImage builds the site from it, and the announcements go out once the post is
live. The file format:

```
Notes before the first section are ignored.

## telegram
Russian text for the Telegram channel, posted exactly as written. Links are written
inline as [words](https://...). It must link the post itself (https://kirillorlov.pro/blog/<slug>),
or it is not sent. The post's images go along as a photo or an album (up to 10), with
the text as the caption; a post without images, or a text over 1024 characters, goes
out as a plain message with the post as the preview card.

## linkedin
English text for LinkedIn, posted exactly as written. LinkedIn has no clickable words:
write plain URLs. It must link the post itself too, e.g. "More details on my website:
<url>", or it is not sent. The post's images are uploaded and shown with the text (one
image, or a gallery of up to 20) with their alt text; a post without images goes out
with the post as the link card under the text.
```

Each text is read in the channel, away from the post: refer to the site as "my site" or
"my personal website", never "this blog" or "this post".

## Standalone posts

A channel post with no blog post behind it (a thought, a link roundup) is a social file
whose slug has no `content/blog/<slug>.md`, starting with:

```
---
standalone: true
---
```

Its texts need no link to a post. It goes out as text only, without a preview card, unless
its notes (before the first section) show images as `![alt](/img/...)`: those go along like
a post's images, once the site serves them.
It is posted on merge; add `status: scheduled` and `date: YYYY-MM-DD` to post it on that
date from 09:00 Berlin time, or `status: draft` to hold it back.

Leave a section out to skip that channel. After posting, the workflow commits
`<slug>.posted.json` with the links; delete an entry there to post again.

Check the texts before merging:

```bash
python3 scripts/publish-social.py --dry-run
```

(it only lists posts that are no longer drafts.)
