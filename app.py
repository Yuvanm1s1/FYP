

from flask import Flask, request, jsonify, render_template
import whisper
import numpy as np
import io
import traceback
from pydub import AudioSegment

app = Flask(__name__)

# Load Whisper model (medium for now; can change to "large" later)
model = whisper.load_model("medium")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/transcribe', methods=['POST'])
def transcribe_audio():
    try:
        audio_bytes = request.data

        # Decode WebM/Opus using ffmpeg
        audio = AudioSegment.from_file(io.BytesIO(audio_bytes), format="webm")
        print("Audio length (ms):", len(audio))

        if len(audio) == 0:
            return jsonify({"error": "Empty audio received"}), 400

        # Resample to 16kHz mono
        audio = audio.set_frame_rate(16000).set_channels(1)

        # Convert to numpy float32
        samples = np.array(audio.get_array_of_samples()).astype(np.float32)
        samples /= np.iinfo(audio.array_type).max  # normalize [-1,1]

        # Pad/trim and compute log-Mel spectrogram
        samples = whisper.pad_or_trim(samples)
        mel = whisper.log_mel_spectrogram(samples).to(model.device)

        # Detect language (still useful for English detection)
        _, probs = model.detect_language(mel)
        detected_lang = max(probs, key=probs.get)
        print("Detected language:", detected_lang)

        # --- Step 1: Transcribe ---
        if detected_lang == "en":
            # If audio is English, just transcribe directly
            options_transcribe = whisper.DecodingOptions(task="transcribe", language="en", fp16=False)
        else:
            # Force Tamil transcription if not English
            options_transcribe = whisper.DecodingOptions(task="transcribe", language="ta", fp16=False)

        result_transcribe = whisper.decode(model, mel, options_transcribe)
        original_text = result_transcribe.text.strip()
        print("Original transcript:", original_text)

        # --- Step 2: Translate to English ---
        options_translate = whisper.DecodingOptions(task="translate", fp16=False)
        result_translate = whisper.decode(model, mel, options_translate)
        english_text = result_translate.text.strip()
        print("English translation:", english_text)

        return jsonify({
            "original_text": original_text,
            "language": "en" if detected_lang == "en" else "ta",
            "english_text": english_text
        })

    except Exception as e:
        print("Error during transcription:\n", traceback.format_exc())
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
