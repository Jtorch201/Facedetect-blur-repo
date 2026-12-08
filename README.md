# facedetect-blur

A small face-blurring tool built on two pretrained detectors, plus a measurement of where it fails.

Give it an image and it finds the faces, blurs them, and reports how many it found and how much of the frame they cover. It detects that a face is present and where; it does **not** identify anyone, and it keeps nothing except the output image.

![Example output](docs/example_output.png)

*Example output on a synthetic (generated) face.*

## What's in it

| Module | What it does |
|---|---|
| `facedetect/detect.py` | Runs YOLOv8-nano over an image and returns labelled boxes; writes detections to CSV |
| `facedetect/boxes.py` | `iou` (box overlap) and `filter_detections` (drop weak or wrong-class detections) |
| `facedetect/faces.py` | Finds faces with MediaPipe's short-range BlazeFace model and returns `(x1, y1, x2, y2)` boxes |
| `facedetect/app.py` | `process()`: blurs each face box and returns a new image plus a report |
| `facedetect/audit.py` | Measures the detection rate per group and names the worst-served one |
| `demo.py` | Command-line entry point |

```
image ─► detect_faces ─► face boxes ─┬─► process ─► blurred image + report
                                     └─► audit   ─► detection rate per group
```

## Result: it misses small faces

On the synthetic face corpus I tested against, faces were split by apparent size, a stand-in for distance from the camera.

| Group | Face size | Detection rate |
|---|---|---|
| near | 200–260 px | 1.00 |
| far | 90–120 px | 0.07 |

For a privacy tool, this matters: a face the detector misses stays visible, and nothing warns you.

### What this does and doesn't show

- It shows a gap caused by **face size**. The size was imposed when the test images were composited, so it is a capture condition and not a property of any person.
- It says nothing about skin tone, gender or other demographic differences. Those are documented in published research on face detection, but this test did not measure them. The faces were machine-generated, so a gap along those lines could come from the detector or from the generator, and this data can't separate the two.
- A "hit" means the detector found *any* face in the image. The box was not checked against the true location.
- The detector is a short-range model run on synthetic images, so results may not carry over to real photographs.

## Setup

**Python 3.12 is required.** MediaPipe does not publish installers for 3.13 or newer.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Download the two model files into `provided/models/` (they are not committed):

- `yolov8n.pt` — Ultralytics YOLOv8-nano weights (AGPL-3.0)
- `face_detection_short_range.tflite` — MediaPipe's short-range face detector (Apache-2.0), from the model card at <https://ai.google.dev/edge/mediapipe/solutions/vision/face_detector>. Save it under that filename.

Ultralytics reports usage by default. To turn that off:

```bash
python -c "import ultralytics; ultralytics.settings.update({'sync': False})"
```

## Usage

```bash
python demo.py path/to/photo.jpg
```

Output: `photo_blurred.png`, plus a report such as `{'n_faces': 1, 'mode': 'blur', 'coverage': 0.035}`.

## Credits

Built by [YOUR NAME] and [PARTNER NAME]. [YOUR NAME] wrote the detection, box and face modules; [PARTNER NAME] wrote the app and the audit. Developed with help from Claude (AI assistant).

Originally a two-person project for AI 2000.

## License

[Choose before publishing. Note that Ultralytics YOLO is AGPL-3.0 and this project depends on it.]
