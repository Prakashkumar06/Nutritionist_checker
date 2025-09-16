from dotenv import load_dotenv

load_dotenv() 

import streamlit as st
import os
import google.generativeai as genai
from PIL import Image

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

## Function to load Google Gemini Pro Vision API And get response

def get_gemini_repsonse(input,image,prompt):
    model=genai.GenerativeModel('gemini-2.5-flash')
    response=model.generate_content([input,image[0],prompt])
    return response.text

def input_image_setup(uploaded_file):
    # Check if a file has been uploaded
    if uploaded_file is not None:
        # Read the file into bytes
        bytes_data = uploaded_file.getvalue()

        image_parts = [
            {
                "mime_type": uploaded_file.type, 
                "data": bytes_data
            }
        ]
        return image_parts
    else:
        raise FileNotFoundError("No file uploaded")
    
##initialize our streamlit app

st.set_page_config(page_title="Gemini Health App")

st.header("Gemini Health App")

uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
image=""   
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image.", use_container_width=True)


submit=st.button("Tell me the total calories")


input_prompt = """
You are an expert nutritionist. Analyze the food items from the given image and calculate:
- The total calories.
- A detailed breakdown (in grams) for each item: protein, carbohydrates, fat, and fiber.
- Present your answer in this format:

1. Item Name - Calories: __, Protein: __g, Carbs: __g, Fat: __g, Fiber: __g
2. Item 2 - Calories: __, Protein: __g, Carbs: __g, Fat: __g, Fiber: __g
...
Total for meal: Calories: __, Protein: __g, Carbs: __g, Fat: __g, Fiber: __g

If you are unsure about a value, make your best estimate and mention your assumptions.
"""


## If submit button is clicked

if submit:
    image_data=input_image_setup(uploaded_file)
    response=get_gemini_repsonse(input_prompt, image_data, "")

    st.subheader("The Response is")
    st.write(response)

