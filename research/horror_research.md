# Animated horror story research: niche study for the 2D horror Shorts relaunch

Researched 2026-12-09 from public YouTube search, channel `/shorts` and `/videos` pages, and Shorts page metadata (`ytInitialData`). No vidIQ tools were used.

## 0. Method and limits (read first)

- **Data I could get:** title, channel, views, publish date (exact for Shorts, relative for long-form), length (long-form only), description, likes, and each channel's recent uploads, used to work out a per-channel median ("channel norm").
- **Data I could not get: transcripts and auto-captions.** YouTube served every watch and Shorts player response with a "Sign in to confirm you're not a bot" gate (`playabilityStatus: LOGIN_REQUIRED`). That leaves no `captionTracks` and no `lengthSeconds` for Shorts. I did not try to get around the gate. Two consequences:
  - **Opening hooks** come from the title and description. Many Shorts descriptions restate the opening premise nearly word for word; these rows are marked `desc`. Rows marked `title` are inferred from the title alone. I paraphrased hooks rather than quoting narration.
  - **Narration pace (words per minute)** could not be measured. Section 3 gives an estimate, labelled as one.
- Shorts lengths are listed as "Short" (YouTube Shorts run up to 3 min; this niche usually runs 30-90 s). Long-form lengths are exact.
- Thumbnails for 12 key videos were downloaded and viewed to describe the visual conventions in Section 4.
- **"Overperformance"** = views ÷ median views of that channel's most recent ~30-48 uploads in the same format (Shorts vs long-form). Medians are listed in Section 1.

## 1. Channel norms (median views of recent uploads)

| Channel | Format studied | Subs (where shown) | Median views | Notes |
|---|---|---|---|---|
| MJV Animations | long-form (17-45 min multi-story, 1.5-3.5 h compilations) | n/a | 53K | Almost no Shorts (2 on the tab: 15K, 5.1K). Older 2-3 min single stories (2019-20) did 100-360K |
| Horror Shorts Party | long-form 3-story ~18 min | n/a | 378K | Shorts tab median 36K (meme-ish brand clips) |
| Broccoli Animations | long-form 4-5 story ~35-45 min | n/a | 153K | Shorts median 2.6K (serialized "Part 1-8" Shorts underperform) |
| Wansee Entertainment | long-form 10-16 min | 1.84M | 174K | Shorts median 16K |
| IMR Scary Tales | long-form 3-story ~20 min | n/a | 114K | Shorts median 14K |
| Martin Animations | long-form ~22-25 min | 345K | 67K | |
| Mort | long-form ~24 min | 553K | 104K | Shorts median 23.5K |
| Llama Arts | legacy 3-5 min single stories | 2.57M | 665K | Genre pioneer; 2015-2020 single-story classics at 1.3-7.9M |
| Animated Horror Flicks | 5-9 min single stories | 172K | 92K | |
| UnwholesomePenguin | Shorts (hand-drawn, two-sentence) | n/a | 672K | |
| semkeyscares | Shorts (claymation / AI-animated) | n/a | 29K | |
| Nightline Horror | Shorts | n/a | 65K | |
| Dark Robot | Shorts (two-sentence horror) | n/a | 12K | |
| Tatavazor / Riks Dread Toon / The If Files / Kael Survives | Shorts, new channels | 2-176 subs | ~1-16K | New channels breaking out with 13-95K views on a single Short |

## 2. Video log (34 videos)

Key: Cat = premise category (LN late-night encounter, NB neighbour, IN intruder, NS night shift, ST stranger, DIS disappearance, CR camping/road trip, PN paranormal, MIM = mimic/impostor sub-type). x-norm = views ÷ channel median. Hook source: `desc` or `title`.

### 2a. Shorts (the format we will make)

