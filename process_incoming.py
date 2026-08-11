import pandas as pd 
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np 
import joblib 
import requests
import os
from google import genai
import warnings
from dotenv import load_dotenv

warnings.filterwarnings("ignore", category=RuntimeWarning)

# Secretly load the key from your .env file
load_dotenv()
os.environ["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY")

def create_embedding(text_list):
    # Retain bge-m3 for local vector math search
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })
    return r.json()["embeddings"]

def inference(prompt):
    # Route generation to Google's cloud API
    client = genai.Client()
    response = client.models.generate_content(
        model='gemini-3.6-flash',
        contents=prompt
    )
    return response.text

# 1. Load the freshly merged chunk dataset
df = joblib.load('embeddings_merged.joblib')

incoming_query = input("\nAsk a Question: ")
question_embedding = create_embedding([incoming_query])[0] 

similarities = cosine_similarity(np.vstack(df['embedding'].values), [question_embedding]).flatten()

top_results = 5
max_indx = similarities.argsort()[::-1][:top_results]

# 2. Extract using safe Pandas indexing (iloc)
new_df = df.iloc[max_indx] 

# 3. Inject into the customized Data Science prompt template
prompt = f'''I am a Computer Science engineering student learning Data Science and Python. Here are video subtitle chunks containing the video title, video number, start time in seconds, end time in seconds, and the text at that time:

{new_df[["title", "number", "start", "end", "text"]].to_json(orient="records")}
---------------------------------
"{incoming_query}"
The user asked this question related to the video chunks. You must answer in a human way (don't mention the JSON format, it's just for you). Explain where and how much content is taught (in which video and at what timestamp) and guide the user to go to that particular video. If the user asks an unrelated question, tell them you can only answer questions related to the Data Science and Python course.
'''

with open("prompt.txt", "w") as f:
    f.write(prompt)

print("\nContacting Gemini API for reasoning...")
response = inference(prompt)

print("\n--- AI RESPONSE ---")
print(response)

with open("response.txt", "w") as f:
    f.write(response)