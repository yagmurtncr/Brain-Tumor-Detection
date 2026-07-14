import os

from roboflow import Roboflow

# API key is read from the environment so it is never committed to the repo.
# Set it first:  export ROBOFLOW_API_KEY="your_key"   (PowerShell: $env:ROBOFLOW_API_KEY="your_key")
rf = Roboflow(api_key=os.environ["ROBOFLOW_API_KEY"])
project = rf.workspace().project("brain-tumor-detection-vbopi")
model = project.version(1).model

# Run detection on a sample image and print the JSON result
print(model.predict("b.jpg", confidence=40, overlap=30).json())

# Save the annotated prediction
model.predict("b.jpg", confidence=40, overlap=30).save("bb.jpg")
