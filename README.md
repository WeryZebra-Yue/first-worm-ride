# First Worm Ride

A first-person desert worm-riding game in one HTML file (three.js, all sound generated with WebAudio).

Plant the thumper, wait for the call, hook on, then steer the worm over the dunes and around the rocks. Pull it back up when it dives.

## Watch a run

[media/dramatic-run.mp4](media/dramatic-run.mp4): a 69-second autopilot ride at 1080p with sound.

## Play

Open `index.html` through any static server, for example:

```bash
python3 -m http.server 8000
```

Then go to http://localhost:8000.

Controls: tap / click / space to hook on and to pull up during a dive, ← → or drag to steer.

## URL flags

- `#ride`: skip to the mount
- `#mute`: no sound out of the speakers
- `#nomusic`: sound effects only
- `#rec`: autopilot, no prompts
- `#video`: autopilot drama run, recorded at 1080p with sound and the HUD; needs the recording server below

## Recording a run

```bash
python3 tools/vserve.py . 4377
```

Open http://localhost:4377/#video-mute and press Begin. When the ride ends the video is saved to `out/run-<time>.mp4`.
