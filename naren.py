"""Compatibility entry point for the original person detection demo."""
from Final_detect import main


if __name__ == "__main__":
    main("person", "yolov5su.pt", "alert.wav")
