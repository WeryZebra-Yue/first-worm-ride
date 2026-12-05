# First Worm Ride

A first-person desert worm-riding game in one HTML file (three.js, all sound generated with WebAudio).

Plant the thumper, wait for the call, hook on, then steer the worm over the dunes and around the rocks. Pull it back up when it dives.

## Watch a run

- [media/night-storm-smash.mp4](media/night-storm-smash.mp4): 66 seconds at 1080p and 60 fps with sound. A sunset ride, a sandstorm, night under the stars, then a full-speed smash into a rock wall.
- [media/dramatic-run.mp4](media/dramatic-run.mp4): a 69-second autopilot ride at 1080p with sound.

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
- `#video`: autopilot drama run, recorded at 1080p with sound and the HUD; needs the recording server below. Dusk, the sandstorm and night come faster than in play, and the ride ends by smashing a rock wall
- `#nosmash`: with `#video`, keep riding instead of smashing the wall

## Recording a run

```bash
python3 tools/vserve.py . 4377
```

Open http://localhost:4377/#video-mute and press Begin. The game advances exactly 1/60 s per captured frame, so it may run slower than real time on screen. When the ride ends, the video is saved to `out/run-<time>.mp4` with a frame timing log next to it (`out/run-<time>.json`).

Retime it to a smooth 60 fps and line the sound up with the game:

```bash
python3 tools/retime.py out/run-<time>.mp4 out/run-<time>.json final.mp4
```

This needs `ffmpeg` with `libx264`.
