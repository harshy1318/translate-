import streamlit as st
from PIL import Image
import pytesseract
from googletrans import Translator

st.set_page_config(page_title="Image English → Hindi Translator", page_icon="📸")
st.title("📸 Image English → Hindi Translator")

st.write("Upload an image containing **English text**. The app will extract and translate it into **Hindi**.")

uploaded_image = st.file_uploader("Upload Image", type=["png", "jpg", "jpeg"])

translator = Translator()

if uploaded_image:
    image = Image.open(uploaded_image)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    # OCR
    extracted_text = pytesseract.image_to_string(image, lang="eng")

    st.subheader("📝 Extracted English Text")
    st.text(extracted_text)

    if extracted_text.strip():
        hindi_text = translator.translate(extracted_text, src="en", dest="hi").text

        st.subheader("🇮🇳 Hindi Translation")
        st.text(hindi_text)
    else:
        st.warning("No readable English text found in the image.")
