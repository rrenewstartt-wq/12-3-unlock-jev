# SFX Credits

All sound effects in this directory are sourced from [Pixabay](https://pixabay.com/sound-effects/) and used under the [Pixabay Content License](https://pixabay.com/service/license-summary/).

The Pixabay license allows free use for commercial and non-commercial purposes without attribution, but attribution is appreciated and given here for transparency.

## Files

The following `.mp3` files are bundled with this skill:

- `chime.mp3`
- `click.mp3` / `click-soft.mp3`
- `error.mp3`
- `glitch-1.mp3` / `glitch-2.mp3` / `glitch-3.mp3`
- `impact-bass-1.mp3` / `impact-bass-2.mp3`
- `key-press.mp3`
- `notification.mp3`
- `ping.mp3`
- `pop.mp3`
- `riser.mp3`
- `sparkle.mp3`
- `typing.mp3`
- `whoosh.mp3` / `whoosh-short.mp3` / `whoosh-cinematic.mp3`

See `manifest.json` for per-file metadata (duration, energy character, recommended use).

## License

All files are distributed under the [Pixabay Content License](https://pixabay.com/service/license-summary/), which permits:

- Commercial and non-commercial use
- Modification and remixing
- Redistribution as part of derivative works (such as videos rendered with HyperFrames)

without any attribution requirement.

## Made for this episode

- `room-tone.mp3` — synthesized with ffmpeg (`anoisesrc` brown + pink noise, 50/100 Hz hum, slow tremolo; loudnorm −30 LUFS). No source recording; free of any licence.
  ```
  ffmpeg -f lavfi -i "anoisesrc=color=brown:amplitude=0.6:seed=7:sample_rate=48000:duration=60" \
    -f lavfi -i "anoisesrc=color=pink:amplitude=0.05:seed=11:sample_rate=48000:duration=60" \
    -f lavfi -i "sine=frequency=50:sample_rate=48000:duration=60" -f lavfi -i "sine=frequency=100:sample_rate=48000:duration=60" \
    -filter_complex "[0]highpass=f=35,lowpass=f=320[a];[1]highpass=f=900,lowpass=f=3500,volume=0.5[b];[2]volume=0.012[c];[3]volume=0.006[d];[a][b][c][d]amix=inputs=4:normalize=0,tremolo=f=0.1:d=0.2,loudnorm=I=-30:TP=-9:LRA=5" \
    -ac 1 -ar 48000 -c:a libmp3lame -b:a 96k room-tone.mp3
  ```