| # | Channel | Title (trimmed) | URL | Views | Date | x-norm | Cat | Hook (paraphrased, source) | Twist / revelation | Ending type | Pacing / format notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | semkeyscares | I Heard It Too, Horror Short | https://youtube.com/shorts/XbPL9ZHm18E | 4.9M | 2025-08-10 | **169x** | LN/MIM | A child hears a parent call from another room (title; a well-known internet mimic premise) | The real parent is hiding with the child and heard the voice too | Unresolved dread, threat still in the house | Same premise re-uploaded twice more by this channel (815K = 28x; 245K = 8x). Strongest premise signal in the dataset |
| 2 | semkeyscares | I Heard It Too, Horror Short Claymation | https://youtube.com/shorts/cXaDO2fn8sQ | 815K | 2025-10-22 | 28x | LN/MIM | same (title) | same | same | Claymation look; a re-render of a premise that already worked |
| 3 | UnwholesomePenguin | Not my dad, horror story animated | https://youtube.com/shorts/wRfG1oOINPA | 9.8M | 2024-02-06 | 14.6x | IN/MIM | A child is told a figure that looks like Dad is not Dad (title + thumbnail caption about someone "saying that for hours") | The familiar voice at the door has been repeating itself for hours | Unresolved, a single sting frame | Two-sentence format, roughly 10-20 s, hand-drawn Procreate frames, a light slit through the door |
| 4 | UnwholesomePenguin | Not My Wife (two-sentence) | https://youtube.com/shorts/C46f9EMR9Fg | 2.5M | 2024-01-13 | 3.7x | IN/MIM | A spouse at home is not the spouse (title) | Impostor | Sting | Same impostor template |
| 5 | UnwholesomePenguin | Mirror Reflection Animated Horror Story | https://youtube.com/shorts/Xfuxfvf1hVw | 2.4M | 2024-03-01 | 3.6x | PN/MIM | A reflection behaves wrongly (title) | Reflection is independent | Sting | |
| 6 | UnwholesomePenguin | Nighttime Swim Horror Story Animated | https://youtube.com/shorts/-3EgNUkNd-w | 2.6M | 2024-01-12 | 3.9x | LN | A night swim (title) | n/a (no transcript) | Sting | |
| 7 | UnwholesomePenguin | Two Sentence Horror Story (intruder) | https://youtube.com/shorts/30BeTx3j1H0 | 1.7M | 2023-12-30 | 2.5x | IN | An intruder in the home (title) | n/a | Sting | |
| 8 | UnwholesomePenguin | I heard crying last night | https://youtube.com/shorts/x9jiggWiJeI | 1.4M | 2024-05-29 | 2.1x | LN/MIM | Crying heard at night (title) | n/a | Sting | Sound-lure premise again |
| 9 | Dark Robot | Two Sentence Horror Story | https://youtube.com/shorts/HdRk98SNtbk | 7.1M | 2023-01-27 | **590x** | n/a | Two-sentence format (title) | n/a | Sting | A one-off viral hit: the channel's other Shorts sit around 12K |
| 10 | Dark Robot | Two Sentence Horror Story, Grandma | https://youtube.com/shorts/_vezbWhxPOA | 321K | 2023-01-28 | 27x | PN/family | A grandmother (title) | n/a | Sting | Posted the day after #9, riding its momentum |
| 11 | Nightline Horror | The Crawl Space Clown | https://youtube.com/shorts/cBr5ea6LRNE | 10M | 2025-06-10 | **154x** | IN (real crime) | "He wasn't a clown" (thumbnail text). Retells a real serial-killer case | Real identity of the "clown" | Factual sting | **Real-crime based: do NOT emulate.** Shows the hidden-in-the-house angle performs |
| 12 | Nightline Horror | His Dog Was Taken… | https://youtube.com/shorts/G1HfvtyXW3U | 848K | 2025-06-30 | 13x | ST | A pet is taken (title) | n/a | n/a | Ellipsis title, "…" withholding |
| 13 | Nightline Horror | He Followed Her Home… | https://youtube.com/shorts/R53_MExqBGM | 534K | 2025-07-10 | 8x | ST | A stranger follows a woman home (title) | n/a | n/a | |
| 14 | Nightline Horror | "The vids under this sound are crazy 💀" | https://youtube.com/shorts/rfJk3tIPU3w | 2.6M | 2025-10-01 | 40x | n/a | Meta "check the sound" bait | n/a | n/a | Engagement bait: not a model for us |
| 15 | Wansee Entertainment | I gave her a ride, but she was..... | https://youtube.com/shorts/x--ui6_mAxE | 144K | 2023-05-05 | 9x | CR/PN | The narrator gives a woman a lift at night (title) | The passenger is a ghost/corpse (thumbnail shows a decayed face) | Reveal sting | The title is the thumbnail text, cut off at the reveal |
| 16 | Creepbuddy (re-upload, credits Wansee) | Ghostly Copies | https://youtube.com/shorts/VTBEH8NTr50 | 287K | 2026-07-13 | n/a | PN/MIM | Spirits copying family members (desc keywords: doppelganger, "fake mother") | A doppelganger of a family member | n/a | A re-upload outperformed the original channel's Shorts median 18x: the premise carries it |
| 17 | The If Files | Skinwalker At Dinner Part 1 | https://youtube.com/shorts/6bn-a3v_m5o | 95K | 2026-11-13 | ~50x+ (channel 19 subs, other Shorts ~1-2K) | PN/MIM | "Six people at dinner; only five are people" (desc) | The copy is mirrored: wrong hand, ring on wrong hand | Choice cliffhanger (comment A/B for part 2) | Holiday-timed (Thanksgiving). Interactive "you decide" |
| 18 | Hollow Hours | Grandma's House Doesn't Have a Basement… | https://youtube.com/shorts/k4cMvOkPbBM | 36K | 2026-11-13 | new channel | PN/MIM | A grandma rule: never answer her voice from the basement (desc) | The house has no basement | Dread / implied | ElevenLabs voice. Hook is rule plus contradiction |
| 19 | What If Happens | Don't Open The Door… It's Not Mom | https://youtube.com/shorts/4Ms7rLB_iOE | 34K | 2026-11-14 | new channel | IN/MIM | Home alone; Mom texts "don't open the door" before anyone knocks (desc) | Second text: Mom is still at work | Cliffhanger plus "what would you do?" | 3D blocky style. Text-message reveal device |
| 20 | Tatavazor | Something Called Me From the Woods | https://youtube.com/shorts/XAdiQJM3Wl0 | 27K | 2026-11-22 | 1.7x | CR/MIM | Grandpa's cabin rule: don't answer his voice from the trees at night (desc) | It gets closer each night; Grandpa never woke up | Bleak implied-death ending | Rule-based hook (close to our "In This Town" rule DNA) |
| 21 | Riks Dread Toon | The Siren Sounded, Then It Knocked In My Neighbor's Voice | https://youtube.com/shorts/y3tv9TEo75c | 13K | 2026-11-25 | ~10x | NB/MIM | City-wide siren, lights die, phone says make no sound (desc) | Neighbour's voice at the door; he moved out 2 weeks ago | Choice cliffhanger (1/2/3) | Part 1 of a series |
| 22 | Kael Survives | I Watched My Neighbor Bury a Body… Then My Flash Went Off | https://youtube.com/shorts/WmbgRJdlTgw | 12K | 2026-12-05 | new channel | NB | Filming a neighbour burying something, flash fires (desc) | He's at the front door 4 seconds later | Hiding-in-place cliffhanger | Strong cause-and-effect hook |
| 23 | Mort | Creepy HOME ALONE Horror Stories Animated | https://youtube.com/shorts/bxVtRkxDKsQ | 113K | 2023-02-10 | 4.8x | IN | Home alone (title) | n/a | n/a | Long-form channel's best Short is home alone |
| 24 | Mort | CRAZY NURSE TRIED TO KILL ME | https://youtube.com/shorts/JpNxHNeLkE8 | 48K | 2023-01-27 | 2x | ST | Caregiver turns hostile (title) | n/a | n/a | |
| 25 | IMR Scary Tales | The Nun in the Subway | https://youtube.com/shorts/_2kkScB6agk | 124K | 2023-09-07 | 8.9x | LN/PN | A figure on a late train (title) | n/a | n/a | Timed to a horror film release |
| 26 | Little Nightmares | That's Not My Mother… | https://youtube.com/shorts/t88mTCOXzm0 | 34K | 2025-04-09 | n/a | IN/MIM | A mother who is not the mother (title) | Impostor/ghost mother | n/a | |
| 27 | His Story | Home Alone 👁️ | https://youtube.com/shorts/-wZiIViVHT8 | 13M | 2026-04-09 | n/a | IN | Home alone (title) | n/a | n/a | Description carries a "names changed / fictionalized" disclaimer |
| 28 | MJV Animations | Horror Story Recap | https://youtube.com/shorts/kEx0aYk0gH4 | 15K | 2024-12-08 | n/a (Shorts rare) | mixed | Recap/teaser of long-form | n/a | Teaser | MJV uses Shorts only as trailers |

