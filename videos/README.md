# Videos page

Public page: https://iamharshit.com/videos/

- New public videos on the YouTube channel appear by themselves within about six hours. To do it now: Actions > Update videos page > Run workflow.
- A video that is deleted or made private or unlisted on YouTube disappears from the page the same way.
- To keep a public video off the page, add `"hide": true` to it in `videos.json`.
- To add an Instagram or LinkedIn link to a video, add `"instagram": "https://..."` or `"linkedin": "https://..."` to it.
- `thumbs/<YouTube id>.jpg` is optional. If it is there, add `"thumb": true` to the video; otherwise YouTube's own thumbnail is used.

This repository is public. Scripts, credits, licences and video files do not belong here.
