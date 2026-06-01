import random

def detect_faces(image_description):
    image_description = image_description.lower()
    
    face_data = {
        "person": {
            "faces_detected": random.randint(1, 3),
            "confidence": f"{random.randint(85, 99)}%",
            "emotion": random.choice(["Happy", "Neutral", "Surprised"])
        },
        "group": {
            "faces_detected": random.randint(3, 10),
            "confidence": f"{random.randint(80, 95)}%",
            "emotion": random.choice(["Happy", "Excited", "Neutral"])
        },
        "crowd": {
            "faces_detected": random.randint(10, 50),
            "confidence": f"{random.randint(75, 90)}%",
            "emotion": random.choice(["Mixed", "Happy", "Neutral"])
        },
        "selfie": {
            "faces_detected": 1,
            "confidence": f"{random.randint(90, 99)}%",
            "emotion": random.choice(["Happy", "Smiling", "Neutral"])
        }
    }
    
    for key in face_data:
        if key in image_description:
            data = face_data[key]
            print("\n🔍 Face Detection Results:")
            print(f"Faces Detected: {data['faces_detected']}")
            print(f"Confidence: {data['confidence']}")
            print(f"Emotion: {data['emotion']}")
            return
    
    print("\n🔍 Face Detection Results:")
    print(f"Faces Detected: {random.randint(1, 5)}")
    print(f"Confidence: {random.randint(80, 95)}%")
    print(f"Emotion: {random.choice(['Happy', 'Neutral', 'Surprised'])}")

print(" Face Detection & Recognition System")
print("Image types: person, group, crowd, selfie")

while True:
    user = input("\nEnter image type (or 'quit' to exit): ")
    if user.lower() == "quit":
        print("Thank you!")
        break
    detect_faces(user)