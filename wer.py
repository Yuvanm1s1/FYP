


#tamil
import os
import whisper
from jiwer import wer
import re

# Load Whisper model (you can switch to "large" for better Tamil accuracy)
model = whisper.load_model("medium")

# Path to your Tamil test dataset
data_dir = "test_data_tamil/clean"

# Collect all wav files
wav_files = [f for f in os.listdir(data_dir) if f.endswith(".wav")]

total_references = []
total_hypotheses = []

# Normalization function (removes punctuation/spaces inconsistencies)
def normalize(text):
    text = text.lower()                          # lowercase
    text = re.sub(r"[^\w\s\u0B80-\u0BFF]", "", text)  # keep Tamil + alphanum
    text = re.sub(r"\s+", " ", text)             # collapse multiple spaces
    return text.strip()

for wav_file in wav_files:
    base_name = os.path.splitext(wav_file)[0]
    wav_path = os.path.join(data_dir, wav_file)
    txt_path = os.path.join(data_dir, base_name + ".txt")

    # Load reference text
    with open(txt_path, "r", encoding="utf-8") as f:
        reference = f.read().strip()

    # Run Whisper transcription in Tamil
    result = model.transcribe(wav_path, language="ta")
    hypothesis = result["text"].strip()

    # Normalize both
    ref_norm = normalize(reference)
    hyp_norm = normalize(hypothesis)

    print(f"\nFile: {wav_file}")
    print(f"Reference: {reference}")
    print(f"Hypothesis: {hypothesis}")
    print(f"Normalized Reference: {ref_norm}")
    print(f"Normalized Hypothesis: {hyp_norm}")

    # Collect for WER calculation
    total_references.append(ref_norm)
    total_hypotheses.append(hyp_norm)

# Compute overall WER
error = wer(total_references, total_hypotheses)
print("\n✅ Overall Tamil WER:", error)
