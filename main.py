import tkinter as tk
from tkinter import ttk
from deep_translator import GoogleTranslator

# Function to translate text
def translate_text():
    text = input_text.get("1.0", tk.END).strip()

    if text == "":
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, "Please enter some text.")
        return

    source = source_lang.get()
    target = target_lang.get()

    try:
        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)

    except Exception as e:
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, "Error: " + str(e))


# Create window
root = tk.Tk()
root.title("Language Translator")
root.geometry("600x500")

# Input Label
tk.Label(root, text="Enter Text").pack(pady=5)

# Input Text Box
input_text = tk.Text(root, height=6, width=60)
input_text.pack()

# Languages
languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Kannada": "kn",
    "Tamil": "ta",
    "Malayalam": "ml",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja"
}

# Source Language
tk.Label(root, text="Source Language").pack()

source_lang = ttk.Combobox(root, values=list(languages.keys()))
source_lang.pack()
source_lang.set("English")

# Target Language
tk.Label(root, text="Target Language").pack()

target_lang = ttk.Combobox(root, values=list(languages.keys()))
target_lang.pack()
target_lang.set("Telugu")

# Translate Button
def translate():
    source = languages[source_lang.get()]
    target = languages[target_lang.get()]

    text = input_text.get("1.0", tk.END).strip()

    if text == "":
        return

    translated = GoogleTranslator(
        source=source,
        target=target
    ).translate(text)

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, translated)

button = tk.Button(
    root,
    text="Translate",
    command=translate,
    bg="green",
    fg="white"
)

button.pack(pady=10)

# Output Label
tk.Label(root, text="Translated Text").pack()

# Output Text Box
output_text = tk.Text(root, height=6, width=60)
output_text.pack()

# Run the application
root.mainloop()