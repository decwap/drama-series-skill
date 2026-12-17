---
name: drama-series
description: Playbook for making a multi-episode vertical short-drama series (live-action, 9:16) with Higgsfield's /short-drama workflow. Covers starting a new series bible, episode-to-episode continuity, staging that passes the kids' safety check, the recap / title / "To be continued…" cards, the music score, 1080p sharpening, and saving every step so nothing is lost. Use when starting a new drama series, continuing any episode of one, or setting up the series' cards and finishing. For a specific series, also load its own series skill (for example my-husbands-funeral).
---

# Drama series playbook

This skill is the method. Each series also gets its own **series skill** (a "series bible") holding its cast, looks, picture IDs, story so far and the user's choices for that story. Make one from `templates/` when a new series starts.

Higgsfield's `/short-drama` workflow does the actual making, one episode per run. Load its instructions fresh with `get_preset_instructions` (preset `/short-drama`) for every episode and follow them. They own the steps, the checks, the money rules and how to talk to the user. This playbook only adds what a *series* needs on top: continuity, house style, lessons learned, and saving. Where the two disagree, the workflow wins on process and money; this playbook wins on series facts and the user's standing preferences.

## Starting a new series

1. Agree the idea, the title and the number of episodes with the user.
2. Make the series skill: copy `templates/series-SKILL.md` to `.claude/skills/<series-slug>/SKILL.md`, `templates/series-arc.md` to `references/series-arc.md`, and fill them in. Write the episode-by-episode arc before episode 1, and update it when the story changes.
3. Run `/short-drama` for episode 1. After the pictures are made, write every picture's ID (faces, sheets, places, props, the crowd) into the series skill's cast table. Later episodes reuse them, so faces and clothes match.
4. After each stop, save progress in the series skill (see "Save as you go").

## Continuing a series (every episode after the first)

- **Read first:** the series skill, its `series-arc.md`, and the previous `episode-N.md`.
- **Open exactly where the last episode ended.** Before writing, look at the last 20 s of the previous final film: where everyone stands, what they hold, who is sitting, the light. Write the opening to match. A restart at a different spot (for example back at the gate) was rejected as "drifted".
- **Check props and states at the end of the last episode.** Anything dropped, broken or put down there is still that way when the next episode opens. If the new script needs it back in someone's hand, write the pick-up into the script; for example, a walking stick that fell in one episode is picked up from the ground in the next.
- **If the plan check says the previous episode's lines were never filmed** (this happens when episodes open with the same scene heading), record a `skip` over the previous episode's lines. Give the true reason (that episode is already finished in its own run) and the user's own words for starting this episode. Never re-film a finished episode to satisfy the check.
- **Reuse every picture:** returning people, places, props and the crowd picture. Make new pictures only for new people, places or props.
- **Keep the look, quality, format and edit kinds** of the series (a new look is a new series).
- **Everyone in the script is on screen.** Plant late-revealed people early (for example in the last row).
- **Write a script that fills the target length** without padding: deepen the turns, plant seeds for later episodes, and end right after the change lands.

## Length

- A run's clips total at most 180 s. Write about 160–170 s of estimated story for an episode of about 2 min 30 s of drama. That makes about 2 min 50 s to 3 min with recap, title and ending.
- Speech runs about 3 words a second plus 0.3 s a line; count the action beats on top.
- The edit trims about 10% (repeats, run-ons and pauses).
- An episode much under 2 minutes was rejected as too short.

## Staging that survives the kids' safety check

Anyone without a stated age, who isn't presented as an adult (a priest, lawyer, detective, doctor, a named child's mother…), counts as protected. A take where a protected person stands within arm's reach of a grown-up in a scene read as romance (any wedding word: wedding, married, vows, altar) is left out for good, and only the user's own request remakes it. Whole clips were lost this way.

- Give the elders and officials their own shots. In wide shots, keep everyone at least two big steps apart, with clear space between them. Never line the family up shoulder to shoulder.
- Keep wedding words out of the lines where you can. Prefer names and roles.
- Give a figure of authority a presented-adult role word in the script ("FATHER MENSAH, the priest"), so they count as an adult.
- Keep the opening wide shot of every clip clean: that is where the losses happened.
- No ages in scripts unless the user gives them.

## House style for the finished episode

