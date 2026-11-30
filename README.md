# resolvetools

A lightweight, zero dependency Python CLI utility designed for video editors, podcast producers, and post production teams using DaVinci Resolve Studio. It parses exported SRT subtitle files to automatically detect retake cues, chapter keywords, and long pauses, converting them into clean timeline marker lists ready for rough cut assembly.

## Features

* Parses standard `.srt` transcript files into structured timecode blocks
* Detects custom retake phrases (such as "retake", "cut", or "start over") to flag bad takes before manual trimming
* Identifies chapter transitions based on user defined keywords
* Exports clean CSV marker logs compatible with DaVinci Resolve timeline marker imports

## Installation

Clone the repository and run directly with Python 3.8 or higher:

```bash
git clone [https://github.com/jafetstudio/resolvetools.git](https://github.com/jafetstudio/resolvetools.git)
cd resolvetools
```

No external packages are required.

## Usage

Run the script against any `.srt` transcript file:

```bash
python3 parse_markers.py sample_transcript.srt --keywords "chapter,topic,intro" --retake "retake,cut"
```

This generates `timeline_markers.csv` in your working directory, ready to import into your DaVinci Resolve timeline via **File > Import > Timeline Markers from EDL/CSV**.

## License

Released under the MIT License. See `LICENSE` for details.
