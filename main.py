
# COMP318 - UI for Smart Devices
# Project: AI Email Summarizer
# Original authors: EmailSummarizer project team
# UI modifications: Sheheryar Ahmed
# Last modified: December 12, 2026
# Description: Email summarization and spam detection application.
# Revision history:
# - Original email analysis functionality developed by the team.
# - Updated UI layout, colours, fonts and spacing.
# - Improved window resizing and section layout.
# UI revision assistance: ChatGPT.

import tkinter as tk
from tkinter import messagebox
from tkinter.scrolledtext import ScrolledText
import threading

from summarizer import summarize_email
from spam_detector import detect_spam


def display_summary(summary):
    """Display the generated email summary."""
    summary_output.delete("1.0", tk.END)
    summary_output.insert(tk.END, summary)


def finish_analysis():
    """Restore the buttons after email analysis."""
    analyze_button.config(state=tk.NORMAL)
    clear_button.config(state=tk.NORMAL)
    status_label.config(text="Ready")


def generate_summary(email_text):
    """Generate the email summary using the existing AI module."""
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
    """Analyze the email for spam and generate a summary."""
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
    """Clear the email input and analysis results."""
    email_input.delete("1.0", tk.END)
    summary_output.delete("1.0", tk.END)
    spam_output.delete("1.0", tk.END)
    status_label.config(text="Ready")


# UI colour settings
BG = "#F1F5F9"
WHITE = "#FFFFFF"
NAVY = "#172B46"
BLUE = "#2563EB"
TEXT = "#1E293B"
MUTED = "#64748B"
BORDER = "#CBD5E1"


# Main window
root = tk.Tk()
root.title("AI Email Summarizer")
root.geometry("850x850")
root.minsize(650, 700)
root.configure(bg=BG)


# Application header
header = tk.Frame(root, bg=NAVY)
header.pack(fill=tk.X)

tk.Label(
    header,
    text="AI Email Summarizer",
    font=("Segoe UI", 24, "bold"),
    bg=NAVY,
    fg=WHITE
).pack(anchor="w", padx=25, pady=(15, 3))

tk.Label(
    header,
    text="Email summarization and spam detection",
    font=("Segoe UI", 11),
    bg=NAVY,
    fg="#CBD5E1"
).pack(anchor="w", padx=25, pady=(0, 15))


# Application status bar
footer = tk.Frame(root, bg=NAVY)
footer.pack(side=tk.BOTTOM, fill=tk.X)

status_label = tk.Label(
    footer,
    text="Ready",
    font=("Segoe UI", 10),
    bg=NAVY,
    fg=WHITE
)
status_label.pack(side=tk.LEFT, padx=20, pady=8)

tk.Label(
    footer,
    text="Powered by Google Gemini AI",
    font=("Segoe UI", 9),
    bg=NAVY,
    fg="#CBD5E1"
).pack(side=tk.RIGHT, padx=20, pady=8)


# Main content area
content = tk.Frame(root, bg=BG)
content.pack(fill=tk.BOTH, expand=True, padx=20, pady=12)

# Distribute available space between the sections
content.columnconfigure(0, weight=1)
content.rowconfigure(0, weight=1)
content.rowconfigure(1, weight=0)
content.rowconfigure(2, weight=1)
content.rowconfigure(3, weight=1)


def create_section(title, description, row):
    """Create a labelled section for the application interface."""
    section = tk.Frame(
        content,
        bg=WHITE,
        highlightbackground=BORDER,
        highlightthickness=1
    )

    section.grid(
        row=row,
        column=0,
        sticky="nsew",
        pady=(0, 8)
    )

    tk.Label(
        section,
        text=title,
        font=("Segoe UI", 13, "bold"),
        bg=WHITE,
        fg=TEXT
    ).pack(anchor="w", padx=15, pady=(8, 2))

    tk.Label(
        section,
        text=description,
        font=("Segoe UI", 10),
        bg=WHITE,
        fg=MUTED
    ).pack(anchor="w", padx=15, pady=(0, 5))

    return section


def create_text_area(parent, height):
    """Create a styled text area with a scrollbar."""
    text_area = ScrolledText(
        parent,
        height=height,
        wrap=tk.WORD,
        font=("Segoe UI", 11),
        bg="#F8FAFC",
        fg=TEXT,
        insertbackground=TEXT,
        relief=tk.FLAT,
        highlightbackground=BORDER,
        highlightcolor=BLUE,
        highlightthickness=1,
        padx=10,
        pady=6
    )

    text_area.pack(
        fill=tk.BOTH,
        expand=True,
        padx=15,
        pady=(0, 10)
    )

    return text_area


# Email input
input_section = create_section(
    "Email Input",
    "Paste the email you would like to analyze.",
    0
)

email_input = create_text_area(input_section, 4)


# Action buttons
button_frame = tk.Frame(content, bg=BG)
button_frame.grid(
    row=1,
    column=0,
    sticky="ew",
    pady=(0, 10)
)

analyze_button = tk.Button(
    button_frame,
    text="Analyze Email",
    command=analyze_email,
    font=("Segoe UI", 11, "bold"),
    bg=BLUE,
    fg=WHITE,
    activebackground="#1D4ED8",
    activeforeground=WHITE,
    disabledforeground="#CBD5E1",
    relief=tk.FLAT,
    cursor="hand2",
    padx=25,
    pady=8
)
analyze_button.pack(side=tk.LEFT, padx=(0, 10))

clear_button = tk.Button(
    button_frame,
    text="Clear",
    command=clear_fields,
    font=("Segoe UI", 11),
    bg="#E2E8F0",
    fg=TEXT,
    activebackground="#CBD5E1",
    relief=tk.FLAT,
    cursor="hand2",
    padx=25,
    pady=8
)
clear_button.pack(side=tk.LEFT)


# Summary output
summary_section = create_section(
    "Email Summary",
    "View the AI-generated summary of your email.",
    2
)

summary_output = create_text_area(summary_section, 4)


# Spam detection output
spam_section = create_section(
    "Spam Detection",
    "Review the classification, risk level and spam score.",
    3
)

spam_output = create_text_area(spam_section, 4)


# Set the initial focus to the email input
email_input.focus_set()

root.mainloop()
