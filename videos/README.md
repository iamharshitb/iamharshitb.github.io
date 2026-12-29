# Videos page

Public page: https://iamharshit.com/videos/

- New public videos on the YouTube channel appear by themselves within about six hours. To do it now: Actions > Update videos page > Run workflow.
- A video that is deleted or made private or unlisted on YouTube disappears from the page the same way.
- To keep a public video off the page, add `"hide": true` to it in `videos.json`.
- To add an Instagram or LinkedIn link to a video, add `"instagram": "https://..."` or `"linkedin": "https://..."` to it.
- `thumbs/<YouTube id>.jpg` is optional. If it is there, add `"thumb": true` to the video; otherwise YouTube's own thumbnail is used.
- Another show: add its videos by hand with its name in `"show"`. As soon as one is there, the page groups the videos by show. `"shows": {"<name>": "<one line about it>"}` at the top of `videos.json` sets the order and the line under each name, and `"intro"` replaces the sentence at the top of the page.
- A video that is only on LinkedIn or Instagram: `{"id": "<short-name>", "title": "...", "date": "YYYY-MM-DD", "kind": "long" or "short" (upright), "show": "...", "youtube": false, "linkedin": "https://...", "thumb": true}` plus its picture in `thumbs/<short-name>.jpg`. Clicking it opens the post.

This repository is public. Scripts, credits, licences and video files do not belong here.
