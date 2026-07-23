import os
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration

# Load BLIP model
print("Loading BLIP model...")
processor = BlipProcessor.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)
model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

frames_folder = "temp/frames"
output_file = "outputs/captions.txt"

os.makedirs("outputs", exist_ok=True)

with open(output_file, "w", encoding="utf-8") as outfile:

    images = sorted(
        [
            f
            for f in os.listdir(frames_folder)
            if f.lower().endswith((".jpg", ".jpeg", ".png"))
        ]
    )

    for image_name in images:

        image_path = os.path.join(frames_folder, image_name)

        print(f"Processing {image_name}...")

        image = Image.open(image_path).convert("RGB")

        inputs = processor(images=image, return_tensors="pt")

        output = model.generate(**inputs)

        caption = processor.decode(output[0], skip_special_tokens=True)

        outfile.write(f"{image_name}: {caption}\n")

print("\nCaption generation completed!")
print(f"Captions saved to {output_file}")