
import tkinter as tk
from tkinter import messagebox
from tkinter.scrolledtext import ScrolledText
import threading

from summarizer import summarize_email
from spam_detector import detect_spam


def display_summary(summary):
    summary_output.delete("1.0", tk.END)
    summary_output.insert(tk.END, summary)


def finish_analysis():
    analyze_button.config(state=tk.NORMAL)
    clear_button.config(state=tk.NORMAL)
    status_label.config(text="Ready")


def generate_summary(email_text):
    try:
        summary = summarize_email(email_text)
        root.after(0, display_summary, summary)

    except Exception as error:
        root.after(
            0,
            display_summary,
            f"Could not generate summary:\n{error}"
        )

    finally:
        root.after(0, finish_analysis)


def analyze_email():
    email_text = email_input.get("1.0", tk.END).strip()

    if not email_text:
        messagebox.showwarning(
            "Empty Email",
            "Please enter an email."
        )
        return

    # Check for spam keywords
    spam_result = detect_spam(email_text)

    keywords = ", ".join(spam_result["keywords"])

    if not keywords:
        keywords = "None"

    spam_output.delete("1.0", tk.END)

    spam_output.insert(
        tk.END,
        f"Classification: {spam_result['classification']}\n"
        f"Risk Level: {spam_result['risk_level']}\n"
        f"Spam Score: {spam_result['score']}\n"
        f"Detected Keywords: {keywords}"
    )

    # Generate the email summary
    display_summary("Generating summary...")

    analyze_button.config(state=tk.DISABLED)
    clear_button.config(state=tk.DISABLED)
    status_label.config(text="Analyzing email...")

    # Keep the UI responsive during the API request
    threading.Thread(
        target=generate_summary,
        args=(email_text,),
        daemon=True
    ).start()


def clear_fields():
    email_input.delete("1.0", tk.END)
    summary_output.delete("1.0", tk.END)
    spam_output.delete("1.0", tk.END)
    status_label.config(text="Ready")


# Main window
root = tk.Tk()
root.title("Email Summarizer")
root.geometry("750x750")
root.minsize(500, 500)

tk.Label(
    root,
    text="Email Summarizer",
    font=("Arial", 18)
).pack(pady=10)

# Email input
tk.Label(root, text="Enter Email:").pack()

email_input = ScrolledText(
    root,
    height=10,
    wrap=tk.WORD
)
email_input.pack(
    padx=15,
    pady=5,
    fill=tk.BOTH,
    expand=True
)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

analyze_button = tk.Button(
    button_frame,
    text="Analyze Email",
    command=analyze_email
)
analyze_button.pack(side=tk.LEFT, padx=5)

clear_button = tk.Button(
    button_frame,
    text="Clear",
    command=clear_fields
)
clear_button.pack(side=tk.LEFT, padx=5)

# Summary output
tk.Label(root, text="Email Summary:").pack()

summary_output = ScrolledText(
    root,
    height=10,
    wrap=tk.WORD
)
summary_output.pack(
    padx=15,
    pady=5,
    fill=tk.BOTH,
    expand=True
)

# Spam detection output
tk.Label(root, text="Spam Detection:").pack()

spam_output = ScrolledText(
    root,
    height=5,
    wrap=tk.WORD
)
spam_output.pack(
    padx=15,
    pady=5,
    fill=tk.BOTH,
    expand=True
)

# Status label
status_label = tk.Label(root, text="Ready")
status_label.pack(pady=10)

root.mainloop()
