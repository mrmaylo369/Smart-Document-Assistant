import streamlit as st
from PIL import Image
import easyocr
import numpy as np
import pypdf

st.set_page_config(page_title="Smart Document Assistant", page_icon="📄")
st.title("📄 Smart Document Assistant")
st.write("ફોટો અથવા PDF અપલોડ કરો અને તેમાંથી લખાણ (Text) મેળવો!")

option = st.radio("તમે શું કરવા માંગો છો?", ("🖼️ ફોટોમાંથી લખાણ કાઢો (Image to Text)", "📑 PDF માંથી લખાણ કાઢો (PDF Reader)"))

if option == "🖼️ ફોટોમાંથી લખાણ કાઢો (Image to Text)":
    uploaded_img = st.file_uploader("ફોટો પસંદ કરો...", type=["jpg", "jpeg", "png"])
    if uploaded_img is not None:
        image = Image.open(uploaded_img)
        st.image(image, caption="તમારો ફોટો", use_container_width=True)
        if st.button("લખાણ કાઢો"):
            with st.spinner("લખાણ વંચાઈ રહ્યું છે..."):
                reader = easyocr.Reader(['en'])
                result = reader.readtext(np.array(image), detail=0)
                extracted_text = "\n".join(result)
                st.success("લખાણ મળી ગયું છે:")
                st.text_area("પરિણામ:", extracted_text, height=200)
                st.download_button("Text ફાઈલ ડાઉનલોડ કરો", extracted_text, file_name="output.txt")

elif option == "📑 PDF માંથી લખાણ કાઢો (PDF Reader)":
    uploaded_pdf = st.file_uploader("PDF ફાઈલ પસંદ કરો...", type=["pdf"])
    if uploaded_pdf is not None:
        pdf_reader = pypdf.PdfReader(uploaded_pdf)
        st.info(f"આ PDF માં કુલ {len(pdf_reader.pages)} પેજ છે.")
        full_text = ""
        for i, page in enumerate(pdf_reader.pages):
            full_text += f"--- પેજ {i+1} ---\n" + page.extract_text() + "\n\n"
        st.text_area("PDF નું લખાણ:", full_text, height=250)
        st.download_button("PDF ટેક્સ્ટ ડાઉનલોડ કરો", full_text, file_name="pdf_text.txt")
