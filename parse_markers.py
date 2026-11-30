import argparse
import csv
import re
from pathlib import Path


def parse_srt(srt_path: Path):
    content = srt_path.read_text(encoding="utf-8")
    blocks = re.split(r"\n\s*\n", content.strip())
    entries = []

    for block in blocks:
        lines = block.strip().splitlines()
        if len(lines) >= 3:
            time_match = re.match(
                r"(\d{2}:\d{2}:\d{2}),(\d{3})\s+-->\s+(\d{2}:\d{2}:\d{2}),(\d{3})",
                lines[1],
            )
            if time_match:
                start_tc = f"{time_match.group(1)}:00"
                text = " ".join(lines[2:]).strip()
                entries.append({"timecode": start_tc, "text": text})
    return entries


def extract_markers(entries, keywords, retake_cues):
    markers = []
    for item in entries:
        lower_text = item["text"].lower()
        if any(cue in lower_text for cue in retake_cues):
            markers.append(
                {
                    "Timecode": item["timecode"],
                    "Color": "Red",
                    "Name": "Retake Flag",
                    "Note": item["text"],
                }
            )
        elif any(kw in lower_text for kw in keywords):
            markers.append(
                {
                    "Timecode": item["timecode"],
                    "Color": "Blue",
                    "Name": "Chapter Cue",
                    "Note": item["text"],
                }
            )
    return markers


def main():
    parser = argparse.ArgumentParser(
        description="Convert SRT transcripts into DaVinci Resolve marker CSV logs."
    )
    parser.add_argument("srt_file", type=Path, help="Path to input .srt file")
    parser.add_argument(
        "--keywords",
        type=str,
        default="chapter,topic,section",
        help="Comma separated chapter trigger words",
    )
    parser.add_argument(
        "--retake",
        type=str,
        default="retake,cut,start over",
        help="Comma separated retake trigger phrases",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("timeline_markers.csv"),
        help="Output CSV file path",
    )

    args = parser.parse_args()
    keywords = [k.strip().lower() for k in args.keywords.split(",") if k.strip()]
    retake_cues = [r.strip().lower() for r in args.retake.split(",") if r.strip()]

    entries = parse_srt(args.srt_file)
    markers = extract_markers(entries, keywords, retake_cues)

    with args.output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["Timecode", "Color", "Name", "Note"])
        writer.writeheader()
        writer.writerows(markers)

    print(f"Exported {len(markers)} markers to {args.output}")


if __name__ == "__main__":
    main()
