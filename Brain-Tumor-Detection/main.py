from roboflow import Roboflow
rf = Roboflow(api_key="riMiboxeLKguBWpBlc7J")
project = rf.workspace().project("brain-tumor-detection-vbopi")
model = project.version(1).model

print(model.predict("b.jpg" , confidence=40, overlap=30).json())

model.predict("b.jpg" , confidence=40, overlap=30).save("bb.jpg")



