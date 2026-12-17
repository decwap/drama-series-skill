---
name: <series-slug>
description: Series bible for "<Series Title>", a <N>-episode vertical live-action short drama made with Higgsfield's /short-drama workflow. Holds the cast, looks, picture IDs, story so far, the user's standing choices and where every episode is saved. Use whenever making, continuing, fixing or editing any episode of <Series Title>, together with the drama-series skill.
---

# <Series Title>

<One paragraph: where and when it is set, the premise, the tone.> **It runs to <N> episodes and ends at Episode <N>.** Each episode has at least <length> of story and ends on a cliffhanger. The episode-by-episode outline is in `references/series-arc.md`: read it before writing any episode.

## How to use this skill

1. Run Higgsfield's `/short-drama` workflow for every episode (load it fresh with `get_preset_instructions`). Follow the `drama-series` skill for the series method.
2. This skill adds the series facts and the user's choices. Where the workflow asks something answered here, offer this answer as the recommended choice. The user still confirms anything that costs credits.
3. Reuse the picture IDs below so faces and clothes match. Make new pictures only for new people, places or props.
4. Read the previous `references/episode-N.md` before writing the next one. After every stop, update `references/episode-N.md` and the status table.

## Standing preferences (the user's own choices)

- **Cast and names:** <who everyone is, naming rules, what to avoid>
- **Ages:** <none given / as the user gave them>
- **Format and look:** <9:16, live action, look id, light>
- **Quality:** clips at <480p>; sharpen the final scene clips to 1080p (see the drama-series skill).
- **Edit:** <tight cut, name cards, subtitles yes or no, music>; recap from Episode 2 on; title card; "To be continued…" ending.
- **Working style:** step by step; quote "about N credits" and wait for a yes; never propose a remake; save as you go.

## Quality checklist: things the user has caught

- <each correction the user made, written as a rule>

## Cast and reference pictures

| Who | Look | Picture IDs |
|---|---|---|
| **<Name>**, <role> | <skin, hair, clothes, props, voice> | sheet `<id>` (face `<id>`, outfit `<id>`) |

**Location:** <description>. Picture `<id>`.
**Crowd:** <description>. Picture `<id>`. Pass it in every crowd clip.

**Props:**

| Prop | Look | Picture ID |
|---|---|---|
| <prop> | <look> | `<id>` |

## Story so far

**Episode 1:** <summary>. **Cliffhanger:** <…>

**Open threads:** <…>

## Where everything is saved

- Series folder on the Mac: `<path>/<Series Title>/`, holding `episode-N-final-1080p.mp4` and `episode-N-thumbnail.jpg`.
- `assets/cards/` (title, previously, ending cards) and `assets/sandbox-scripts/` (finishing scripts), backed up from the sandbox.

| Episode | Sandbox folder | Final film media | Status |
|---|---|---|---|
| 1 | `~/short-drama/<slug>` | `<media id>` | <status> |
