"""Camera alert. Run with --help for configuration."""
import argparse
from pathlib import Path
from time import monotonic

ROOT = Path(__file__).resolve().parent


class Alert:
    def __init__(self, sound, delay=5, duration=25):
        self.sound = sound
        self.delay = delay
        self.duration = duration
        self.first = self.started = None
        self.active = False

    def update(self, seen, now):
        if not seen:
            if self.active:
                self.sound.stop()
            self.first = self.started = None
            self.active = False
        elif self.first is None:
            self.first = now
        elif self.started is None and now - self.first >= self.delay:
            self.sound.play(loops=-1, maxtime=int(self.duration * 1000))
            self.started = now
            self.active = True
        elif self.active and now - self.started >= self.duration:
            self.sound.stop()
            self.active = False


def target_ids(names, label):
    """Resolve exact labels first, then the bundled dataset's monkey alias."""
    items = names.items() if isinstance(names, dict) else enumerate(names)
    classes = {i: name.strip().casefold() for i, name in items}
    key = label.strip().casefold()
    exact = [i for i, name in classes.items() if name == key]
    if exact or key != "monkey":
        return exact
    return [i for i, name in classes.items()
            if name == "monkey 2 - v2 2024-05-12 1-49am"]


def main(default_label="monkey", weights="best.pt", audio="alert1.mp3"):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, default=ROOT / weights)
    parser.add_argument("--audio", type=Path, default=ROOT / audio)
    parser.add_argument("--label", default=default_label)
    parser.add_argument("--camera", type=int, default=0)
    parser.add_argument("--delay", type=float, default=5)
    parser.add_argument("--duration", type=float, default=25)
    args = parser.parse_args()
    if not (0 < args.delay < float("inf") and 0.001 <= args.duration <= 86400):
        parser.error("Use a positive delay and a duration of 0.001 to 86400 seconds")
    for path in (args.model, args.audio):
        if not path.is_file():
            parser.error(f"Missing file: {path}")

    try:
        import cv2
        from pygame import mixer
        from ultralytics import YOLO
    except ImportError as exc:
        parser.error(f"{exc}. Run python -m pip install -r requirements.txt")

    model = YOLO(str(args.model))
    targets = target_ids(model.names, args.label)
    if not targets:
        parser.error(f"Unknown label {args.label}. Available: {model.names}")
    cap = cv2.VideoCapture(args.camera)
    try:
        if not cap.isOpened():
            raise RuntimeError("Cannot open camera")
        mixer.init()
        alarm = Alert(mixer.Sound(str(args.audio)), args.delay, args.duration)
        while True:
            ok, frame = cap.read()
            if not ok:
                raise RuntimeError("Camera frame unavailable")
            result = model(frame, classes=targets, conf=0.5, verbose=False)[0]
            alarm.update(len(result.boxes) > 0, monotonic())
            cv2.imshow("Detection", result.plot())
            if cv2.waitKey(1) & 255 == ord("q"):
                break
    finally:
        cap.release()
        mixer.quit()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
