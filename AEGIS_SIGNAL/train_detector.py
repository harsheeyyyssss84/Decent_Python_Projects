"""Train a detector for people, wheelchairs, and white canes.

The dataset must be annotated in Ultralytics YOLO detection format and described
in dataset.yaml. This script does not create or provide training images.
"""

from pathlib import Path
import shutil

from ultralytics import YOLO


PROJECT_DIR = Path(__file__).resolve().parent
DATA_YAML = PROJECT_DIR / "dataset.yaml"
OUTPUT_PROJECT = PROJECT_DIR / "training_runs"
MODEL_OUTPUT = PROJECT_DIR / "models" / "accessibility_best.pt"

# Small pretrained detector. The training dataset must contain the three
# project classes listed in dataset.yaml.
STARTING_MODEL = "yolo26n.pt"


def main():
    if not DATA_YAML.exists():
        raise SystemExit(
            "dataset.yaml is missing. Copy dataset.yaml.example to dataset.yaml, "
            "set its dataset path, and prepare annotated train/val images first."
        )

    model = YOLO(STARTING_MODEL)
    result = model.train(
        data=str(DATA_YAML),
        epochs=100,
        imgsz=640,
        batch=4,
        workers=0,  # Recommended for predictable Windows training startup.
        device="cpu",
        project=str(OUTPUT_PROJECT),
        name="accessibility_detector",
        exist_ok=True,
    )

    best_weights = Path(result.save_dir) / "weights" / "best.pt"
    if not best_weights.exists():
        raise SystemExit(f"Training finished, but weights were not found at {best_weights}")

    MODEL_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(best_weights, MODEL_OUTPUT)
    print(f"Saved trained model to: {MODEL_OUTPUT}")


if __name__ == "__main__":
    main()