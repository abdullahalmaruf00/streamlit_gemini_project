from google import genai
from dotenv import load_dotenv
import os, io
from gtts import gTTS





# Load environment variables from .env file
load_dotenv()

my_api_key = os.getenv("GEMINI_API_KEY")

# Initialize the Gemini API client
client = genai.Client(api_key=my_api_key)



# Note summary generation
def note_generator(images):

    prompt = f"Summarize the picture in note format at max 100 words, make sure to add necessary markdown to differentiate different sections"


    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [images, prompt]
    )

    return response.text



def audio_transcription(text):
    speech = gTTS(text, lang='en', slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer


def quiz_generator(images, difficulty):

    prompt = f"Generate 3 quizes based on the {difficulty} difficulty. Make sure to markdown to differentiate the options. Add correct answers at the end. "


    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [images, prompt]
    )

    return response.text