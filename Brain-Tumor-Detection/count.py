import os

from roboflow import Roboflow
import supervision as sv

# API key is read from the environment so it is never committed to the repo.
# Set it first:  export ROBOFLOW_API_KEY="your_key"   (PowerShell: $env:ROBOFLOW_API_KEY="your_key")
rf = Roboflow(api_key=os.environ["ROBOFLOW_API_KEY"])
project = rf.workspace().project("brain-tumor-detection-vbopi")
model = project.version(1).model

result = model.predict("b.jpg", confidence=40, overlap=30).json()

detections = sv.Detections.from_roboflow(result)

# Total number of detections
print(len(detections))

# Count only tumor detections (class_id == 0)
detections = detections[detections.class_id == 0]
print(len(detections))
