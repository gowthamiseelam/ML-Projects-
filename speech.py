import tkinter as tk
from tkinter import messagebox
import speech_recognition as sr
import pyttsx3

# Initialize recognizer and text-to-speech engine
recognizer = sr.Recognizer()
tts_engine = pyttsx3.init()

def speech_to_text():
    try:
        with sr.Microphone() as source:
            output_text.delete("1.0", tk.END)
            output_text.insert(tk.END, "Listening...\n")
            root.update()

            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source)

            text = recognizer.recognize_google(audio)
            output_text.delete("1.0", tk.END)
            output_text.insert(tk.END, text)

    except sr.UnknownValueError:
        messagebox.showerror("Error", "Sorry, I could not understand the speech.")
    except sr.RequestError:
        messagebox.showerror("Error", "Speech recognition service is unavailable.")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def text_to_speech():
    text = input_text.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Warning", "Please enter text to speak.")
        return
    tts_engine.say(text)
    tts_engine.runAndWait()

# GUI setup
root = tk.Tk()
root.title("Speech ↔ Text Converter")
root.geometry("500x400")
root.config(bg="#F2F4F8")

title_label = tk.Label(root, text="🎙 Speech ↔ Text Converter", font=("Arial", 16, "bold"), bg="#F2F4F8")
title_label.pack(pady=10)

frame = tk.Frame(root, bg="#F2F4F8")
frame.pack(pady=5)

# Text input area
tk.Label(frame, text="Enter text for Text-to-Speech:", bg="#F2F4F8").grid(row=0, column=0, sticky="w")
input_text = tk.Text(frame, height=5, width=50)
input_text.grid(row=1, column=0, padx=10, pady=5)

# Buttons
button_frame = tk.Frame(root, bg="#F2F4F8")
button_frame.pack(pady=10)

stt_button = tk.Button(button_frame, text="🎤 Speech to Text", command=speech_to_text, bg="#4CAF50", fg="white", width=18)
stt_button.grid(row=0, column=0, padx=10)

tts_button = tk.Button(button_frame, text="🔊 Text to Speech", command=text_to_speech, bg="#2196F3", fg="white", width=18)
tts_button.grid(row=0, column=1, padx=10)

# Output area
tk.Label(root, text="Speech to Text Output:", bg="#F2F4F8").pack()
output_text = tk.Text(root, height=5, width=60)
output_text.pack(padx=10, pady=5)

# Run app
root.mainloop()
