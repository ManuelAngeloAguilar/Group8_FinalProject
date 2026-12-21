
import tkinter as tk
from tkinter import ttk, messagebox
import random

def create_mathbox(parent):

    frame = ttk.Frame(parent, padding=15)
    frame.pack(fill="both", expand=True)

    ttk.Label(
        frame,
        text="MATHBOX: COIN & DICE CHALLENGE",
        font=("Arial", 18, "bold")
    ).pack(pady=10)

    ttk.Label(
        frame,
        text="Answer the questions and earn points!"
    ).pack(pady=5)

    # Game information
    game = {
        "round": 0,
        "score": 0,
        "answer": None,
        "finished": False
    }

    round_label = tk.StringVar()
    score_label = tk.StringVar()

    question = tk.StringVar()
    feedback = tk.StringVar(
        value="Press Start Game to begin."
    )

    answer = tk.StringVar()

    info_frame = ttk.Frame(frame)
    info_frame.pack(fill="x", pady=10)

    ttk.Label(
        info_frame,
        textvariable=round_label,
        font=("Arial", 11, "bold")
    ).pack(side="left")

    ttk.Label(
        info_frame,
        textvariable=score_label,
        font=("Arial", 11, "bold")
    ).pack(side="right")

    ttk.Label(
        frame,
        textvariable=question,
        font=("Arial", 14, "bold"),
        wraplength=650,
        justify="center"
    ).pack(pady=25)

    answer_entry = ttk.Entry(
        frame,
        textvariable=answer,
        font=("Arial", 14),
        justify="center"
    )

    answer_entry.pack(pady=5)

    def update_info():

        round_label.set(
            f"Round: {game['round']}/10"
        )

        score_label.set(
            f"Score: {game['score']}/10"
        )

    def next_round():

        if game["round"] >= 10:

            game["finished"] = True

            question.set("GAME COMPLETED!")

            feedback.set(
                f"Final Score: {game['score']} out of 10"
            )

            answer_entry.configure(state="disabled")
            submit_button.configure(state="disabled")
            next_button.configure(state="disabled")

            messagebox.showinfo(
                "Game Finished",
                f"You scored {game['score']} out of 10!"
            )

            return

        game["round"] += 1

        answer.set("")

        answer_entry.configure(state="normal")
        submit_button.configure(state="normal")
        next_button.configure(state="disabled")

        challenge = random.choice(["coin", "dice"])

        if challenge == "coin":

            flips = random.randint(2, 5)

            tails = random.randint(0, flips)

            heads = flips - tails

            game["answer"] = heads

            question.set(
                f"COIN CHALLENGE\n\n"
                f"A coin is flipped {flips} times.\n"
                f"If there are {tails} tails, "
                f"how many heads are there?"
            )

        else:

            dice1 = random.randint(1, 6)
            dice2 = random.randint(1, 6)

            game["answer"] = dice1 + dice2

            question.set(
                f"DICE CHALLENGE\n\n"
                f"The first die shows {dice1}.\n"
                f"The second die shows {dice2}.\n"
                f"What is their total?"
            )

        feedback.set(
            "Enter your answer and press Submit."
        )

        update_info()
        answer_entry.focus_set()

    def submit_answer():

        if game["answer"] is None:
            return

        try:
            user_answer = int(answer.get())

        except ValueError:

            messagebox.showerror(
                "Invalid Answer",
                "Please enter a whole number."
            )

            return

        if user_answer == game["answer"]:

            game["score"] += 1

            feedback.set(
                "Correct! You earned 1 point."
            )

        else:

            feedback.set(
                f"Incorrect! The correct answer is "
                f"{game['answer']}."
            )

        game["answer"] = None

        submit_button.configure(state="disabled")
        next_button.configure(state="normal")

        update_info()

    def restart_game():

        game["round"] = 0
        game["score"] = 0
        game["answer"] = None
        game["finished"] = False

        question.set("")
        answer.set("")

        feedback.set(
            "Game restarted. Press Start Game."
        )

        answer_entry.configure(state="normal")
        submit_button.configure(state="disabled")
        next_button.configure(state="disabled")

        update_info()

    # Game buttons
    button_frame = ttk.Frame(frame)
    button_frame.pack(pady=15)

    start_button = ttk.Button(
        button_frame,
        text="Start Game",
        command=next_round
    )

    start_button.pack(side="left", padx=5)

    submit_button = ttk.Button(
        button_frame,
        text="Submit Answer",
        command=submit_answer,
        state="disabled"
    )

    submit_button.pack(side="left", padx=5)

    next_button = ttk.Button(
        button_frame,
        text="Next Round",
        command=next_round,
        state="disabled"
    )

    next_button.pack(side="left", padx=5)

    ttk.Button(
        button_frame,
        text="Restart",
        command=restart_game
    ).pack(side="left", padx=5)

    ttk.Label(
        frame,
        textvariable=feedback,
        font=("Arial", 11),
        wraplength=650
    ).pack(pady=15)

    update_info()

    return frame