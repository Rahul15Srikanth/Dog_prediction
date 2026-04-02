import os
import base64
import json
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = "meta-llama/llama-4-scout-17b-16e-instruct"
FALLBACK_MODEL = "llama-3.2-11b-vision-preview"

def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def extract_owner_details(image_path):
    """
    Extracts Owner Name, Address, and Gender from Aadhaar Card image using Groq Llama-4-Scout.
    """
    if not GROQ_API_KEY:
        return {
            "name": "Error",
            "gender": "Error",
            "dob": "Error",
            "address": "GROQ_API_KEY not found in environment."
        }

    client = Groq(api_key=GROQ_API_KEY)
    base64_image = encode_image(image_path)
    
    prompt = """
    Identify and extract information from this Aadhaar card image.
    If the image contains both sides or just one side, extract everything available.
    Provide the details in this exact JSON format:
    {
        "name": "Full Name",
        "gender": "Male or Female",
        "dob": "DD/MM/YYYY",
        "address": "Full Address with PIN code"
    }
    If the address is in Tamil or another language, transliterate it to English.
    If a field is missing, use "Not Found". Only return valid JSON.
    """

    def try_extract(model):
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{base64_image}",
                            },
                        },
                    ],
                }
            ],
            model=model
        )
        content = chat_completion.choices[0].message.content
        json_start = content.find('{')
        json_end = content.rfind('}') + 1
        return json.loads(content[json_start:json_end])

    try:
        return try_extract(MODEL_NAME)
    except Exception as e:
        print(f"Primary model failed, trying fallback: {str(e)}")
        try:
            return try_extract(FALLBACK_MODEL)
        except Exception as fe:
            return {
                "name": "Error",
                "gender": "Error",
                "dob": "Error",
                "address": f"All models failed: {str(fe)}"
            }
