# 🎵 EVEZ DAW Agent


## 60-second demo

```bash
pip install evez-daw-agent
evez-daw --style dubstep --bars 2 -o out.wav
```

![demo](docs/demo.gif)

Output is a real 44.1 kHz mono WAV generated from oscillators — no samples, no model, no network.

**Pure-math audio synthesis — breakcore, dubstep, phonk. $0 cost. Zero samples.**

## Engines
- **Drums**: Kick (sine+ADSR), snare (noise), hi-hat (burst)
- **Bass**: Sine, FM wobble (dubstep), 808 slide (phonk)
- **FX**: Glitch stutters, pitch sweeps
- **Mesh-Synth**: Audio reflecting mesh health

## Installation
```bash
pip install evez-daw-agent
```

## License
MIT
