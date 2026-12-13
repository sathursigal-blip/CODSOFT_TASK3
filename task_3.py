from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import torch

# Load the pre-trained BLIP model
print("Loading Image Captioning AI Model...")

model_name = "Salesforce/blip-image-captioning-base"

processor = BlipProcessor.from_pretrained(model_name)
model = BlipForConditionalGeneration.from_pretrained(model_name)

print("AI Model loaded successfully!")


# Function to generate an image caption
def generate_caption(image_path):

    try:
        # Open the image
        image = Image.open(image_path).convert("RGB")

        # Process the image
        inputs = processor(image, return_tensors="pt")

        # Generate caption
        with torch.no_grad():
            output = model.generate(
                **inputs,
                max_new_tokens=50
            )

        # Convert generated tokens into text
        caption = processor.decode(
            output[0],
            skip_special_tokens=True
        )

        return caption

    except FileNotFoundError:
        return "Error: Image file not found."

    except Exception as e:
        return f"Error: {e}"


# Main program
print("\n===== IMAGE CAPTIONING AI =====")

image_path = input("Enter the image path: ")

caption = generate_caption(image_path)

print("\nGenerated Caption:")
print(caption)

