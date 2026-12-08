import pypdf
import pyttsx3
from tkinter import Tk, filedialog

# ફાઈલ સિલેક્ટ કરવાની વિન્ડો ખોલવા માટે
root = Tk()
root.withdraw()

print("કૃપા કરીને ખુલેલી વિન્ડોમાંથી PDF ફાઈલ પસંદ કરો...")
pdf_path = filedialog.askopenfilename(
    title="વાંચવા માટે PDF ફાઈલ પસંદ કરો",
    filetypes=[("PDF Files", "*.pdf")]
)

if pdf_path:
    speaker = pyttsx3.init()
    speaker.setProperty('rate', 150)

    with open(pdf_path, 'rb') as pdf_file:
        pdf_reader = pypdf.PdfReader(pdf_file)
        total_pages = len(pdf_reader.pages)
        print(f"આ PDF માં કુલ {total_pages} પેજ છે.")

        for page_num in range(total_pages):
            page = pdf_reader.pages[page_num]
            text = page.extract_text()
            
            print(f"\n--- પેજ નંબર {page_num + 1} વંચાઈ રહ્યું છે ---")
            print(text)
            
            speaker.say(text)
            speaker.runAndWait()
else:
    print("તમે કોઈ PDF ફાઈલ પસંદ કરી નથી.")
