from google import genai
from google.genai import types
from dotenv import load_dotenv
import os , io 
from gtts import gTTS 

#loading  the variable 
load_dotenv()
my_api_key = os.getenv("GEMINI_API_KEY")

#initializing a client 
client = genai.Client(api_key= my_api_key)


#note generator 

def note_genarator(images):
    image_parts = []
    for image in images:
        image_parts.append(
            types.Part.from_bytes(
                data=image.getvalue(),
                mime_type=image.type
            )
        )

    response = client.models.generate_content(
        model ="gemini-3-flash-preview",
        contents= image_parts + ["Summarize the picture in note format in maximum 100 words. Detect the language used in the picture text first. If the picture is in Bangla, write the summary in Bangla. If the picture is in English, write the summary in English. Keep the summary clear and short, and use necessary markdown headings and bullet points to differentiate sections."
],

    )

    return response.text



def audio_transcription(text):
    speech = gTTS(text,lang='en',slow = False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)

    return audio_buffer



def quiz_generator(genarated_notes, dificulty):
    prompt = f"Generate 3 quizzes based on the image in {dificulty} difficulty. Give the output in plain text only, no markdown symbols like # or *. Follow this exact format for each quiz: Quiz 1, Question: ..., A) ..., B) ..., C) ..., D) ..., Correct Answer: A. If the image text is Bangla, write the quiz in Bangla. If the image text is English, write the quiz in English."
    response = client.models.generate_content(
        model ="gemini-3-flash-preview",
        contents= [genarated_notes, prompt
        ],

    )


    return response.text
