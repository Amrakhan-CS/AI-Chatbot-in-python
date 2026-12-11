import tkinter as tk

window = tk.Tk()
window.title("CodeAlpha Chatbot")
window.geometry("500x500")
window.config(bg="lightblue")

title = tk.Label(window, text="CodeAlpha Chatbot", font=("Arial", 16, "bold"), bg="lightblue")
title.pack(pady=10)

chat_box = tk.Text(window, height=18, width=55, font=("Arial", 11))
chat_box.pack(pady=5)
chat_box.insert(tk.END, "Bot : Hello! Ask me anything about CodeAlpha internship.\n")

entry = tk.Entry(window, width=50, font=("Arial", 12))
entry.pack(pady=5)

def answer_it():
    user_question = entry.get().lower()
    chat_box.insert(tk.END, "You : " + user_question + "\n")
    entry.delete(0, tk.END)

    if "hello" in user_question or "hi" in user_question:
        answer = "Hello! Welcome to CodeAlpha chatbot. Ask me everything."

    elif "fee" in user_question or "fees" in user_question or "free" in user_question:
        answer = "This internship is completely free."

    elif "duration" in user_question or "month" in user_question or "long" in user_question:
        answer = "This internship is for 1 month."

    elif "certificate" in user_question:
        answer = "Yes, you will get a certificate after completing 2 tasks."

    elif "submit" in user_question or "task" in user_question:
        answer = "Submit your task on Github and post it on Linkedin."

    elif "online" in user_question or "remote" in user_question:
        answer = "This internship is 100% online and remote."

    elif "apply" in user_question or "form" in user_question:
        answer = "Fill the form on CodeAlpha website."

    elif "thank" in user_question:
        answer = "You are welcome!"

    elif "bye" in user_question:
        answer = "Bye! Best of luck for your internship."

    else:
        answer = "Sorry, I did not understand your question, please ask another question."

    chat_box.insert(tk.END, "Bot : " + answer + "\n")

tk.Button(window, text="Send", command=answer_it, font=("Arial", 12), bg="green", fg="white").pack(pady=5)

window.mainloop()