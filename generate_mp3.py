# import os
# from gtts import gTTS
# from pydub import AudioSegment

# # Sentences for test data
# sentences = [
#     "Hello, how are you?",
#     "I am going to school.",
#     "Please open the door.",
#     "The weather is very hot today.",
#     "She is reading a book."
# ]

# # Output folder
# output_dir = "test_data/clean"
# os.makedirs(output_dir, exist_ok=True)

# for i, sentence in enumerate(sentences, 1):
#     base_name = f"sentence_{i}"
#     mp3_path = os.path.join(output_dir, base_name + ".mp3")
#     wav_path = os.path.join(output_dir, base_name + ".wav")
#     txt_path = os.path.join(output_dir, base_name + ".txt")

#     # Step 1: Generate speech as MP3
#     tts = gTTS(text=sentence, lang="en")
#     tts.save(mp3_path)
#     print(f"Saved: {mp3_path}")

#     # Step 2: Convert MP3 to WAV (16kHz, mono)
#     sound = AudioSegment.from_mp3(mp3_path)
#     sound = sound.set_frame_rate(16000).set_channels(1)
#     sound.export(wav_path, format="wav")
#     print(f"Converted to: {wav_path}")

#     # Step 3: Save transcript
#     with open(txt_path, "w", encoding="utf-8") as f:
#         f.write(sentence.strip())
#     print(f"Transcript saved: {txt_path}")

# print("\n✅ Test data generation complete! Check the 'test_data/clean/' folder.")




import os
from gtts import gTTS
from pydub import AudioSegment

# Tamil sentences for test data
sentences = [
    "வணக்கம்",          # Hello
    "நான் பள்ளிக்கு செல்கிறேன்",  # I am going to school
    "தயவுசெய்து கதவைத் திறக்கவும்", # Please open the door
    "இன்று வானிலை மிகவும் சூடாக உள்ளது", # The weather is very hot today
    "அவள் ஒரு புத்தகம் படிக்கிறாள்"    # She is reading a book
]

# Output folder
output_dir = "test_data_tamil/clean"
os.makedirs(output_dir, exist_ok=True)

for i, sentence in enumerate(sentences, 1):
    base_name = f"tamil_sentence_{i}"
    mp3_path = os.path.join(output_dir, base_name + ".mp3")
    wav_path = os.path.join(output_dir, base_name + ".wav")
    txt_path = os.path.join(output_dir, base_name + ".txt")

    # Step 1: Generate Tamil speech as MP3
    tts = gTTS(text=sentence, lang="ta")
    tts.save(mp3_path)
    print(f"Saved: {mp3_path}")

    # Step 2: Convert MP3 to WAV (16kHz, mono)
    sound = AudioSegment.from_mp3(mp3_path)
    sound = sound.set_frame_rate(16000).set_channels(1)
    sound.export(wav_path, format="wav")
    print(f"Converted to: {wav_path}")

    # Step 3: Save transcript
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(sentence.strip())
    print(f"Transcript saved: {txt_path}")

print("\n✅ Tamil test data generation complete! Check the 'test_data_tamil/clean/' folder.")
