import argparse
from pathlib import Path


def parse_point(value):
    parts = value.split(",")
    if len(parts) not in (2, 3):
        raise argparse.ArgumentTypeError(
            "points must use x,y or x,y,team format"
        )

    try:
        x = int(parts[0])
        y = int(parts[1])
        team_id = int(parts[2]) if len(parts) == 3 else None
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            "point coordinates and team IDs must be integers"
        ) from exc

    return x, y, team_id


def parse_points_arg(value):
    points = []
    for raw_point in value.split(";"):
        raw_point = raw_point.strip()
        if raw_point:
            points.append(parse_point(raw_point))
    return points


def save_first_frame(video_path, output_path):
    import cv2

    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        raise RuntimeError(f"Could not open video {video_path}")

    ret, frame = cap.read()
    cap.release()
    if not ret:
        raise RuntimeError("Could not read first frame")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    if not cv2.imwrite(str(output_path), frame):
        raise RuntimeError(f"Could not write preview frame {output_path}")

    print(f"Saved first frame to: {output_path}")


def collect_points(args):
    parsed_points = []

    for point in args.point:
        parsed_points.append(point)

    for group in args.points:
        parsed_points.extend(group)

    points = [(x, y) for x, y, _team_id in parsed_points]
    team_ids = [
        team_id if team_id is not None else idx % 2
        for idx, (_x, _y, team_id) in enumerate(parsed_points)
    ]

    return points, team_ids


def main():
    parser = argparse.ArgumentParser(
        description="Run football tracking without OpenCV GUI windows."
    )
    parser.add_argument(
        "--video",
        default="clips/test (26).mp4",
        help="Input video path.",
    )
    parser.add_argument(
        "--output",
        default="output_tracked.mp4",
        help="Output MP4 path.",
    )
    parser.add_argument(
        "--sam-checkpoint",
        default="models/sam_vit_b_01ec64.pth",
        help="Path to the SAM checkpoint.",
    )
    parser.add_argument(
        "--model-type",
        default="vit_b",
        help="SAM model type, such as vit_h, vit_l, or vit_b.",
    )
    parser.add_argument(
        "--point",
        action="append",
        default=[],
        type=parse_point,
        help="Player point as x,y or x,y,team. Repeat for multiple players.",
    )
    parser.add_argument(
        "--points",
        action="append",
        default=[],
        type=parse_points_arg,
        help='Semicolon-separated points, for example "320,240;480,260,1".',
    )
    parser.add_argument(
        "--save-first-frame",
        help="Save the first frame as an image and exit unless points are provided.",
    )

    args = parser.parse_args()

    video_path = Path(args.video)
    output_path = Path(args.output)

    points, team_ids = collect_points(args)
    for team_id in team_ids:
        if team_id not in (0, 1, 2):
            parser.error("team IDs must be 0, 1, or 2")

    if args.save_first_frame:
        save_first_frame(video_path, Path(args.save_first_frame))
        if not points:
            return

    if not points:
        parser.error(
            "provide at least one --point/--points value, or use "
            "--save-first-frame to choose coordinates first"
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)

    from footballist_tracker import TeamAwareTracker

    tracker = TeamAwareTracker(
        sam_checkpoint=args.sam_checkpoint,
        model_type=args.model_type,
    )
    tracker.track_video_headless(
        video_path=str(video_path),
        output_path=str(output_path),
        points=points,
        team_ids=team_ids,
    )


if __name__ == "__main__":
    main()
