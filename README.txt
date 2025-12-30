# Motion Detection System – Python & OpenCV

This project was developed as part of a Python programming course.

The application uses computer vision techniques to detect motion from a live video stream,
highlight moving objects, and log motion events with timestamps.

## Features
- Real-time motion detection using OpenCV
- Noise reduction using Gaussian blur and contour filtering
- Bounding boxes drawn around detected motion
- Automatic logging of motion start and end times
- CSV export of detected events

## Technologies
- Python 3
- OpenCV
- Pandas

## How It Works
The system captures a reference frame and compares it with subsequent frames to detect
significant differences. When motion is detected, the event is recorded along with its
start and end time.

## How to Run
1. Install dependencies:
pip install opencv-python
pip install pandas

2. Run the script:
python main.py

3. Press `q` to exit the application.

## Notes
This project was created for learning purposes as part of a structured course.
A webcam is required to run the application.
