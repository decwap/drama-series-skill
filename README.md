# drama-series

A Claude Code skill for making multi-episode vertical short-drama series (live action, 9:16) with Higgsfield's `/short-drama` workflow.

It holds the general method learned while making a 10-episode series:
- start a series bible;
- keep every episode continuous with the last;
- stage scenes so the kids' safety check doesn't drop whole clips;
- add a recap, title card, music score and "To be continued…" ending in one house style;
- sharpen to 1080p;
- save every step so nothing is lost between sessions.

## Layout

```
drama-series/
  SKILL.md                  the playbook Claude follows
  templates/
    series-SKILL.md         template for one series' own bible skill
    series-arc.md           template for the episode-by-episode arc
    episode-N.md            template for per-episode notes
  scripts/                  run inside the Higgsfield sandbox (ffmpeg, Pillow, Montserrat available)
    cards.py                title, "previously on", ending and thumbnail cards
    make_intro.sh           recap + title card
    make_final.sh           intro + edited episode + ending card (0.6 s crossfade)
    hd_swap.sh              swap a sharpened 1080p clip into the edit with its original sound
```

## Install

Copy the `drama-series` folder into a project's `.claude/skills/`, or into `~/.claude/skills/` to use it everywhere.

## Notes

- The scripts need ffmpeg, Python 3 with Pillow, and the Montserrat fonts (all present in the Higgsfield sandbox).
- No personal data, account IDs or story-specific facts live here: those belong in each series' own skill.
