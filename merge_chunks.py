import os
import json

# Create a new directory for the merged chunks
os.makedirs("new_jsons", exist_ok=True)
jsons = os.listdir("jsons")

print("Merging chunks in groups of 5...")

for json_file in jsons:
    if not json_file.endswith(".json"):
        continue
    
    with open(f"jsons/{json_file}", "r") as f:
        data = json.load(f)
    
    original_chunks = data.get("chunks", [])
    if not original_chunks:
        continue
        
    merged_chunks = []
    
    # Process chunks in exact batches of 5
    for i in range(0, len(original_chunks), 5):
        batch = original_chunks[i:i+5]
        
        # Start time is from the first chunk in the current batch
        start_time = batch[0]["start"]
        
        # End time is from the very last chunk in the current batch
        end_time = batch[-1]["end"]
        
        # Combine the text of all chunks in the batch
        merged_text = " ".join([chunk["text"].strip() for chunk in batch])
        
        # Retain metadata from the first chunk in the batch
        number = batch[0].get("number", "")
        title = batch[0].get("title", "")
        
        merged_chunks.append({
            "number": number,
            "title": title,
            "start": start_time,
            "end": end_time,
            "text": merged_text
        })
        
    # Save the new optimized JSON file
    new_data = {"chunks": merged_chunks, "text": data.get("text", "")}
    with open(f"new_jsons/{json_file}", "w") as f:
        json.dump(new_data, f)

print("Success! Optimized JSONs saved to the 'new_jsons' directory.")