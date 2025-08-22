from tkinter import *
from tkinter import ttk
from deep_translator import GoogleTranslator
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate

def smart_translate(msg, src, dest):
    try:
        if src == "hindi":
            # Check karte hain: agar input already Devanagari me nahi hai
            if not any('\u0900' <= ch <= '\u097F' for ch in msg):  
                msg = transliterate(msg, sanscript.ITRANS, sanscript.DEVANAGARI)
        return GoogleTranslator(source=src, target=dest).translate(msg)
    except Exception as e:
        return f"Error: {str(e)}"

def data():
    s = comb_sor.get().lower()
    d = comb_dest.get().lower()
    msg = Sor_txt.get(1.0, END).strip()
    textget = smart_translate(msg, s, d)
    dest_txt.delete(1.0, END)
    dest_txt.insert(END, textget)

root = Tk()
root.title("Translator")
root.geometry("500x700")
root.config(bg='gray')

Label(root, text="Translator", font=("Time New Roman", 40, "bold")).place(x=100, y=40, height=50, width=300)

frame = Frame(root).pack(side=BOTTOM)

Label(root, text="Source Text", font=("Time New Roman", 20, "bold"), fg="Black", bg="gray").place(x=100, y=100, height=20, width=300)

Sor_txt = Text(frame, font=("Time New Roman", 20), wrap=WORD)
Sor_txt.place(x=10, y=130, height=150, width=480)

languages = ["english", "hindi", "french", "german", "spanish"]

comb_sor = ttk.Combobox(frame, value=languages)
comb_sor.place(x=10, y=300, height=40, width=150)
comb_sor.set("english")

Button(frame, text="Translate", relief=RAISED, command=data).place(x=170, y=300, height=40, width=150)

comb_dest = ttk.Combobox(frame, value=languages)
comb_dest.place(x=330, y=300, height=40, width=150)
comb_dest.set("hindi") 

Label(root, text="Dest Text", font=("Time New Roman", 20, "bold"), fg="Black", bg="gray").place(x=100, y=360, height=20, width=300)

dest_txt = Text(frame, font=("Time New Roman", 20), wrap=WORD)
dest_txt.place(x=10, y=400, height=150, width=480)

root.mainloop()
