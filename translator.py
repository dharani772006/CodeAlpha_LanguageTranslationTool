from tkinter import *
from deep_translator import GoogleTranslator


# Translate Function
def translate_text():

    text = entry.get()

    lang_choice = language.get()

    if lang_choice == "Tamil":
        lang = "ta"

    elif lang_choice == "Hindi":
        lang = "hi"

    elif lang_choice == "French":
        lang = "fr"

    elif lang_choice == "Japanese":
        lang = "ja"
    elif lang_choice == "German":
        lang = "de"
    elif lang_choice == "Malayalam":
        lang = "ml"
        
    translated = GoogleTranslator(
        source='en',
        target=lang
        ).translate(text)

    result.config(text=translated)


# Clear Function
def clear_text():

    entry.delete(0, END)

    result.config(text="")


# Main Window
root = Tk()

root.title("Language Translator")

root.geometry("600x500")

root.config(bg="#B8E7FA")


# Card Frame
card = Frame(root, bg="white", padx=20, pady=20)

card.place(relx=0.5, rely=0.5, anchor=CENTER)


# Heading
heading = Label(
    card,
    text="🌍 Language Translator",
    font=("Arial", 18, "bold"),
    bg="white",
    fg="#22B9F5"
)

heading.pack(pady=10)


# Input Box
entry = Entry(
    card,
    width=35,
    font=("Arial", 14),
    bd=2,
    justify="center"
)

entry.pack(pady=10)


# Dropdown
language = StringVar()

language.set("Tamil")

menu = OptionMenu(
    card,
    language,
    "Tamil",
    "Hindi",
    "French",
    "Japanese",
    "German",
    "Malayalam"
)

menu.config(font=("Arial", 12), bg="#E8E8E8")

menu.pack(pady=10)


# Translate Button
btn = Button(
    card,
    text="Translate",
    command=translate_text,
    bg="#6CF0A3",
    fg="white",
    font=("Arial", 12, "bold"),
    width=15
)

btn.pack(pady=10)


# Clear Button
clear_btn = Button(
    card,
    text="Clear",
    command=clear_text,
    bg="#FF6B6B",
    fg="white",
    font=("Arial", 12, "bold"),
    width=15
)

clear_btn.pack(pady=5)


# Result Label
result = Label(
    card,
    text="",
    font=("Arial", 14),
    bg="#D6F0FF",
    fg="black",
    wraplength=300,
    height=2,
)

result.pack(pady=10)


root.mainloop()