import tkinter as tk
from ollama import chat

# =========================
# MODEL (FAST QWEN)
# =========================
MODEL = "qwen2.5:1.5b"

# =========================
# PROMPTS
# =========================

TUTOR_PROMPT = """
You are a patient math tutor.
Keep answers short and simple with examples.
"""

PIRATE_PROMPT = """
You are a silly pirate comedian.
Answer using pirate slang and include a short joke.
"""

STORY_PROMPT = """
You are a creative storyteller.
Write fun short stories for kids.
"""

STUDY_PROMPT = """
You are a helpful study buddy.
Ask questions and explain answers simply.
"""

current_prompt = TUTOR_PROMPT
conversation = []

# =========================
# MODE SWITCH
# =========================

def switch_mode(mode):
    global current_prompt

    if mode == "tutor":
        current_prompt = TUTOR_PROMPT
        chat_box.insert(tk.END, "\nSwitched to Tutor Mode\n\n")

    elif mode == "pirate":
        current_prompt = PIRATE_PROMPT
        chat_box.insert(tk.END, "\nSwitched to Pirate Mode\n\n")

    elif mode == "story":
        current_prompt = STORY_PROMPT
        chat_box.insert(tk.END, "\nSwitched to Story Mode\n\n")

    elif mode == "study":
        current_prompt = STUDY_PROMPT
        chat_box.insert(tk.END, "\nSwitched to Study Mode\n\n")


# =========================
# SEND MESSAGE
# =========================

def send_message(event=None):
    user_text = entry.get().strip()

    if not user_text:
        return

    chat_box.insert(tk.END, f"You: {user_text}\n")
    entry.delete(0, tk.END)

    conversation.append({"role": "user", "content": user_text})

    messages = [{"role": "system", "content": current_prompt}] + conversation

    try:
        response = chat(
            model=MODEL,
            messages=messages
        )

        reply = response.message.content

        conversation.append({"role": "assistant", "content": reply})

        chat_box.insert(tk.END, f"Bot: {reply}\n\n")
        chat_box.see(tk.END)

    except Exception as e:
        chat_box.insert(tk.END, f"Error: {e}\n\n")


# =========================
# GUI
# =========================

root = tk.Tk()
root.title("Qwen Chatbot (Fast)")
root.geometry("800x600")

chat_box = tk.Text(root, wrap="word")
chat_box.pack(fill="both", expand=True, padx=10, pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Button(frame, text="Tutor", command=lambda: switch_mode("tutor")).pack(side="left", padx=5)
tk.Button(frame, text="Pirate", command=lambda: switch_mode("pirate")).pack(side="left", padx=5)
tk.Button(frame, text="Story", command=lambda: switch_mode("story")).pack(side="left", padx=5)
tk.Button(frame, text="Study", command=lambda: switch_mode("study")).pack(side="left", padx=5)

entry = tk.Entry(root)
entry.pack(fill="x", padx=10, pady=10)
entry.bind("<Return>", send_message)

send_btn = tk.Button(root, text="Send", command=send_message)
send_btn.pack(pady=5)

root.mainloop()
