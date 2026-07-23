import easyocr
import os

# Initialize OCR reader
reader = easyocr.Reader(['en'])

frames_folder = "temp/frames"
output_file = "outputs/ocr.txt"

# Create outputs folder if it doesn't exist
os.makedirs("outputs", exist_ok=True)

with open(output_file, "w", encoding="utf-8") as outfile:

    # Process every frame
    for image_name in sorted(os.listdir(frames_folder)):

        if image_name.endswith((".jpg", ".png", ".jpeg")):

            image_path = os.path.join(frames_folder, image_name)

            print(f"Processing {image_name}...")

            result = reader.readtext(image_path, detail=0)

            outfile.write(f"===== {image_name} =====\n")

            if len(result) == 0:
                outfile.write("No text found.\n\n")
            else:
                for text in result:
                    outfile.write(text + "\n")

                outfile.write("\n")

print("OCR completed!")
print(f"Results saved to {output_file}")