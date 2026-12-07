
import whisper
import os

# Load Whisper Large-v2 model
model = whisper.load_model("large-v2")

# Input and output folders
input_folder = "datasets_audios"
output_folder = "transcripts"

os.makedirs(output_folder, exist_ok=True)

# Get all audio files
files = os.listdir(input_folder)

for file in files:

    if file.endswith(".mp3"):

        audio_path = os.path.join(input_folder, file)

        # Transcribe audio
        result = model.transcribe(audio_path)

        # Extract transcribed text
        text = result["text"]

        # Save transcript using the same filename
        output_file = os.path.join(
            output_folder,
            os.path.splitext(file)[0] + ".txt"
        )

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(text)

        print(f"Transcribed: {file}")

print("All audio files transcribed successfully!")