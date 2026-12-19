# Monkey Guard

[![Monkey Guard checks](https://github.com/Dharaniteja19/Monkey-Guard/actions/workflows/monkey-guard.yml/badge.svg?branch=main)](https://github.com/Dharaniteja19/Monkey-Guard/actions/workflows/monkey-guard.yml)

## Automated test results

[Run #2](https://github.com/Dharaniteja19/Monkey-Guard/actions/runs/49486146154) **passed** on 15 December 2026 at commit [`221224f`](https://github.com/Dharaniteja19/Monkey-Guard/commit/221224f62c80c8c9520ddaa55314f019894c6c7f) using Python 3.11 on Ubuntu. GitHub reported no warnings.

| Check | Result | What the test verified |
| --- | --- | --- |
| Alarm timing | 2/2 passed | Interrupted detections reset the timer. The alert stops on exit or timeout and can rearm. |
| Class matching | 2/2 passed | The bundled monkey label resolves correctly. Exact matches take priority and unrelated labels are rejected. |
| CPU inference | 2/2 models passed | `best.pt` and `yolov5su.pt` each processed a blank 320 × 320 frame and returned an annotated image of the expected size. |
| Audio decoding | 2/2 files passed | Pygame loaded `alert1.mp3` and `alert.wav` with a silent audio driver and confirmed both had positive duration. |

These checks do not measure detection accuracy, Raspberry Pi performance, live camera input or speaker output.

The badge shows the latest manual run on `main`. To repeat the checks, open [Monkey Guard checks](https://github.com/Dharaniteja19/Monkey-Guard/actions/workflows/monkey-guard.yml), select **Run workflow**, choose `main` and confirm.


## YOLOv5 evaluation from the project report

The Monkey Guard project report records 67.5% mAP at IoU 0.5 across two classes. Average precision was 67.9% for monkeys and 67.1% for humans. These results apply to the YOLOv5 evaluation in the report. The current YOLOv8 implementation needs a separate evaluation.

| Precision vs. recall | Precision vs. confidence |
| --- | --- |
| [![Precision vs. recall. AP at IoU 0.5 was 67.9% for monkeys and 67.1% for humans.](assets/monkey-precision-recall.png)](assets/monkey-precision-recall.png) | [![Precision vs. confidence. Overall precision reached 1.00 at a confidence threshold of 0.945.](assets/monkey-precision-confidence.png)](assets/monkey-precision-confidence.png) |

At a confidence threshold of 0.945, precision reached 1.00. The curve does not show how many detections were missed at that threshold.

## Run locally

Use Python 3.11 in a virtual environment. From the repository root, run the timing and label tests with no camera or third-party packages required.

```sh
python -m unittest -v test_alert
```

For live detection, use a desktop session with a camera, speakers and a compatible PyTorch build. Start at low volume.

```sh
python -m pip install -r requirements.txt
python Final_detect.py --camera 0 --label monkey
```

Press **q** in the video window to exit. The default files are `best.pt` and `alert1.mp3` beside the script. Use `--model` and `--audio` to choose other files. Labels are case-insensitive. The default `monkey` also matches the bundled checkpoint's class `monkey 2 - v2 2024-05-12 1-49am`. Exact matches take priority. Other labels must match a class in the model. Use only trusted weights.

The default `--delay 5 --duration 25` settings allow one alarm per continuous sighting. A frame without the target stops playback and rearms the timer. The tests use a mock sound object and do not validate model accuracy or hardware. The separate `naren.py` demo targets people with the bundled `yolov5su.pt` weights.


**Raspberry Pi 4** · **YOLOv8** · **OpenCV**

Monkey Guard monitors a live camera feed for monkeys near farms, homes and campuses. A short confirmation window filters out brief detections before the alarm sounds.

[Hardware](#system-architecture) · [Detection script](Final_detect.py) · [Model weights](best.pt) · [Dependencies](requirements.txt) · [Limitations](#limitations)

| Input | Confirmation | Response |
| --- | --- | --- |
| Live video | 5 seconds of continuous detection | Up to 25 seconds of audio, ending early if the monkey leaves |

---

# Project Objectives

- Develop an automated monkey detection system using AI  
- Enable real-time monitoring using Raspberry Pi and camera module  
- Trigger an alarm system to deter monkey intrusions  
- Provide an affordable and scalable security solution  
- Minimize property damage and improve human safety  

---

# System Architecture

<img width="1280" height="960" alt="components" src="https://github.com/user-attachments/assets/0040ba54-208b-49ef-abfe-7928d79d0699" />

The system consists of the following components:

* **Camera Module** – Captures real-time video feed  
* **Raspberry Pi 4** – Processes frames and runs AI model  
* **YOLOv8 Model** – Detects monkeys in real time  
* **Detection Logic** – Confirms intrusion based on time threshold  
* **Alarm System** – Activates siren for deterrence  

---

# Working Principle

1. Camera continuously captures live video  
2. Frames are processed using the YOLOv8 model  
3. If a monkey is detected continuously for **5 seconds**, intrusion is confirmed  
4. Alarm system is triggered for up to **25 seconds**  
5. System resets once the monkey leaves the frame  

---

# System Specifications

| Feature              | Specification                     |
|---------------------|----------------------------------|
| Processing Unit     | Raspberry Pi 4                   |
| Detection Model     | YOLOv8                           |
| Input               | Live Camera Feed                 |
| Detection Type      | Real-Time Object Detection       |
| Alarm Duration      | 25 seconds                       |
| Confirmation Time   | 5 seconds                        |
| Deployment          | Edge Device (Standalone System)  |

---

# AI Model Details

- **Model Used:** YOLOv8  
- **Framework:** PyTorch  
- **Dataset:**
  - COCO Dataset (base training)
  - Custom Monkey Dataset (~5000 images)  
- **Classes Detected:** Monkey (various poses and group scenarios)  

---

# Hardware Components

- Raspberry Pi 4  
- Camera Module  
- Buzzer / Speaker (Alarm System)  
- Power Supply (Battery / Optional Solar)  

---

# Software Stack

- Python  
- OpenCV  
- PyTorch  
- YOLOv8  
- NumPy  

---


# Detection Algorithm

The system uses a **time-based confirmation mechanism**:

- Detection must persist for **5 continuous seconds**
- Reduces false positives from noise or temporary objects
- Ensures reliable intrusion detection

---

# Alarm System

- Triggered after confirmed detection  
- Runs for up to **25 seconds**  
- Stops early if the monkey exits the frame  
- Uses high-frequency sound for deterrence  

---

# Simulation & Testing

- Tested in real-world environments:
  - Farms  
  - Residential areas  
  - Open spaces  

- Metrics Evaluated:
  - Detection Accuracy  
  - False Alarm Rate  
  - Response Time  

---

# Limitations

- Performance depends on lighting conditions  
- Limited by Raspberry Pi processing power  
- Requires retraining for different environments  

---

# Future Improvements

The following features are planned but not yet implemented:

- Mobile App Integration (real-time alerts)  
- Thermal Imaging (night detection)  
- Automated Water Sprinkler System  
- Multi-camera support  
- Solar-powered deployment  

---

# Applications

- Agricultural fields  
- Residential areas  
- Hostels and campuses  
- Wildlife monitoring zones  

---

# Author

**Dharani Teja**  
ECE Student  

### Interests:
- AI & Machine Learning  
- Embedded Systems  
- Computer Vision  
- Digital System Design  

---

# License

See the [LICENSE](LICENSE) file for the terms included with this repository.
