# SubtitleToolkit

A small, local, dependency-free Python 3.10+ command-line toolkit for SRT and WebVTT subtitles. No API key or network connection required.

## Usage

```sh
python3 subtitletoolkit.py input.srt -o output.vtt
python3 subtitletoolkit.py input.srt -o output.txt
python3 subtitletoolkit.py input.srt -o shifted.srt --shift -1.5
python3 subtitletoolkit.py input.srt -o clip.srt --cut 30 90
python3 subtitletoolkit.py first.srt second.vtt -o merged.srt
python3 -m unittest -v
```

Conversion normalizes timestamps and numbering. Merging sorts cues by their existing timestamps; it does not concatenate timelines. Cutting clips overlapping cues and rebases time to zero. TXT is export-only. WebVTT styling and cue settings are not preserved. Malformed intervals are rejected rather than guessed. This is an initial CLI version, not a graphical editor.

## Contributing

Report reproducible issues with synthetic subtitle examples. Contributions and tests are welcome. Do not upload private or copyrighted subtitle files without permission.

License: MIT (see repository LICENSE).
