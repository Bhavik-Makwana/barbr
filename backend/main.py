import os
import google.generativeai as genai
from fastapi import FastAPI, File, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
import asyncio

app = FastAPI()

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure the Gemini API key
# IMPORTANT: Set the GOOGLE_API_KEY environment variable
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

# Create the model
generation_config = {
    "temperature": 1,
    "top_p": 0.95,
    "top_k": 64,
    "max_output_tokens": 8192,
}
model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    generation_config=generation_config,
)

async def generate_image(prompt):
    """Generates an image based on the prompt."""
    try:
        response = model.generate_content(prompt)
        # Assuming the response contains image data. 
        # The actual response structure might be different.
        # Please refer to the Gemini API documentation for the correct way to extract the image.
        return response.text  # Placeholder
    except Exception as e:
        print(f"Error generating image: {e}")
        return None

@app.post("/generate-hairstyles")
async def generate_hairstyles(
    client_image: UploadFile = File(...),
    hair_type: str = Form(...),
    prompt_template: str = Form(...),
):
    """
    Generates a set of hairstyles for a client based on their image, hair type, and a prompt template.
    """
    # Read the client's image
    client_image_bytes = await client_image.read()

    # Create a list of prompts for different hairstyles
    prompts = [
        f"{prompt_template} with a classic bob",
        f"{prompt_template} with long, flowing waves",
        f"{prompt_template} with a stylish pixie cut",
        f"{prompt_template} with a modern shag",
    ]

    # Generate images in parallel
    tasks = [generate_image(prompt) for prompt in prompts]
    generated_images = await asyncio.gather(*tasks)

    # Filter out any failed image generations
    generated_images = [img for img in generated_images if img]

    return {"generated_images": generated_images}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
