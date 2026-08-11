import whisper
import json
import os

# Initialize output directory
os.makedirs("jsons", exist_ok=True)

# Utilize 'small' model
model = whisper.load_model("small") 
audios = os.listdir("audios")

for audio in audios: 
    if not audio.endswith(".mp3"):
        continue
        
    title = audio.replace(".mp3", "")
    json_path = f"jsons/{title}.json"
    
    # Skip files that have already been transcribed
    if os.path.exists(json_path):
        print(f"Skipping (already transcribed): {title}")
        continue
        
    print(f"Transcribing: {title} ...")
    
    try:
        # fp16=False cleanly suppresses the CPU warning
        result = model.transcribe(audio=f"audios/{audio}", language="en", fp16=False)
        
        chunks = []
        for segment in result["segments"]:
            chunks.append({
                "title": title, 
                "start": segment["start"], 
                "end": segment["end"], 
                "text": segment["text"]
            })
        
        chunks_with_metadata = {"chunks": chunks, "text": result["text"]}

        with open(json_path, "w") as f:
            json.dump(chunks_with_metadata, f, indent=4)
            
    except Exception as e:
        print(f"Error processing {title}: {e}")

print("Transcription pipeline run complete.")