### 2b. Long-form references (story-structure and packaging benchmarks)

| # | Channel | Title | URL | Views | Age | Length | x-norm | Cat | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 29 | MJV Animations | 3 Scary TRUE Late Night Horror Stories Animated | https://youtube.com/watch?v=Q2jgzISdGTQ | 473K | ~1 mo | 37:54 | **8.9x** | LN | Thumbnail: a laptop CCTV feed of a grinning man, viewer in profile |
| 30 | MJV Animations | 5 Chilling TRUE Home Alone Horror Stories Animated | https://youtube.com/watch?v=xJ7tjUGHgI8 | 332K | ~5 mo | 37:30 | 6.3x | IN | Thumbnail: house at night, big red "HOME ALONE" text |
| 31 | MJV Animations | 3 TRUE Bone Chilling Close Calls Horror Stories Animated | https://youtube.com/watch?v=vU6lZMsHh3w | 230K | ~2 wk | 39:45 | 4.3x | ST/IN | "Close calls" = near-miss with a stranger |
| 32 | MJV Animations | The Sound From My Backyard (single story) | https://youtube.com/watch?v=-MO3rqDPDvw | 358K | ~6 y | 3:15 | n/a | LN | Short single-story era; thumbnail: lone house, warm windows, dark trees |
| 33 | Horror Shorts Party | 3 REALLY SCARY TRUE WALMART HORROR STORIES ANIMATED | https://youtube.com/watch?v=vigcyvSWSQ4 | 1.1M | ~5 mo | 19:02 | 3x | ST | Brand/place-anchored. Also School Lockdown 1.1M, Amazon Delivery 805K |
| 34 | Broccoli Animations | 4 True Chilling Horror Stories Animated | https://youtube.com/watch?v=CeWCTTCxbg0 | 783K | ~3 mo | 40:12 | 5.1x | mixed | Thumbnail is a bright, ordinary domestic scene (mirror, bedroom): menace is implied |

