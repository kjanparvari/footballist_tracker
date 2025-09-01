# Footballist Tracker

Team-aware football player tracking using Segment Anything (SAM) for player initialization and OpenCV CSRT trackers for frame-to-frame tracking.

## Sample Output

### Chosen Players

![Chosen players selected for tracking](sample_output/chosen_players.png)

### Segmentation And Tracking

<video src="sample_output/output_compressed.mp4" controls width="100%">
  Your browser does not support the video tag.
</video>

[View the sample segmentation and tracking video](sample_output/output_compressed.mp4)

## Setup

Use Python 3.10 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
```

If you prefer installing from the requirements file:

```bash
python -m pip install -r requirements.txt
```

## Download The SAM Checkpoint

```bash
python scripts/download_sam_model.py --model-type vit_b
```

This downloads `models/sam_vit_b_01ec64.pth`, the smallest SAM checkpoint.
Use `--model-type vit_h` only if you have enough RAM or a GPU runtime.

## Run Tracking

```python
from footballist_tracker import TeamAwareTracker

tracker = TeamAwareTracker(
    sam_checkpoint="models/sam_vit_b_01ec64.pth",
    model_type="vit_b",
)

tracker.track_video(
    video_path="clips/test (26).mp4",
    output_path="output_tracked.mp4",
)
```

## Run Tracking With Evaluation

```python
from footballist_tracker import TeamAwareTracker

tracker = TeamAwareTracker(
    sam_checkpoint="models/sam_vit_b_01ec64.pth",
    model_type="vit_b",
)

tracker.track_video_with_evaluation_multi_player(
    video_path="clips/test (26).mp4",
    output_path="output_tracked.mp4",
    results_dir="results",
)
```

## Run Tracking Without A GUI

Use `run_headless.py` for Google Colab, servers, or other environments where
OpenCV windows and mouse callbacks are unavailable.

First save the first frame so you can inspect it and choose player coordinates:

```bash
python run_headless.py \
  --video "clips/test (26).mp4" \
  --save-first-frame first_frame.jpg
```

Then run tracking with one or more player points:

```bash
python run_headless.py \
  --video "clips/test (26).mp4" \
  --output output_tracked.mp4 \
  --point 320,240 \
  --point 480,260,1
```

Point format is `x,y` or `x,y,team`. If the team is omitted, team IDs alternate
between `0` and `1`.

You can also pass all points as one argument, which is convenient in notebooks:

```bash
python run_headless.py \
  --video "clips/test (26).mp4" \
  --output output_tracked.mp4 \
  --points "320,240;480,260,1"
```

The older import remains available:

```python
from team_aware_tracker import TeamAwareTracker
```

## Interactive Controls

- Left click: select a player.
- 1, 2, 3: switch team color.
- Space: start segmentation/tracking.
- R: reset selections.
- Q: quit.

## Outputs

- Output video: written to `output_path` when provided.
- Evaluation files: written under `results/`.
- Sample videos: kept under `clips/` with their original filenames.

## License

Apache License 2.0. See `LICENSE` for details.
