from pathlib import Path
import argparse

import requests


MODELS = {
    "vit_b": (
        "https://dl.fbaipublicfiles.com/segment_anything/sam_vit_b_01ec64.pth",
        "sam_vit_b_01ec64.pth",
    ),
    "vit_l": (
        "https://dl.fbaipublicfiles.com/segment_anything/sam_vit_l_0b3195.pth",
        "sam_vit_l_0b3195.pth",
    ),
    "vit_h": (
        "https://dl.fbaipublicfiles.com/segment_anything/sam_vit_h_4b8939.pth",
        "sam_vit_h_4b8939.pth",
    ),
}


def main():
    parser = argparse.ArgumentParser(description="Download a SAM checkpoint.")
    parser.add_argument(
        "--model-type",
        choices=sorted(MODELS),
        default="vit_b",
        help="SAM model checkpoint to download.",
    )
    parser.add_argument(
        "--output-dir",
        default="models",
        help="Directory where the checkpoint should be saved.",
    )
    args = parser.parse_args()

    model_url, filename = MODELS[args.model_type]
    output_path = Path(args.output_dir) / filename
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with requests.get(model_url, stream=True, timeout=30) as response:
        response.raise_for_status()
        with output_path.open("wb") as output_file:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    output_file.write(chunk)

    print(f"Downloaded {args.model_type} SAM checkpoint to {output_path}")


if __name__ == "__main__":
    main()
