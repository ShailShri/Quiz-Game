import tkinter as tk
from tkinter import messagebox

# Questions & Answers
quiz = [
    {"question": "What is the capital of India?", "options": ["Delhi", "Mumbai", "Kolkata", "Chennai"], "answer": "Delhi"},
    {"question": "2 + 2 * 2 = ?", "options": ["6", "8", "4", "2"], "answer": "6"},
    {"question": "Python is a?", "options": ["Snake", "Programming Language", "Car", "Planet"], "answer": "Programming Language"}
]

score = 0
q_index = 0

def next_question(ans=None):
    global score, q_index
    if ans:
        if ans == quiz[q_index]["answer"]:
            score += 1

    q_index += 1
    if q_index >= len(quiz):
        messagebox.showinfo("Quiz Over", f"Your Score: {score}/{len(quiz)}")
        root.destroy()
        return

    lbl_question.config(text=quiz[q_index]["question"])
    for i, opt in enumerate(quiz[q_index]["options"]):
        btn_options[i].config(text=opt)

# GUI
root = tk.Tk()
root.title("Quiz Game")
root.geometry("400x300")

lbl_question = tk.Label(root, text=quiz[0]["question"], wraplength=350, font=("Arial", 12, "bold"))
lbl_question.pack(pady=20)

btn_options = []
for i in range(4):
    btn = tk.Button(root, text=quiz[0]["options"][i], width=25, command=lambda opt=quiz[0]["options"][i]: next_question(opt))
    btn.pack(pady=5)
    btn_options.append(btn)

root.mainloop()
