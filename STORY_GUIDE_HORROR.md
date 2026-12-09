# Maplewick horror Shorts: story and shot rules

These rules come from the owner's feedback ("no hook, no ending") and from what passed QA.
Every script and storyboard must meet all of them before anything is rendered.

## The script (25-45 s, 85-110 spoken words, first person, past tense)

1. **Line 1 is an impossible or dangerous fact, stated plainly.** No scene-setting first.
   Good: "My neighbor waved at me every morning for eight months. Yesterday, police said he died in March."
   Bad: "I live on a quiet street with a nice old neighbor."
2. **Escalate with evidence the viewer can SEE**: a phone screen, a camera feed, a photo, a log, a text.
   Each beat is one short sentence (under ~14 words) with a concrete detail (a time, a number, a name).
3. **The twist is shown, not implied.** The viewer must understand exactly what happened by the
   last frame. If you have to explain the twist in the comments, the ending failed.
4. **The final line explains everything and lands on an image.** It answers the hook.
   Good: "It never left. It had been sleeping next to me all week."
   Bad: vague dread, unresolved mysteries, or "...and I never found out why."
5. **Plant it early.** Put the twist's clue on screen before it pays off (the lump in the bed,
   the 9 key missing from the rack, the hand on the glass). That earns rewatches.
6. **Original only.** No well-known urban legends (back-seat killer, "the call is coming from
   inside the house", babysitter-and-clown statue, etc.), no copying competitors. Never say "true".
7. **Monetization-safe.** No gore, no on-screen violence, no harm shown to children, no real
   people/crimes/brands. Implied danger is fine.
8. Vary the category (50% realistic everyday, 30% disturbing encounters, 20% supernatural) and the
   twist type. Check `python3 engine2d/db.py concepts` so no premise or twist repeats.

Formulas that worked: mimic (something that sounds/looks like someone you trust), the evidence
log (voice history, doorbell history, trail cam), the misread rescue, the planted presence
(someone was there the whole time). Use them with new settings and new reveals.

## The storyboard (engine2d)

- First frame shows the anomaly (the poster on the door, the double on the doorbell feed).
- First cut by ~4-6 s; most shots 2-5 s; never hold a static UI screen longer than ~3 s.
- Every shot has motion: character action, expression change, environment change, or a
  motivated camera move. A push-in over a still picture does not count as animation.
- Alternate UI/evidence shots with character shots (faces reacting).
- Keep subjects above y = 1400 (captions sit at 1470-1500; the bottom ~25% is Shorts UI).
- Use `--preview` and LOOK at every still; fix framing, darkness, missing props, caption overlap.

## After render

`engine2d/qa.py` must PASS (>= 85, no critical < 7). Score the judged categories honestly.
If it fails, fix and re-render, or drop the story. Never upload a failing video.
