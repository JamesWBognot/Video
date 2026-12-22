# Every night, one house disappears

A vertical story series. Everything is made here: narration (Kokoro, Apache 2.0), 3D scenes (Blender's `bpy`), sound effects (synthesised). There is no music.

For each episode `epN`:

1. `engine.py voice epN` records the narration and works out when each scene starts.
2. `stills.sh epN` puts two frames of every scene on one sheet to check.
3. `engine.py sound epN` mixes narration and sound effects at -14 LUFS.
4. `go.sh epN` draws the frames in two halves. Run it again after a restart and it carries on.
5. `engine.py edit epN` adds captions and writes the finished 1080x1920 file.

`epN.py` holds that episode's script, scenes and sound cues. `town.py` holds the street, the hand, Lily's room and the props.
