---
name: acorn-music
description: Synthesize a looping WAV at a chosen tempo.
---

# Music loops

Resolve scripts relative to this skill folder. Write output to the project workspace.

1. Choose a mood and tempo. Run python scripts/loop.py theme.wav --bpm 120 --key 0 for a four-bar motif in 4/4. To change the melody, edit the notes in a working copy and keep 32 eighth notes.
2. Check the expected length of round(44100 × 960 / BPM) frames, peak levels and three passes through the loop point. For a longer arrangement use LMMS or local ACE-Step with compatible weights. Wrap the reverb tail onto the beginning of a copy and listen for clicks.
3. Enable full-length looping in the Godot WAV import settings. Route playback to a Music bus. Document the tempo, key, loop points and sample sources.
