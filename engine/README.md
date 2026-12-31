# Leoveda video engine (OpenMotion / HyperFrames)

This engine makes Leoveda's 3D Hinglish health videos. It renders with
[HyperFrames 0.9.7](https://github.com/nexu-io/openmotion), the HTML video engine
that OpenMotion uses. Each video is also an editable HyperFrames/OpenMotion project
in `work/<id>/`.

- Voice: Edge TTS `hi-IN-MadhurNeural` (the voice the user approved)
- 3D: three.js. The organ and object models are procedural and live in `runtime/organs.js`
- Text: Hinglish on screen, Devanagari for TTS
- Short: 1080×1920 @30fps. Long: 1920×1080 @24fps

## Setup (fresh container)

```bash
cd engine && bash setup.sh
```

## Make a video

```bash
python3 leo.py scripts/<id>.json        # prints "DONE -> out/<id>/<id>.mp4"
node thumb.mjs thumb_spec.json          # prints "THUMB -> ..."
```

Render speed is about 6–7× realtime: a 75 s short takes ~8 min, and a 9 min long takes ~50 min.
Run long renders in the background.

## Script JSON

```json
{"id": "day67_bhige_badaam", "day": 67, "format": "short", "beats": [ ... ]}
```

Beat types (every beat needs `tts`, in Devanagari):

| type | fields |
|---|---|
| (default) | `show` (Hinglish; `*word*` = yellow highlight), `m` model, `fx`, `tag` (red kicker pill), `p` model props |
| `chapter` | `n`, `of`, `label` ("WAJAH"/"GALTI"), `title` |
| `list` | `show`, `items` [..] (ticks appear one by one), optional `m` |
| `stat` | `value` (counts up), `suf`, `show`, optional `m` |
| `comments` | `show`, `lines` [..] (chat bubbles) |
| `follow` | `show` (FOLLOW @leoveda_official card) |

- `fx`: `warn` (red !), `good` (green ✓), `x` (big red ✕), `check`, `night`
- Models (`m`): heart, brain, stomach, liver, kidney, lungs, intestine, muscle, nerve, glass, chai,
  clock, phone, pill, salt, sugar, cells, fat, bacteria, drop, bed, bone, joint, eye, hair,
  dumbbell, waist, scale, hormone, battery, bust, herb, gauge, sun, plate
- Model props (`p`):
  - `color`, `zoom`, `tilt`, `spin: false`
  - herb: `herb` = leaf | seeds | resin | powder | roots
  - battery: `from`, `to` (0–1)
  - gauge: `to` (0–1)
  - glass: `level`
  - liver: `fat: true`
  - bone: `weak: true`
  - waist: `big: true`
  - bust: `organ`
  - pill/sugar/cells/hair: `count`
  - phone: `night`

Long videos: about 95 beats and 1330–1370 words of TTS gives 8:30–9:15. Use `chapter` beats for the
8 wajah plus the plan (n=9). `out/<id>/chapters.json` gives each chapter's start time, for the
YouTube description.

## Thumbnail spec

```json
{"out": "/abs/thumb.jpg", "video": "/abs/out/<id>/<id>.mp4", "at": 12.5, "format": "long",
 "title": "Line one\nLine *two*", "big": "8", "sub": "ASLI WAJAH", "badge": "3D"}
```

`at` is the time of a frame with a clear 3D model, which becomes the thumbnail art.

Note: YouTube rejects descriptions that contain `<` or `>` ("invalid video description").
Write "5% se zyada" instead of ">5%" in yt_description.
