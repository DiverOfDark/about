# Social texts

One file per post, named like the post: `content/social/<slug>.md`. It is reviewed in the
same PR as the post. Once the post is published (`status` is not `draft`, and its `date` is
today or earlier, Berlin time) and live on kirillorlov.pro, `.github/workflows/social.yml`
posts each section exactly as written.

To schedule a post, date it in the future and merge it any time before: the site leaves it
out until that day, the daily CI build at 08:00 UTC deploys it on its date, and the
announcements follow right after that build. The file format:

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

Leave a section out to skip that channel. After posting, the workflow commits
`<slug>.posted.json` with the links; delete an entry there to post again.

Check the texts before merging:

```bash
python3 scripts/publish-social.py --dry-run
```

(it only lists posts that are no longer drafts.)
