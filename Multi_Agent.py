import tkinter as tk
import requests, os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
model = "gemini-3-flash-preview"

def ask_gemini(prompt):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={API_KEY}"
    data = {"contents": [{"parts": [{"text": prompt}]}]}
    try:
        r = requests.post(url, json=data, timeout=120)
        print("STATUS:", r.status_code)
        if r.status_code == 200:
            return r.json()["candidates"][0]["content"]["parts"][0]["text"]
        else:
            return f"Google ne mana kiya: {r.status_code}"
    except Exception as e:
        return f"Error: {e}"
def bhejo(event=None):
    task = entry.get()
    if not task:
        return
    chat_box.config(state="normal")
    chat_box.insert(tk.END, f"\n💖 Tum: {task}\n")
    chat_box.config(state="disabled")
    entry.delete(0, tk.END)

    # Mausam ke saare spellings pakro
    t = task.lower()
    if "mausam" in t or "mausom" in t or "mosam" in t or "weather" in t:
        try:
            w = requests.get("https://wttr.in/Peshawar?format=3", timeout=10).text
            jawab = f"🌦️ {w}"
        except:
            jawab = "Internet ka issue hai"
    else:
      jawab = ask_gemini(task)
    chat_box.config(state="normal")
    chat_box.insert(tk.END, f"🤖 Assistant: {jawab}\n")
    chat_box.see(tk.END)
    chat_box.config(state="disabled")

app = tk.Tk()
app.title("Shanza ka Cute Assistant ♡")
app.geometry("500x600")
app.configure(bg="#FFD6E8")

tk.Label(app, text="✨ Shanza ka Multi-Agent ✨", font=("Arial", 18, "bold"), bg="#FFD6E8", fg="#D63384").pack(pady=10)
tk.Label(app, text="Jawab yahan aayega 👇", bg="#FFD6E8", fg="#6c757d").pack()

# Upar wala box - AB LOCK HAI
chat_box = tk.Text(app, height=20, width=55, bg="white", fg="#333", font=("Arial", 11), wrap="word", state="disabled")
chat_box.pack(pady=10, padx=15)

tk.Label(app, text="Yahan likho 👇", bg="#FFD6E8", fg="#D63384", font=("Arial", 11, "bold")).pack()

# Neeche wala box - YAHAN LIKHNA HAI
entry = tk.Entry(app, width=45, font=("Arial", 13))
entry.pack(pady=5, ipady=8)
entry.bind("<Return>", bhejo)  # Enter dabane se bhi chalega

tk.Button(app, text="Bhejo 💌", command=bhejo, bg="#FF69B4", fg="white", font=("Arial", 12, "bold"), width=20).pack(pady=10)

app.mainloop()