# Maplewick Autopilot

Internal production tool for the YouTube channel **Maplewick Stories**
(https://www.youtube.com/@maplewickshorts): original 3D animated "In this town" story Shorts.

**[Privacy Policy](PRIVACY.md)** · **[Terms of Service](TERMS.md)** · Uses YouTube API Services ·
[YouTube Terms of Service](https://www.youtube.com/t/terms) ·
[Google Privacy Policy](https://policies.google.com/privacy)

## What it does
1. **Write**: an original story script, hook, title and thumbnail text (`stories/`, `STORY_GUIDE.md`).
2. **Produce**: renders the story in 3D with Blender, an AI narrator voice, an original musical
   score, sound effects and subtitles (`engine3d/`).
3. **Check**: preview stills of every shot, frame and loudness checks before anything is published.
4. **Upload**: uploads to the owner's own channel with the YouTube Data API, sets the thumbnail and
   made-for-kids status, and schedules the publish time (`engine/upload.py`).
5. **Learn**: reads view/like counts of the owner's own videos to plan better stories (`engine/stats.py`).

## YouTube API usage
| Endpoint | Purpose |
|---|---|
| `videos.insert` | upload the owner's finished Short (private + `publishAt` schedule) |
| `thumbnails.set` | attach the episode thumbnail |
| `videos.list`, `channels.list` (`mine=true`) | read statistics of the owner's own videos |

OAuth scopes: `youtube.upload`, `youtube.readonly`. Only the channel owner signs in. Credentials are
kept in private environment settings, never in this repository.
