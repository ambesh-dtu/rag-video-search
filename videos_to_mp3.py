import os 
import subprocess

# Create 'audios' directory automatically if it doesn't exist
os.makedirs("audios", exist_ok=True)

# List all files in the videos folder
files = os.listdir("videos") 

for file in files: 
    # Only process .mp4 files
    if file.endswith(".mp4"):
        # Remove the file extension (.mp4)
        base_name = os.path.splitext(file)[0]
        
        # Clean up filename by stripping the YouTube ID in brackets e.g., " [7S865QCGL74]"
        clean_name = base_name.split(" [")[0]
        
        input_path = os.path.join("videos", file)
        output_path = os.path.join("audios", f"{clean_name}.mp3")
        
        print(f"Converting: {file} -> {clean_name}.mp3")
        
        # Run ffmpeg command to convert video to mp3
        subprocess.run(["ffmpeg", "-i", input_path, output_path])