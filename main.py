
import tkinter as tk
from tkinter import messagebox

# -------------------- QUIZ QUESTIONS --------------------

questions = [
    {
        "question": "What is Python?",
        "options": [
            "Programming Language",
            "Operating System",
            "Web Browser",
            "Database"
        ],
        "answer": 0
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "/*", "--"],
        "answer": 1
    },
    {
        "question": "Which function displays output?",
        "options": ["input()", "print()", "show()", "display()"],
        "answer": 1
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["int", "str", "bool", "float"],
        "answer": 2
    },
    {
        "question": "Which keyword defines a function?",
        "options": ["function", "define", "def", "fun"],
        "answer": 2
    },
    {
    "question": "What will be the output of print(len([10, 20, 30, 40]))?",
    "options": [
        "3",
        "4",
        "5",
        "10"
    ],
    "answer": 1
    },
    {
        "question": "Which collection uses key-value pairs?",
        "options": ["List", "Tuple", "Set", "Dictionary"],
        "answer": 3
    },
    {
        "question": "Which loop repeats while a condition is true?",
        "options": ["for", "while", "if", "def"],
        "answer": 1
    },
    {
        "question": "Which method adds an item to a list?",
        "options": ["add()", "insert()", "append()", "push()"],
        "answer": 2
    },
    {
        "question": "Which keyword is used to handle exceptions?",
        "options": ["catch", "error", "try", "check"],
        "answer": 2
    }
]

# -------------------- APPLICATION WINDOW --------------------

root = tk.Tk()
root.title("Python Quiz Application")
root.geometry("700x550")
root.resizable(False, False)
root.configure(bg="#F4F5FF")

# -------------------- QUIZ VARIABLES --------------------

current_question = 0
score = 0
answered = False

# -------------------- COMMON FUNCTIONS --------------------

def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()


def show_welcome_screen():
    global current_question, score, answered

    current_question = 0
    score = 0
    answered = False

    clear_screen()

    heading = tk.Label(
        root,
        text="PYTHON QUIZ",
        font=("Arial", 30, "bold"),
        bg="#F4F5FF",
        fg="#25234A"
    )
    heading.pack(pady=65)

    subtitle = tk.Label(
        root,
        text="Test your Python knowledge and challenge yourself!",
        font=("Arial", 12),
        bg="#F4F5FF",
        fg="#666666"
    )
    subtitle.pack(pady=10)

    info = tk.Label(
        root,
        text="10 Questions  |  Multiple Choice  |  Instant Results",
        font=("Arial", 11),
        bg="#F4F5FF",
        fg="#FF6B35"
    )
    info.pack(pady=20)

    start_button = tk.Button(
        root,
        text="START QUIZ",
        font=("Arial", 16, "bold"),
        bg="#6C63FF",
        fg="white",
        activebackground="#483DCC",
        activeforeground="white",
        width=18,
        height=2,
        relief="flat",
        cursor="hand2",
        command=show_question
    )
    start_button.pack(pady=35)


# -------------------- DISPLAY QUESTION --------------------

def show_question():
    global answered

    answered = False
    clear_screen()

    question_data = questions[current_question]

    heading = tk.Label(
        root,
        text="PYTHON QUIZ",
        font=("Arial", 22, "bold"),
        bg="#F4F5FF",
        fg="#25234A"
    )
    heading.pack(pady=20)

    progress = tk.Label(
        root,
        text=f"Question {current_question + 1} of {len(questions)}",
        font=("Arial", 12, "bold"),
        bg="#F4F5FF",
        fg="#6C63FF"
    )
    progress.pack(pady=10)

    question_label = tk.Label(
        root,
        text=question_data["question"],
        font=("Arial", 17, "bold"),
        bg="#F4F5FF",
        fg="#25234A",
        wraplength=600
    )
    question_label.pack(pady=30)

    global feedback_label
    feedback_label = tk.Label(
        root,
        text="Select your answer",
        font=("Arial", 12),
        bg="#F4F5FF",
        fg="#666666"
    )
    feedback_label.pack(pady=10)

    for index, option in enumerate(question_data["options"]):
        option_button = tk.Button(
            root,
            text=f"{chr(65 + index)}. {option}",
            font=("Arial", 12),
            bg="white",
            fg="#25234A",
            width=38,
            height=1,
            relief="solid",
            cursor="hand2",
            command=lambda i=index: check_answer(i)
        )
        option_button.pack(pady=6)

    global next_button
    next_button = tk.Button(
        root,
        text="NEXT QUESTION",
        font=("Arial", 12, "bold"),
        bg="#6C63FF",
        fg="white",
        width=18,
        relief="flat",
        cursor="hand2",
        command=next_question,
        state="disabled"
    )
    next_button.pack(pady=20)


# -------------------- CHECK ANSWER --------------------

def check_answer(selected_answer):
    global score, answered

    if answered:
        return

    answered = True

    correct_answer = questions[current_question]["answer"]

    if selected_answer == correct_answer:
        score += 1
        feedback_label.config(
            text="Correct Answer!",
            fg="green"
        )
    else:
        correct_option = questions[current_question]["options"][correct_answer]

        feedback_label.config(
            text=f"Incorrect! Correct answer: {correct_option}",
            fg="red"
        )

    next_button.config(state="normal")


# -------------------- NEXT QUESTION --------------------

def next_question():
    global current_question

    current_question += 1

    if current_question < len(questions):
        show_question()
    else:
        show_result()


# -------------------- FINAL RESULT --------------------

def show_result():
    clear_screen()

    percentage = (score / len(questions)) * 100

    heading = tk.Label(
        root,
        text="QUIZ COMPLETED!",
        font=("Arial", 27, "bold"),
        bg="#F4F5FF",
        fg="#25234A"
    )
    heading.pack(pady=55)

    score_label = tk.Label(
        root,
        text=f"Your Score: {score} / {len(questions)}",
        font=("Arial", 23, "bold"),
        bg="#F4F5FF",
        fg="#6C63FF"
    )
    score_label.pack(pady=15)

    percentage_label = tk.Label(
        root,
        text=f"Percentage: {percentage:.0f}%",
        font=("Arial", 17),
        bg="#F4F5FF",
        fg="#25234A"
    )
    percentage_label.pack(pady=10)

    if percentage >= 80:
        message = "Excellent work! Keep it up!"
    elif percentage >= 50:
        message = "Good effort! Keep practicing!"
    else:
        message = "Keep learning. You can improve!"

    message_label = tk.Label(
        root,
        text=message,
        font=("Arial", 14),
        bg="#F4F5FF",
        fg="#666666"
    )
    message_label.pack(pady=20)

    restart_button = tk.Button(
        root,
        text="RESTART QUIZ",
        font=("Arial", 14, "bold"),
        bg="#6C63FF",
        fg="white",
        width=18,
        height=2,
        relief="flat",
        cursor="hand2",
        command=show_welcome_screen
    )
    restart_button.pack(pady=25)


# -------------------- RUN APPLICATION --------------------

show_welcome_screen()

root.mainloop()

