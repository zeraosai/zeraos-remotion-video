# ZeraOS Telecommunications Documentary — Remotion project

## Included
- Original narration copied to `public/audio/voiceover.mp3` (234.762438 seconds).
- Full supplied narration in `public/transcript.txt`.
- 20 cinematic scene prompt cards in `PROMPTS.md` and `public/scenes/` asset slots.
- Remotion composition at 3840×2160, 60 FPS.
- Scene timeline and a fallback visual layer so the composition previews before footage is added.

## Important timing note
The scene boundaries in `src/timeline.ts` are editorial estimates, not verified word-level forced-alignment timestamps. The audio duration was measured from the uploaded MP3. For truly exact synchronization, align the supplied transcript to the MP3 with a forced aligner, then update each `start` and `end` value in `src/timeline.ts`. Do not time-stretch the narration.

## Add your generated footage
Generate each clip using the matching prompt in `PROMPTS.md` and place it at:
`public/scenes/scene-01.mp4` through `public/scenes/scene-20.mp4`.
Clips are muted; the original voiceover remains the master audio track.

## Logo
The user selected logo-at-ending only. Place the official transparent logo at `public/brand/zeraos-logo.png` and update `EndLogo` in `src/ZeraOSTelecom.tsx` to render it with Remotion's `Img`. The supplied chat did not include a logo image, so the project currently uses an editable ZeraOS text lockup rather than inventing a logo.

## Run
```bash
npm install
npm run start
```

## Render
```bash
npm run render
```

Output: `out/zeraos-telecom.mp4`

## Production checklist
1. Generate and insert the 19 footage clips.
2. Run transcript-to-audio forced alignment and correct scene boundaries.
3. Add the official transparent logo to the final scene.
4. Preview the full composition and inspect every cut against the narration.
5. Render and verify the output duration/audio sync.
