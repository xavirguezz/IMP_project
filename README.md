# Smart Video Lecture Indexer

Turns a lecture video into a study page: slides, searchable transcript, chapters
with abstracts and keywords, and a quiz. Every generated sentence links to the
moment of the lecture that backs it, or is marked "not confirmed".

## Run in Google Colab (any computer)

Open `colab.ipynb` in [Google Colab](https://colab.research.google.com) (GitHub tab), choose a T4 GPU,
put the address of this repository in the first cell and run the cells in order. The result is a ZIP
with a page that opens in any browser.

## Install on your own computer

Needs Python 3.13, about 17 GB of disk and, in practice, an NVIDIA graphics card
with 12 GB of memory. Models (about 11 GB) are downloaded on first use.

Windows:

    py -3.13 -m venv .venv
    .venv\Scripts\python -m pip install -r requirements.txt

Linux:

    python3.13 -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt

## Use

On Linux, write `.venv/bin/python` instead of `.venv\Scripts\python`.

    .venv\Scripts\python -m lecture_indexer lecture.mp4 --title "..." --author "..." --license "CC BY-NC-SA 4.0"

The page is written to `out/<video name>/index.html`. Run with `--help` for all
options, such as `--language pl` or `--llm` to choose another language model.

## How it works

| Step | Tools |
|---|---|
| Slide changes | PySceneDetect, OpenCV |
| Slide text | EasyOCR |
| Speech | Whisper (faster-whisper) |
| Abstracts, keywords, quiz | Qwen3-4B |
| Fact check | multilingual-e5 finds passages, mDeBERTa tests whether they support the sentence |

## Rights and reliability

- Videos are processed on your own computer and never uploaded.
- The page credits the lecturer and shows the licence, or warns if none is stated.
- Quiz questions whose answer cannot be confirmed in the lecture are dropped.
- The fact check tells whether the lecture says something, not whether it is true, and it can be wrong.

## Measured on one lecture

MIT 6.0002, lecture 1 (41 minutes, 360p video):

- Speech: 3.2% word error rate against the official subtitles (`evaluate.py`).
- Fact check: 12 of 12 false statements rejected, 10 of 12 true ones confirmed (small hand-written set).
- Text in very small print, such as a code editor in a 360p video, is read badly.