Other long-form outliers seen (not in the table): Llama Arts *Night Shift Stories Animated* 7.9M (3:49), *A Bus Stop Horror Story* 6.5M, *True Camping Stories* 6.3M, *Pool* 6.2M, *Home Alone 3* 5.9M, *House Sitting* 4.5M. Kaylart *Graveyard Shift at Dunkin' Donuts* 4.4M and *Don't stop for gas at night* 3.1M. Martin Animations *SUBSCRIBERS* 406K (6x) and *SPIRIT HALLOWEEN* 392K (5.8x). Mort *Deep Web* 334K (3.2x) and *Camping at Night* 296K (2.8x). IMR *Mukbang* 308K (2.7x). Wansee *"I need your help."* 659K (3.8x). Horror Shorts Party *Omegle chat room* 1.29M (5:26).

## 3. Synthesis

### 3.1 Premise categories and hook patterns that overperform

Ranked by how often a premise beats its channel norm and by how far:

1. **Mimic or impostor of someone you trust (family voice or face).** This is the clear winner on Shorts. *I Heard It Too* (169x, then 28x and 8x on re-uploads), *Not my dad* (14.6x, 9.8M), *Not My Wife*, *Mirror*, *Ghostly Copies* (re-upload, 287K), *Skinwalker at Dinner* (~50x on a 19-sub channel), *Grandma's basement*, *It's Not Mom*, *Called me from the woods*, *Neighbor's voice*. The fear is one anyone can relate to: "the person I trust most is the threat, and I can't tell." Because this lane is crowded, we need fresh angles (see concepts) rather than another "Mom at the door" copy.
2. **Hidden intruder or home alone.** *Crawl Space Clown* 10M (154x, but it's real crime), *Home Alone* 13M, Mort's Home Alone (4.8x), MJV Home Alone (6.3x) and Late Night (8.9x). The setting is your own house at night.
3. **Night shift / late-night workplace.** Dominant among the legacy long-form single stories (Llama Arts 7.9M, Kaylart 4.4M) and steady in compilations. Fewer Shorts examples: still under-served on Shorts.
4. **Road / passenger / stranger lift.** Wansee hitchhiker (9x), *Don't stop for gas at night* (3.1M), Llama bus stop (6.5M), *He Followed Her Home* (8x).
5. **Neighbour.** Performs when combined with mimicry or a witnessed crime. Plain "creepy neighbour" Shorts mostly sit around 1K in search results.
6. **Camping / woods.** Strong in legacy long-form (6.3M). On Shorts it works when paired with a rule or a voice lure (Tatavazor).
7. **Disappearance** and **pure paranormal** (ghost-only, no personal stakes) were the weakest or rarest among the hits. Disappearance works best as a revelation inside another premise rather than as the headline.

**Hook patterns that recur in winners:**

- **Rule + contradiction:** "Never answer X's voice from the basement. There is no basement." This maps directly onto our existing "In This Town" rule DNA, so it's our easiest transition.
- **Trusted-person negation:** "Not my dad" / "That's not my mother" / "It's not Mom." Two to four words, negation, family noun.
- **A message device:** a text or alert that contradicts what the narrator sees ("I'm still at work"). It reveals the twist with no exposition and is cheap to animate (a phone screen).
- **Action → immediate consequence:** "my flash went off … 4 seconds later he was at my door."
- **Counted strangeness:** "Six people at dinner. Only five are people."
- **Ellipsis withholding in the title:** "I gave her a ride, but she was....."
- On the newest small channels: an **interactive cliffhanger** ("Comment A or B / 1-2-3 for part 2"). This drives comments, but it means a story is never finished. Use it sparingly. (Our current kid channel bans comment requests; a horror channel must not be "made for kids" anyway. See 3.6.)

### 3.2 Narration style conventions

- **First person, "I"** throughout. MJV, Llama, Wansee, Mort and IMR all present stories as a narrator's own experience. Description-level hooks on Shorts are first person too ("I was recording…", "Grandma told me…").
- **Tense:** long-form "true story" channels narrate in **past tense** ("I was 14 when…"). Newer Shorts mix in **present-tense** cliffhangers ("Now I'm hiding under my kitchen sink"). Recommended pattern: past-tense setup, then a present-tense final line for immediacy.
- **Pace (estimate, NOT measured: transcripts were blocked):** narrated horror Shorts in this niche typically run at about 150-170 wpm, with deliberate pauses before the reveal. For our 35-60 s target, that means **about 85-150 spoken words**, consistent with STORY_GUIDE's 90-140. Leave a 0.5-1 s silence before the final line.
- **Register:** plain, conversational, short declaratives, concrete times ("2:48 AM" is literally a Wansee title), concrete places (Walmart, motel, gas station, cabin).
- **"True story" framing is pervasive** in competitor titles. We will NOT use it: our concepts are fiction and the titles must not claim otherwise. One competitor (*His Story*, 13M) adds a "names changed / fictionalized" disclaimer. We should go further and simply not imply truth.

### 3.3 Visual conventions (inferred from 12 thumbnails plus channel descriptions; described in our own words)

- **Art style:** clean 2D digital cartoon with thick dark outlines, simple flat-shaded characters, and limited "puppet/cut-out" animation (slow pans, zooms, a few key poses). This is the MJV / Llama / Wansee / Broccoli lineage. Outliers that win on Shorts use a *distinct* look: pencil-sketch frame-by-frame (UnwholesomePenguin), claymation-style renders (semkeyscares), blocky 3D (What If Happens). A recognizable house style helps.
- **Palette:** night scenes in deep navy, teal and charcoal, against **warm amber window light** (the lone house with lit windows is a recurring establishing shot). **Red** is reserved for threat accents: title text, eyes, a border frame. Daytime "ordinary" scenes stay bright and normal on purpose, so the menace contrasts with them (Broccoli).
- **Camera:** a wide establishing shot of the house or location, then over-the-shoulder POV on screens, peepholes and windows, then a slow push-in on the narrator's face, then a reveal close-up. Screens-within-the-frame (CCTV, phone texts, laptop) are very common and cheap to animate.
- **Lighting:** single motivated sources: porch light, phone glow, a crack of light under or through a door (UnwholesomePenguin's top thumbnail is a vertical light slit). Silhouettes in doorways. The threat is often half-lit.
- **Monster design:** mostly *almost-human*: an over-wide grin, blank white eyes, wrong proportions, or a familiar person with one detail wrong. Overt gore is rare.

### 3.4 Title and thumbnail patterns

- **Shorts titles:** a first-person or negation statement plus an ellipsis or 😨, under ~60 characters before hashtags. Examples of the *shape*: "[Trusted person] Wasn't [trusted person]…", "I [did ordinary thing]… Then [consequence]", "[Place] Doesn't Have a [thing]…".
- **Long-form titles:** "[N] [Adjective] TRUE [Topic/Brand] Horror Stories Animated". The topic slot (Walmart, School Lockdown, Amazon Delivery, Late Night, Home Alone) drives outliers more than the adjective does. Seasonal slots spike: Thanksgiving, Black Friday, Halloween, Christmas.
- **Thumbnails:**
  1. One face or figure with a single wrong feature, centered.
  2. 2-4 words of bold condensed text, white with **one word in red** ("DON'T OPEN **THE DOOR**", "**BASEMENT**", "SKINWALKER at dinner").
  3. A dark frame, often with a red border or vignette.
  4. A screen-in-frame (CCTV with a REC dot).
  5. The title echoed as text on Shorts (Wansee "I gave her a ride / But she was....").

  Our STORY_GUIDE rule (thumbnail text must not repeat the title) is stricter than the niche norm and still sound.

### 3.5 Pacing notes (from descriptions and structure)

- The winners set the hook in the **first sentence**. The rule or contradiction is stated before any scene-setting.
- The typical Shorts beat map (from the descriptions of #17-#22): hook (0-3 s), escalation 1 (a knock, voice or text), a contradiction device (text, photo, timestamp), escalation 2 (closer, louder), the reveal at about 70-80%, then a one-line sting. This matches STORY_GUIDE's "new fact every 4-6 s".
- Serialized "Part 1-8" Shorts (Broccoli, 1-4K) underperform standalone stories on the same channels. Prefer a complete story with an open last line over a forced part 2.

### 3.6 Risks and constraints for the relaunch

- **Do not mark horror uploads "made for kids".** The current VOICE/STORY_GUIDE target 10-15-year-olds and set made-for-kids. A horror pivot needs a new audience setting and a new guide.
- **No real crimes or real victims.** The 10M "Crawl Space Clown" was real-crime; we stay fully fictional.
- **No "TRUE" in titles or descriptions.** Our stories are original fiction.
- Avoid copying the mimic winners' specific set-ups (child + parent voice from the kitchen; Mom texting "don't open the door"; Thanksgiving skinwalker; grandma's basement). Our concepts below use different mechanisms.

## 4. Fifteen original story concepts

All of these are original fiction written for this channel. No existing script, character or plot is reused, and none should be presented as a true event. They are also stored as JSON in `research/concepts.json`.

| id | Category | Premise | Opening line (<12 words) | Revelation | Unsettling final line |
|---|---|---|---|---|---|
| 1 | night shift | A parking-garage night attendant watches a parked car whose driver never moves on the CCTV. | "Level four had one car, and its driver never moved." | The camera feed runs on a hidden 6-hour delay. The figure he watched walk toward his booth arrived hours ago. | "The timestamp on the footage said 9:14 p.m. That's when I clocked in." |
| 2 | night shift | A last-route bus driver has the same silent passenger every night, who never gets off. | "My last passenger every night never gets off the bus." | The passenger isn't riding to a stop. He's waiting for the driver to remember his own stop, which the driver realizes he can't. | "He reached past me, pressed the bell, and said, 'This one's yours.'" |
| 3 | neighbour | A new neighbor repeats the narrator's exact routine, one day behind. | "My new neighbor does everything I do, one day later." | The neighbor has been closing the gap: half a day behind, then an hour, then minutes. He's learning to be first. | "This morning he mowed my lawn, then waved from my kitchen window." |
| 4 | neighbour | A neighbor in the next unit leaves notes asking the narrator to stop knocking on the shared wall at night. | "My neighbor left a note: please stop knocking on our wall." | The narrator's side of that wall is a sealed gap. Something living between the two homes has been knocking at both. | "The next note just said: 'Thank you. It's on our side now.'" |
| 5 | intruder | A smart speaker keeps reporting two occupants in a one-person home. | "My smart speaker keeps saying two people are home." | The second profile was created by the house's previous owner. He never moved out, and the assistant has been taking his commands from the crawlspace. | "It just confirmed a 3 a.m. alarm. I didn't set it." |
| 6 | intruder | A dog stares at the hall closet for nine nights, so the owner sets up a camera. | "My dog has stared at the hall closet for nine nights." | The footage shows the closet door easing open each night, and the dog leaning his whole body against it until it shuts. | "Max died this morning. The closet door is already open." |
| 7 | stranger | At a late-night laundromat, a stranger is calmly folding clothes the narrator owns. | "The man at the laundromat was folding my clothes." | He's been living in her apartment during her night shifts. These are his "own" clothes now. | "He held up my favorite sweater and said, 'You left this on my bed.'" |
| 8 | stranger | A motel clerk hands the narrator a key and says her friend already checked in under her name. | "The motel clerk said my friend had already checked in." | Someone wearing her face checked in an hour earlier, and gave the clerk a warning about an impostor who would come later. | "The clerk slid the key back and said, 'She said you'd say that.'" |
| 9 | disappearance | Missing-person posters across town all show photos taken from the same angle. | "Every missing poster in town was photographed from my window." | Someone has been using the narrator's bedroom as a blind to choose victims, entering while he sleeps. | "The newest poster went up today. It's a photo of me, asleep." |
| 10 | disappearance | A summer lake town where one swimmer vanishes every season, and the lifeguard always counts twice. | "Our lifeguard counts swimmers twice. Nobody asks why." | The count never comes up short because something takes a swimmer's place. The town knows and counts so no one panics. | "Forty-one went in. Forty-one came out. Nobody asked which forty-one." |
| 11 | camping/road trip | On a night drive, mile markers start counting down and the GPS insists they've arrived in empty forest. | "The mile markers started counting down after midnight." | The road loops, and each lap they pass their own car coming the other way, slightly older each time. | "This time, the driver of the other car was alone." |
| 12 | camping/road trip | Two friends' trail camera photographs their tent every night at the same minute, from closer each time. | "Our trail camera took a photo every night at 3:12." | Nothing is approaching. Someone is moving the camera closer each night, so they can watch rather than hunt. | "The last photo was taken from inside the tent. We were both asleep in it." |
| 13 | late-night encounter | An early-morning jogger hears footsteps matching his rhythm perfectly. | "At 5 a.m., someone matched my footsteps exactly." | The steps were never behind him. They were ahead, coming toward him in his own rhythm, and they followed him home. | "I'm inside with the door locked. Something on my porch is jogging in place." |
| 14 | paranormal | A baby monitor plays a lullaby in the voice of a grandmother who died months ago. | "The baby monitor plays Grandma's lullaby. Grandma died in March." | The singing was never a haunting of the baby. Grandma has been singing to keep something else in the nursery asleep. | "Tonight the singing stopped mid-verse. Then the baby laughed." |
| 15 | paranormal | Friends insist the narrator phoned them for an hour last night while she was asleep. | "My friends say I called them last night. I was asleep." | Something is using her voice to learn which friends would come running if she sounded scared. | "My sister just texted: 'On my way. You sounded terrified.'" |

**Ending variety check:** delayed-time reveal (1), fate/identity reversal (2), replacement in progress (3), threat changing sides (4), technology betrayal (5), loss of the protector (6), domestic violation (7), doppelganger trap (8), the narrator becomes the victim (9), community complicity (10), loop with a missing companion (11), the watcher is inside (12), followed home (13), protective ghost fails (14), the lure is sprung on a loved one (15). No twist repeats. Only two (8, 15) use the high-performing mimic mechanism, and both differ from the competitor set-ups.

## 5. Recommendations for the first batch

1. Lead with concepts **15, 6, 3 and 1**: mimic/trust-betrayal and home-intruder are the strongest-proven fears, and night shift is under-served on Shorts.
2. Keep the "rule + contradiction" opening style. It's both our existing strength and a proven horror hook.
3. Use one consistent house look: a 2D cut-out style, navy/teal night palette, amber windows, red reserved for the threat, and a phone/CCTV screen as the reveal device.
4. Use 2-4 words of thumbnail text with one red word. Titles are first person or negation, with no "TRUE".
5. Time seasonal episodes to Christmas and New Year's next, then Valentine's Day (date-night stranger) and summer camp.
6. Before publishing: switch the audience setting away from "made for kids", and write a new VOICE/STORY_GUIDE for the horror channel (the current one bans scary content).