1. **Recap** (from episode 2 on): a "PREVIOUSLY ON / <SERIES>" card (about 1.6 s), 12–15 s of the previous final film's key moments with their own sound (the proof, the big line, the cliffhanger last), then 0.35 s of black.
2. **Title card** (2.5 s): the series title in two lines, a gold rule, then "EPISODE N", on black with a dark red glow.
3. **The edited episode:** a tight cut, cuts on the sound, name cards on first appearance (Montserrat bold, upper case, white, gold rule), no subtitles unless asked, and a music score under the tension.
4. **Ending** (4.2 s, 0.6 s crossfade): "TO BE / CONTINUED…", a gold rule, the series title, over a darkened action thumbnail with a slow push-in. **Never skip it**: the user caught it missing once. The last episode ends on "THE END" instead.
5. **Thumbnail:** an action frame with the title and a red "EPISODE N" badge.

`scripts/cards.py` draws every card (title, previously, ending text, ending background, thumbnail) in this style. `scripts/make_intro.sh` builds recap + title, and `scripts/make_final.sh` joins intro + edit + ending. In ffmpeg, put `settb=AVTB,fps=24` (in that order) on every video branch, or the crossfade fails.

## Quality checklist (each item was caught by a viewer)

- **Eyelines:** two people talking face each other, in every shot size.
- **Crowd:** men and women mixed, clothes that fit the event and stay the same across episodes (pass the crowd picture in every clip). When the crowd turns, people turn at different moments, never like robots. Anyone told to sit stays seated.
- **Props:** nothing held vanishes or teleports. Bags are handed to someone, never dropped on the ground.
- **Portraits and printed faces:** pass the portrait picture in every clip where it can be seen, or the model invents a different face (once it drew a woman for a man's portrait).
- **Cars and entrances:** the right driver; doors hinged and opening the right way; people come in through open gates, never through fences.
- **Lines:** spoken exactly as written.
- **Sound:** no long silent holds, and even loudness across joins. Put music under the tension.

## Cheap fixes (try these before any remake)

- **Someone faces the wrong way:** mirror the shot (crop in first if readable text is in frame). Check that knots, partings and other one-sided details still match the next shot.
- **One bad shot inside a take:** splice in the same shot from another take, frame for frame, so the sound stays in sync. Keep backups.
- **Only a new shot can fix it:** make a short 5 s replacement, using a frame of the preferred take as reference, and keep only its clean frames.
- **After any change:** recheck, re-render, rebuild the cards, upload, show, and register the new film.
- **Never propose a remake yourself.** A remake is made only when the user asks, with one money line afterwards.

## 1080p

Make the clips at 480p. When the edit is final, sharpen each scene clip with `bytedance_video_upscale` (preset `aigc`, 1080p, 24 fps; about 0.2 credits a second, quoted first). Then put each clip's original sound back, check the frame count is unchanged, swap it into the edit, re-render in full, and rebuild the finish. `scripts/hd_swap.sh` does one clip.

## Save as you go

The user asked for this so nothing is ever lost between sessions.

- After every stop (script, plan, pictures, clips, edit, final), update the series skill:
  - `references/episode-N.md`: the script as shown, the status, the run id, the job IDs, the lessons;
  - the status table;
  - the story so far.
- Save each finished episode to the series folder on the Mac as `episode-N-final-1080p.mp4`, plus `episode-N-thumbnail.jpg`.
- The Higgsfield sandbox deletes files after about a day of no use. Back up the card pictures and any finishing scripts into the series skill's `assets/` folder: zip them in the sandbox, upload with `media_upload` and `media_confirm` (type `file`), then download the zip on the Mac.
- Keep this playbook up to date with any new general lesson. Keep story facts in the series skill.

## Money and talking to the user

- Quote first, then ask for a clear yes before any new spend. Say "about N credits".
- One question at a time. Show the script or plan in full before asking about it.
- Plain words: never name files, tools, models or checks to the user.
- Every reply in this project ends with a "## Suggestions & Recommendations" section of 2–5 next steps.

## Files in this skill

- `templates/series-SKILL.md`: the series-bible template.
- `templates/series-arc.md`: the arc template.
- `templates/episode-N.md`: the per-episode notes template.
- `scripts/cards.py`: draws the title, previously, ending and thumbnail cards.
- `scripts/make_intro.sh`: recap + title.
- `scripts/make_final.sh`: intro + edit + ending.
- `scripts/hd_swap.sh`: one sharpened clip with its own sound.
- `README.md`: for publishing this skill (GitHub later, when the user asks).
