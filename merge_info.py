import os

# File paths
transcript_file = "outputs/transcript.txt"
ocr_file = "outputs/ocr.txt"
captions_file = "outputs/captions.txt"
merged_file = "outputs/merged_prompt.txt"

# Read files
with open(transcript_file, "r", encoding="utf-8") as f:
    transcript = f.read()

with open(ocr_file, "r", encoding="utf-8") as f:
    ocr = f.read()

with open(captions_file, "r", encoding="utf-8") as f:
    captions = f.read()

# Create prompt
prompt = f"""
You are an AI financial video analyst.

Analyze the following information extracted from a financial video and produce
a comprehensive summary.

========================
TRANSCRIPT
========================
{transcript}

========================
OCR TEXT
========================
{ocr}

========================
IMAGE CAPTIONS
========================
{captions}

Instructions:
1. Summarize the video's main topic.
2. Mention all important companies, stocks, cryptocurrencies, or indices.
3. Explain the important financial discussion.
4. Ignore duplicate information.
5. Produce a clear summary in 8-10 bullet points.
"""

# Save merged prompt
with open(merged_file, "w", encoding="utf-8") as f:
    f.write(prompt)

print("Merged prompt created successfully!")
print("Saved to:", merged_file)