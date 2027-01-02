# Atlas of Why: production runbook

## Upload everything ahead (owner's request, 2026-12-26) - READ FIRST
The owner wants every finished video uploaded and scheduled now, not on its release day. This replaces the older "upload today's two" step.
Daily run order:
1. `python3 engine_atlas/upload_all.py` - uploads all rows marked `ready`, each at its own row's time (skips nothing else; hold a video with `--skip <dir>`).
2. `python3 engine_atlas/caption_queue.py` - adds missing subtitle tracks, earliest release first, with what is left of the 10,000 daily units (400 each, about 23 a day). On days with more than 10 uploads, run uploads first.
3. Channel comments (50 units) on videos that went public since the last run; keep units for them with `--keep 150` in step 2.
4. Views log, viewer comments, notes, commit, push.
Uploads have their own limit (100 a day) and no longer use the 10,000 units; each upload still costs about 102 for cover, playlist and checks.

- 2026-12-27: every finished video is uploaded and scheduled through Feb 1 22:00 UTC (78 checked on YouTube: times, processed, not made for kids, 2 Shorts every day). Captions: about 360 tracks still to add, ~20 a day, earliest release first.
- 093-106 (Feb 2-8): scripts, translations and previews done, facts checked online or calculated. After the credit reset (2027-01-04 09:14 UTC) add them to queue.txt as `<dir> short`, render, review, mark `ready`.
- EXTRA TEST (owner's request 2026-12-28): 121-124 are "what if ... every country" Shorts (about 55 s, satellite maps, free Kokoro voice, queue mode `short-free`), one EXTRA a day at 18:00 UTC on Dec 29, Dec 31, Jan 2 and Jan 3 (days without a long video, so no day passes the 3-video limit), only these four; after that back to 2 a day. They follow the format of @unreasonablemaps (median ~18,000 views; ours ~1,000), with our own questions. On Jan 5-6 compare their views at 48 h with the regular Shorts, and check that the regular 13:00/22:00 Shorts of Dec 29 - Jan 3 did not drop below those of Dec 24-28; report both to the owner. If they clearly win, propose this format for February (093-120).
- NEW YEAR EXTRA (owner's request 2026-12-30: "upload on 1st ... something new year ... new format"): 125-new-year-same-second goes public 2027-01-01 00:00 UTC, the moment it is about. That makes 4 videos on Jan 1; `max_per_day_on` in config.json allows it for that date only. The limit stays 3 on every other day.
- DAILY EXTRA (owner's request 2026-12-30: "keep making more videos one extra each day with the new style"): from Jan 4 one extra new-style Short every day at 18:00 UTC next to the two regular ones, until the owner says stop. On 2026-12-30 the owner asked for two extra that same day: 127 (18:00) and 130 (20:00), 5 videos, allowed for that date only. The others cover Jan 4-8, Jan 9-10 still need one each; keep at least a week ahead. Free voice, queue mode `short-free`. On a day with a long video (Jan 12, Jan 15) this makes 4 videos: add that date to `max_per_day_on`. Still report on Jan 5-6 if the regular Shorts drop. New map features: `high`, `shelf`, `zones`, `plane` (see engine_atlas/sat.py; fields built by build_levels.py).
- Real day and night: `"night"` in a sat spec (true sun position, NASA city lights), `"fire"` = fireworks, field `newyear` = time-zone wave. Free-voice pronunciation fixes: `SAY` in engine2d/produce.py.
- Satellite maps: spec `"flat": {..., "sat": {...}}`, see engine_atlas/sat.py; images in assets/geo/sat are made by build_sat.py (NASA GIBS Blue Marble, AWS Terrain Tiles).
- 107-120 (Feb 9-15): scripts, translations and previews done 2026-12-28, facts checked. Same steps as 093-106 after the credit reset; do 093-106 first. The owner confirmed 2 Shorts a day (2026-12-28); do not go to 3 without asking.
- Map data: `PTR` and `CDP` in extra_10m.json are detailed outlines of Point Roberts and the Canadian peninsula above it (colour them like USA and CAN at full opacity).
- 2026-12-28 (owner's request): 093-106 reworked for faster openings. Rules for every new Short from here: the surprise is spoken in line 1 (13 words at most) AND visible on the map from 0.0 s; line 2 adds a new fact, never repeats line 1; vary the opening wording; end on a question people can answer in a comment, not "did you know". Compare their views at 48-96 h with 065-092 (same narrator, old openings). After voicing check each is 15 s or longer (raise PAUSE if not).
- Before rendering any new Short run `python3 engine_atlas/label_check.py <numbers>`: it finds labels hidden under captions or the headline, or off the edge (a label that leaves during a camera pan is fine, e.g. 066 line 3).
- Sea-depth maps: `"shallow": (200 or 2000, colour, at, dur, outline or None[, out])` in a flat shot. The 200 m contour is NOT the ice-age coastline (sea level was ~120 m lower): always label it as sea depth.
- An uploaded video's picture and sound cannot be changed. If the Jan 21 voice verdict is REVERT, nothing scheduled needs changing: everything after Jan 18 already uses the original narrator.
- L007 and L008 facts confirmed 2026-12-26 (permafrost ~65%, railway 9,289 km, Siberia ~77%, Gobero ~200 graves, WMO 2012, NASA 27.7 Mt dust).

NEW CONTAINER (happened 2026-12-31): run `bash setup_atlas.sh` first (about 10 s: drawing library, free voice, flags in tools/flags). The YouTube sign-in file is lost with the container: send the owner a `reauth.py url` link. queue.sh skips videos already uploaded. `python3 engine_atlas/stats_public.py` shows views without a sign-in.

Channel UCuKGjBZCQPHlf1iKFh-iNAw ("Atlas of Why", the world explained with maps).
Target cadence: 2 Shorts a day (13:00 and 22:00 UTC) and 3 long-form videos a week (Mon/Wed/Fri 16:00 UTC).

## Daily YouTube quota (10,000 units, resets 00:00 Pacific)
| item | units |
|---|---|
| Short: upload 1600 + thumbnail 50 + playlist 50 + 2-4 caption tracks x400 | 2,500-3,300 |
| Long-form: upload 1600 + thumbnail 50 + playlist 50 + en captions 400 | 2,100 |
`engine_atlas/publish.py` keeps a ledger (`quota.jsonl`), keeps a 600-unit reserve and drops
caption languages before it would go over. Two Shorts plus one long-form fit in one day.
Upload scheduled videos 1-2 days ahead, so one missed day never breaks the cadence.

## Make one video
1. Research: every number needs a primary source (CIA Factbook, UN, national statistics). Put sources in meta.json.
2. Write `stories_atlas/<NNN-slug>/story.py` (spec-based shots, `engine_atlas/scenes.py`), `meta.json`, `i18n.json`.
   Shorts 20-30 s (hard max 35 s): hook in line 1, one core fact, payoff, closing question. Completion rate drives Shorts reach. Long-form 8-12 min: set `ATLAS_LANDSCAPE=1`.
3. `python3 engine2d/produce.py stories_atlas/<dir>/story.py --stage voice`, then `--preview`, and check the frames.
4. Run the render, audio and final stages. validate() must pass (−14 LUFS, length, resolution).
5. QA: copy the dir to `stories2d/<slug>/`, run `engine2d/qa.py`, write `work2d/<slug>/qa_judged.json`. You need ≥85 and no critical score below 7.
6. Cover: `engine2d/cover.py` gives `output/<slug>_thumb.png`.
7. Publish: `python3 engine_atlas/publish.py stories_atlas/<dir> --publish-at 2026-12-19T13:00:00Z`

## Rules
- No invented facts. Fiction is never labeled "true".
- Voice: ElevenLabs eleven_turbo_v2_5 (0.5 credit/char), narrator Eric. Reuse cached SFX.
- Multi-language audio tracks are Studio-only. Titles, descriptions and captions are localized via the API.

## Engagement
- After each video goes public, `python3 engine_atlas/comment.py` posts its closing question as a channel comment (50 units).
  The API cannot pin; the owner pins in Studio.


## Voice policy (2026-12-21, SUPERSEDED by the narrator test below)
- Shorts: ElevenLabs Eric (`NO_KOKORO_FALLBACK=1`).
- Long-forms: Eric while the monthly credits allow about one. Any other long-form is narrated **entirely** by the free Kokoro voice: `FORCE_KOKORO=1 ATLAS_LANDSCAPE=1`.
- Never mix voices inside one video.

## Measured voice cost (2026-12-24, corrects earlier estimates)
- `eleven_turbo_v2_5`: ~0.2 credits/character, so ~100 per Short and ~1,400 per 8-minute long-form.
- `eleven_multilingual_v2`: ~0.4 credits/character, so ~200 per Short and ~2,800 per long-form.
- 60 Shorts + 8 long-forms a month on the better model is ~34,000 of 40,000 credits. The free voice is not needed for budget reasons.

## Fact checks
- Look every claim up online before voicing. Do not write "checked" in a story file from memory.
- 048 and 050 were corrected on 2026-12-24 after a web check found errors.

## Narrator test and rollback rule (owner, 2026-12-24)
- New default narrator: George on `eleven_multilingual_v2` (set in `short_kit.py`). `NARRATOR = "eric"` in a story file gives the original voice.
- Test, Jan 12-18: new voice on Jan 12, 14, 16, 18; original voice on Jan 13, 15, 17. Both daily slots are covered on each side.
- Run `python3 engine_atlas/track_views.py` daily. From Jan 21, run it with `--ab`.
- **If views drop with the new voice, change back to the original one.** On REVERT, make `eric` the default and re-voice every unpublished new-voice video.
- Test one change at a time. Headline from the first frame (`HOOK`) comes after the voice result.
- Free Kokoro voice: no longer needed for budget. L006, L007 and L008 already use it.

## Web-checked on 2026-12-24
- Core claims looked up: 015-017, 019-022 (019: island count and width not confirmed; 020: Greater Perth share not confirmed), 023, 024, 026, 027, 034, 036, 037 (salinity multiple not confirmed), 042 (1953 deaths not confirmed), 045, 046, 049, 051-054, 058-060, 062-064 (055 river facts and 057's ancient closure not confirmed), and L004.
- Corrected: 030 (density), 048 (buoy), 050 (lake now stable), L004 (Dymaxion shape).
- Partly checked: L005 (Point Nemo, Bouvet, Tristan, Lenin bust).
- Checked 2026-12-25, held up: 018, 025, 028, 029, 031-033, 039 (salinity share not confirmed), 040 (pressure not confirmed), 044, 047 (11 countries by land, 13 with territorial waters).
- Checked 2026-12-26, held up: 035, 041, 043, 056, 061, L005, L006 (not confirmed: Wakhan size, first bridge claim), L007 (not confirmed: permafrost share of all Russia, railway length, Siberia land share), L008 (not confirmed: Gobero, Cave of Swimmers, 28 Mt dust figure).
- Corrected 2026-12-26: 038 (Nepal and China surveyed separately and announced the height together).
- Still to check: the 'not confirmed' items for L006 (Jan 1), L007 (Jan 12) and L008 (Jan 15).

## Labels and voices (2026-12-26)
- `scenes.py` pills now shrink to fit and use dark text on light colours. Shorts rendered before that with overflowing pills were re-rendered (025, 031, 034, 036, 038, 044, 052, 063, 064).
- Stories 019-049 now carry `NARRATOR = "eric"`, the voice they were recorded in. Without it a re-render would switch voice.
- TODO before Jan 23: draw Lake Erie as water in 074.

## Batch 065-078 (Jan 19-25), made 2026-12-25
- All facts looked up or calculated from map data before writing. Original narrator.
- New look: flat map, comparison line drawn at once, headline from the first frame (`HOOK`). Runs after the narrator test, so compare it with 051-064 as a separate change.
- If the narrator test says KEEP new voice, future batches switch; these can stay as they are.
- 2026-12-26: all nine re-renders reviewed from final frames; labels fit; QA 86.9-89.2.

## Paid promotion test (owner's budget: about 20 dollars, 2026-12-26)
- The owner starts and pays for it in YouTube Studio; never do this for them. Plan: L005 (video FTAQR6vrpA0, public Dec 30 16:00 UTC), goal Audience growth, US/UK/CA/AU, 10 dollars over 5 days, then decide on the other 10.
- Dec 31 message (with the sign-in link): remind the owner the video is public and can be promoted.
- Continue only if ad viewers average over 2 minutes and some subscribe. No Shorts promotion Jan 12-18 (voice test). Exclude L005's paid views when judging long-form performance.

## Character Shorts (test, from Dec 31)

`engine_atlas/chars.py`: spec key `chars` draws countries as characters (true outline, flag fill, eyes, arms, legs, speech bubble, hats); `flags` draws a flag on a pole. New flags: `FLAG_SVG=<flag-icons>/flags/4x3 python3 engine_atlas/chars.py <ISO3>`. The owner asked for two tests first: 133 (Dec 31 20:00) and 134 (Jan 1 18:00). Compare their views with the usual Shorts around Jan 3-4 before making more or switching the February batch.

### Swipe rate (from the owner, 2026-12-30)

The owner read 57% "stayed to watch" in Studio (2026-12-30, video not named). On 2026-12-31 the owner compared: the new-style Shorts 121, 127 and 130 have 70-90%, the old-style 026 (Amazon) only 55%. So the new style clearly holds people at the start; its views (1,130-1,330 after 7-33 h) are only a little higher, so next check average percentage viewed. Goal: about 70% (a creator's rule of thumb, not an official YouTube number). So the first second gets the most work: frame 0 shows ONE big subject filling the width (a character's face or a strong before/after), already moving or talking, plus the headline; no busy whole-world map as the first frame; the first visible change within 0.8 s. 133 and 134 use this. Ask the owner for the same number for 133 and 134 around Jan 3 and compare.

### Dynamic thumbnails (owner asked, 2026-12-30)

YouTube Studio feature, long videos only (public or unlisted; not Shorts), set up by hand on a computer, needs advanced features; there is no API. Help: support.google.com/youtube/answer/18997321. For every new long video, add two clearly different options `lNNNb` (characters) and `lNNNc` (one simple picture idea) to `engine_atlas/thumb_options.py`, run it, look at the result, and send the owner A, B and C on the day the video goes public. Let each run for at least 7 days. Next: L006 (Jan 1), L007 (Jan 12), L008 (Jan 15).

## PLAN FROM 2027-01-01 (owner: "5 shorts a day from now on, 3 in new format and two old, with 2 long videos a week") - replaces 4 a day
- Every day: 2 regular Shorts (13:00, 22:00 UTC) + 3 new-style ones (18:00, 20:00 and 00:00 UTC; the 00:00 slot starts Jan 2). `max_per_day_on` is 6 per UTC day through Feb 28 (5 Shorts + a long video), never more.
- 2 long videos a week at 16:00 UTC: L007 Jan 12, L008 Jan 15; still to make: one or two for Jan 4-10, two for Jan 18-24, two for Jan 25-31.
- New-style topics: follow the winners (owner: "follow the trend for most views one"). Best so far: the whole world map redrawn by ONE strange rule (127 nearest capital 2,202; 133 name length 1,693; 130 true size 1,608), with country characters reacting.
- The stop rule below still applies: its steps are now 5 -> 4 -> 3 -> 2 (drop the 00:00 one first, then 20:00).

## January 2027: 4 Shorts a day (owner, 2026-12-31)
Two regular Shorts (13:00, 22:00) plus two new-style ones (18:00, 20:00 UTC) every day until Jan 31. `config.json` max_per_day_on allows it for these dates only.
New-style Shorts must earn likes, comments and shares: country characters, a joke in every line, one real fact per line, and a last line people want to answer.
Write them with `engine_atlas/charkit.py` (see its docstring); free Kokoro voice.
**Stop rule (owner: "if you think the reach is hurting then stop"):** each daily run, compare regular Shorts at about 24 h with the usual 1,000-1,090.
If the median of the last 6 regular Shorts is under 800, go back to 3 a day (drop the 20:00 one); if it is still under 800 three days later, go back to 2. Tell the owner either way.
Nothing is lost by stopping: move the dropped Shorts to later dates.

Log: 2026-12-31 08:20 UTC: 133-149 and the other extras uploaded through Jan 12. Last 6 regular Shorts at 19 h or older: 906, 1062, 940, 1088, 1029, 1079 (median ~1045, fine). New-style: 121 1,336 (38 h), 127 1,491 (14 h), 130 1,337 (12 h). L006 default thumbnail is now option B (Chile character). 2027-01-01 07:46 UTC: 133 (first character Short) 1,693 views, 7 comments at 12 h; 127 2,202; 130 1,608; 125 1,065 (8 h); 122 1,023 (14 h); regular 027 1,082 (19 h), 028 484 (10 h, watch it). Viewers argued about OFFICIAL names (UK = 45 letters): idea for a part 2. Jan 13-31 still needs 38 new-style Shorts: write after 133-135 have about a day of views.

## MAP-RULE SERIES (from 2027-01-01)
The best performers are Shorts where ONE strange rule redraws the whole world map. Kit: `engine_atlas/rulekit.py` (`rule(shares(scores))` = countries grow and shrink, `rulers(set)` = nearest capital of a set in `assets/geo/sat/points.json`, `sea()` = nearest country owns the sea, `sized()` = characters in true relative size).
Data: `assets/geo/scores.json` (neighbors, gdp, coast, oil, births, airports), new ruler sets with `engine_atlas/build_rulers.py`, sea map with `engine_atlas/build_sea.py`. Previews: `engine_atlas/preview.py <out.png> <id>...` and `engine_atlas/preview_wide.py L009 <out prefix>`.
Hook: the colours must already be spreading in frame 0 (`rulers(Z, -0.75, 2.8)`). Keep the top of the map out of the picture. Made: 150-160 and long video L009. Left out on purpose: nuclear states, Taiwan, top-3 by area (war and politics).

Log: 2027-01-01 08:16 UTC: daily run done (captions, channel questions, views, comments read with `python3 engine_atlas/read_comments.py 40`). Nothing was `ready` to upload. Shorts 150-164 and L009 are in the render queue (151 re-rendering: captions were covered). 150 is due 2027-01-02 00:00 UTC: check, QA, cover and upload it by 23:30 UTC today. Next new-style ids: 165+ for 2027-01-14 20:00 onward (151 facts include Spain's 2026 title).

Log: 2027-01-01 09:20 UTC: 150-160 uploaded through Jan 12. In the render queue: L009 (Jan 5), 162, 161, 163-168 (Jan 13-15), L010 (Jan 8). Regions can be painted with `paint(("WA", R, "@word"))` in `rulekit.py`; outlines come from `engine_atlas/build_areas.py`; `med` is the seabed field for the Mediterranean only. Next new-style ids: 169+ for 2027-01-16 00:00 onward; look at the views of 150-152 first.

- 2027-01-01 12:00 UTC: L010 (QA 86.2) and Shorts 164-168 (88.5-90.8) passed and are `ready`; not uploaded, allowance used up. Run upload_all.py after 08:00 UTC Jan 2. L010 A/B/C thumbnails in thumbs/. New-style Shorts still needed from Jan 16 00:00 UTC (id 169+).

- 2027-01-01 14:40 UTC: owner asked for a 5th Short tonight: moved 163 to Jan 1 20:00 UTC; 167 takes Jan 14 00:00. Jan 15 20:00 UTC is now empty (fill with id 169+).

## Opening formula for new Shorts (owner sent a hook lesson, 2027-01-01) - use from id 169
Own words and ideas only; the lesson is about structure, so nothing is copied.
1. **Topic at once**: the rule is in the first half of line 1, spoken, drawn on the map and in the headline together.
2. **Lean in**: line 2 makes the viewer guess an obvious winner ("X has the most ... so X wins, right?").
3. **Snap back**: the next sentence, before about 8 s, breaks that guess with a true, calculated result ("No. X loses half its land.").
Already close to this: 150, 152, 155, 156, 161. Missing the guess-then-break: 164-168. Compare the stay rate of 169+ with those.

### DAILY HOOK-METHOD SHORT (owner, 2027-01-01: "add one video each day using this method but niche is ours")
- One EXTRA Short every day at **02:00 UTC** (7 AM PKT, 9 PM New York) from Jan 3: 6 Shorts a day in total. It always follows the three-step opening above; vary the wording of the break ("Nope", "Wrong", "Not even close", "Except...").
- `max_per_day_on` is 7 only on long-video days (Jan 5, 8, 12, 15; set the same for each later long-video date), otherwise 6.
- Filled: Jan 3-7 with reworked 164, 166, 167, 165, 168. Still to make (ids 169+): 02:00 from Jan 8 on; and the emptied slots Jan 14 00:00, 18:00, 20:00, Jan 15 00:00, 18:00, 20:00.
- Stop rule order is now 6 -> 5 -> 4 -> 3 -> 2 and the FIRST one to drop is this 02:00 Short, unless it clearly beats the others.
- Judge it against the other map-rule Shorts at the same age: views, and the stay rate when the owner shares it.
- Show the break on the character too: confident face and bubble first, then `mood2=("shock", "@word")` and `say2=("WAIT, WHAT?!", "@word")` exactly on the breaking word (both new in charkit/chars.py).

- 2027-01-01 17:12 UTC: 164-168 (hook-method versions) all pass at 89.2 and are `ready` with L010; upload_all.py after 08:00 UTC Jan 2.
- 2027-01-02 08:45 UTC: 164-168 and L010 uploaded. New hook-method Shorts 169-174 (coffee, time zones, potatoes, languages, bananas, UNESCO sites) for 02:00 UTC Jan 8-13 are rendering. Scores come from `engine_atlas/build_scores2.py` (also has `cattle`, unused: Brazil first, India only second, Ireland x7.5, Bangladesh x15). The GUESS WHO line must not show the winner on the map.
- Still to fill: Jan 14 and 15 at 00:00, 02:00, 18:00, 20:00; then all new-style slots from Jan 16.

### BEST HOOKS IN EVERY NEW-STYLE SHORT (owner, 2027-01-02: "With the new style I want more best hooks")
- From id 175 on EVERY new-style Short (18:00, 20:00, 00:00 and 02:00 UTC), not only the 02:00 one, uses the three-step opening. Write three different openings per Short and keep the strongest: the guess must be one most people would really make, the break must come before about 7 s, and the character must turn from confident to shocked on that word.
- Already uploaded map-rule Shorts whose second line has no guess: 153 (Jan 6), 154 (Jan 7), 157 (Jan 9), 159 (Jan 11), 160 (Jan 12). Re-making them means deleting the scheduled upload: only if the owner says yes.
- Jan 14 batch: 175 cows, 176 rain, 177 volcanoes, 178 mountains (scores `cattle`, `rain`, `volcano`, `peak`). Volcanoes: Smithsonian's own table also says USA 165 first. Also empty: Jan 13 00:00.
- **Never put a cartoon face on a flag with scripture or God's name** (Saudi Arabia, Iran, Iraq, Afghanistan, Brunei): `chars.py` PLAIN draws those characters in the plain flag colours (2027-01-02). No "holy" jokes about cows or any religion.
- Uploaded before that rule, re-rendered 2027-01-02: 166 (Jan 4 02:00 UTC, Afghanistan), 136 (Jan 4 20:00, Iran and Iraq), 168 (Jan 7 02:00, Saudi Arabia), 140 (Jan 8 20:00, Brunei). Replace them with `engine_atlas/replace.py <dir> --go` only if the owner says yes (asked 2027-01-02).
- Owner said YES (2027-01-02) to re-making 153, 154, 157, 159, 160. DONE 2027-01-02: 154, 157, 159, 160 replaced (see replaced.jsonl). STILL TO DO first thing after 08:00 UTC Jan 3: `python3 engine_atlas/replace.py 153-neighbors-are-land --go` (checked, QA 89.2), then `upload_all.py` for 175-179 (ready, QA 89.2), then captions.
- The filled slots: Jan 13 00:00 and Jan 14 00:00/02:00/18:00/20:00 = 175-179. Next ids start at 180 for Jan 15.
