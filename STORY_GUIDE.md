# Story guide: "In This Town" Shorts

## What works (researched Dec 2026 from breakout Reels, TikToks and Shorts)
- Line one states a strange town rule: "In this town, every lie puts a brick in your backpack."
- Then the narrator is the exception: "Except me." / "Mine was different."
- A problem with a deadline or a cost, then a clever twist, then a moral or a cliffhanger.
- First-person narrator, short sentences, 30-55 seconds, ending with a cliffhanger or a question
  that leaves the viewer thinking (never ask them to comment, like or subscribe).
- Proven rule families: money/levels/counters over heads; physical consequences (lies → bricks,
  rudeness → shrink); everyone-has-X-except-me; town divided in two; one strange law
  (finders keepers, no one sleeps, one tree); time limits (24 hours to…).

## Hard rules
- Original characters and town only. Never use the words Roblox, Robux, or any real game's name
  anywhere: not in the video, title, description, tags or hashtags (that is misleading metadata).
- Videos are uploaded as made for kids: no comment requests, no "subscribe" begging, no links.
- Kid-safe: no romance, no gore, no bullying presented as good, no dangerous stunts kids could
  copy, no fake giveaways, no "free Robux".
- Never repeat a rule already in `stories/`. Change setting, mood and main character every time.
- 6-9 scenes, about 90-140 spoken words in total.

## story.json schema
```json
{
  "slug": "NNN-short-slug",
  "title": "In This Town, <Rule>… Except Me 😳 #shorts",   // <= 100 chars
  "description": "2-3 lines + a comment question + 3-5 hashtags",
  "tags": ["in this town", "animated story", "..."],
  "mood": "upbeat | mysterious | sad | epic | funny",
  "hook_text": "In this town, <rule>",                        // big yellow banner on scene 1
  "cast": {
    "mc": {"shirt": "#hex", "pants": "#hex", "skin": "#hex", "hair": "#hex",
           "hat": "cap|crown|tophat (optional)", "hat_color": "#hex", "size": 1.0,
           "logo": "coin|heart|star|brick|gem|crown (optional chest icon)"}
  },
  "scenes": [
    {
      "text": "Narration for this scene (also used as the captions).",
      "setting": "street | park | school | classroom | house | shop | town_square | forest",
      "time": "day | sunset | night | dawn",
      "label": "optional sign text for shop/school/town_square/classroom",
      "camera": "static | zoom_in | zoom_out | close | pan_left | pan_right | shake",
      "sfx": "none | ding | whoosh | boom | pop | sad | gasp",
      "on_screen": "optional big banner text for this scene",
      "pause": 0.25,
      "actors": [
        {"who": "mc", "x": 0.5, "to_x": 0.8,
         "action": "idle | walk | run | jump | cheer | wave | point | sad | give | shake",
         "mood": "happy | sad | shocked | angry | neutral | smirk",
         "scale": 1.0, "flip": false,
         "above": {"icon": "coin|heart|star|brick|gem|skull|clock|crown|none", "text": "412"}}
      ],
      "props": [
        {"type": "rain", "icon": "coin", "count": 30},
        {"type": "sign", "x": 0.2, "text": "RENT: 50"},
        {"type": "heart", "x": 0.3, "y": 0.5, "size": 34}
      ]
    }
  ]
}
```

## Layout tips
- 1-4 actors per scene; x between 0.12 and 0.88, at least 0.18 apart.
- Main character usually at x 0.5 with `camera: close` for emotional beats.
- `walk`/`run` move from `x` to `to_x` over the scene.
- Use `above` counters to make the town rule visible. That is the whole visual hook.

## 3D engine vocabulary (story3d.json)
- sets: street, interior (living room), park, school, shops, classroom
- time: day, sunset, dawn, night
- actions: idle, walk, run, sad, point, laugh, fix (kneel/work), shock, give, cheer, talk, wave
- expressions: neutral, happy, sad, shocked, angry, smirk (talk/blink/laugh are automatic)
- camera presets: wide_push, close, extreme_close, track, low_hero, orbit, over_shoulder (+other), group
- props: bike, box;  counter_icon: coin, clock, heart, star, people
- Rotate sets: never use the same set + time for two episodes in a row.
