import random

def generate_caption(image_type):
    image_type = image_type.lower()
    
    captions = {
        "beach": [
            "A beautiful beach with golden sand and blue waves",
            "Peaceful ocean view with clear blue sky",
            "Sunset at the beach with gentle waves"
        ],
        "mountain": [
            "A majestic mountain covered with snow",
            "Beautiful green mountains under cloudy sky",
            "Scenic mountain view with trees and river"
        ],
        "city": [
            "A busy city street with tall buildings",
            "Night view of city with bright lights",
            "Modern cityscape with skyscrapers"
        ],
        "forest": [
            "A dense green forest with tall trees",
            "Sunlight passing through the forest trees",
            "Beautiful forest path covered with leaves"
        ],
        "food": [
            "A delicious plate of freshly cooked food",
            "Colorful and tasty meal on a table",
            "Mouth watering dish ready to serve"
        ]
    }
    
    if image_type in captions:
        return random.choice(captions[image_type])
    else:
        return "A beautiful image capturing a wonderful moment"

print("🗾 Image Captioning System")
print("Available types: beach, mountain, city, forest, food")

while True:
    user = input("\nEnter image type (or 'quit' to exit): ")
    if user.lower() == "quit":
        print("Thank you!")
        break
    caption = generate_caption(user)
    print("Generated Caption:", caption)