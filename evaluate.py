"""Word error rate of a transcript against reference subtitles.

python evaluate.py out/NAME/transcript.json reference.srt
"""
import json
import re
import sys
from pathlib import Path

import jiwer


def normalise(text):
    text = re.sub(r"\[[^\]]*\]|^[A-Z .]+:", " ", text, flags=re.M)  # [LAUGHTER], SPEAKER:
    return " ".join(re.sub(r"[^\w' ]", " ", text.lower().replace("\n", " ")).split())


srt = Path(sys.argv[2]).read_text("utf-8-sig")
reference = "\n".join(line for line in srt.splitlines() if line.strip() and not re.match(r"^\d+$|.*-->", line))
heard = " ".join(s["text"] for s in json.loads(Path(sys.argv[1]).read_text("utf-8"))["data"]["segments"])
r = jiwer.process_words(normalise(reference), normalise(heard))
print(f"WER {r.wer:.1%}  (substitutions {r.substitutions}, deletions {r.deletions}, insertions {r.insertions})")
