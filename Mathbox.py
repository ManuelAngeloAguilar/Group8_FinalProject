import tkinter as tk
from tkinter import messagebox
import random

# ==========================================
# MATHBOX: COIN & DICE CHALLENGE
# ==========================================

class MathBox:

    def __init__(self, root):

        self.root = root
        self.root.title("MATHBOX - Coin & Dice Challenge")
        self.root.geometry("600x650")
        self.root.resizable(False, False)
        self.root.configure(bg="#17233b")

        self.score = 0
        self.round_number = 0
        self.total_rounds = 10
        self.game_mode = ""
        self.correct_answer = ""
        self.game_active = False

        self.create_interface()

    # ======================================
    # MAIN INTERFACE
    # ======================================

    def create_interface(self):

        tk.Label(
            self.root,
            text="MATHBOX",
            font=("Arial", 32, "bold"),
            bg="#17233b",
            fg="#ffffff"
        ).pack(pady=(20, 5))

        tk.Label(
            self.root,
            text="COIN & DICE CHALLENGE",
            font=("Arial", 13, "bold"),
            bg="#17233b",
            fg="#f5c542"
        ).pack(pady=5)

        # Score display
        self.score_label = tk.Label(
            self.root,
            text="SCORE: 0",
            font=("Arial", 16, "bold"),
            bg="#263653",
            fg="#ffffff",
            padx=20,
            pady=10
        )
        self.score_label.pack(pady=15)

        # Round display
        self.round_label = tk.Label(
            self.root,
            text="ROUND: 0 / 10",
            font=("Arial", 12),
            bg="#17233b",
            fg="#ffffff"
        )
        self.round_label.pack()

        # Game display
        self.display = tk.Label(
            self.root,
            text="Welcome to MathBox!\n\nChoose your game to begin.",
            font=("Arial", 16, "bold"),
            bg="#263653",
            fg="#ffffff",
            width=43,
            height=6,
            wraplength=480
        )
        self.display.pack(padx=20, pady=20)

        # Game buttons
        button_frame = tk.Frame(
            self.root,
            bg="#17233b"
        )
        button_frame.pack(pady=5)

        self.coin_button = tk.Button(
            button_frame,
            text="🪙 COIN GAME",
            font=("Arial", 13, "bold"),
            bg="#f5c542",
            fg="#17233b",
            width=15,
            command=lambda: self.start_game("COIN")
        )
        self.coin_button.grid(row=0, column=0, padx=8)

        self.dice_button = tk.Button(
            button_frame,
            text="🎲 DICE GAME",
            font=("Arial", 13, "bold"),
            bg="#67c6a5",
            fg="#17233b",
            width=15,
            command=lambda: self.start_game("DICE")
        )
        self.dice_button.grid(row=0, column=1, padx=8)

        # Answer input
        self.answer_entry = tk.Entry(
            self.root,
            font=("Arial", 17),
            justify="center",
            width=20,
            state="disabled"
        )
        self.answer_entry.pack(pady=15)

        self.answer_entry.bind(
            "<Return>",
            lambda event: self.check_answer()
        )

        # Submit button
        self.submit_button = tk.Button(
            self.root,
            text="SUBMIT ANSWER",
            font=("Arial", 12, "bold"),
            bg="#f5c542",
            fg="#17233b",
            width=20,
            state="disabled",
            command=self.check_answer
        )
        self.submit_button.pack(pady=5)

        # Next round button
        self.next_button = tk.Button(
            self.root,
            text="NEXT ROUND",
            font=("Arial", 12, "bold"),
            bg="#67c6a5",
            fg="#17233b",
            width=20,
            state="disabled",
            command=self.next_round
        )
        self.next_button.pack(pady=5)

        # Feedback
        self.feedback = tk.Label(
            self.root,
            text="Choose Coin Game or Dice Game!",
            font=("Arial", 11, "bold"),
            bg="#17233b",
            fg="#f5c542"
        )
        self.feedback.pack(pady=10)

    # ======================================
    # START GAME
    # ======================================

    def start_game(self, mode):

        self.game_mode = mode
        self.score = 0
        self.round_number = 0
        self.game_active = True

        self.coin_button.config(state="disabled")
        self.dice_button.config(state="disabled")

        self.score_label.config(text="SCORE: 0")

        self.next_round()

    # ======================================
    # NEXT ROUND
    # ======================================

    def next_round(self):

        if self.round_number >= self.total_rounds:
            self.finish_game()
            return

        self.round_number += 1

        self.round_label.config(
            text=f"ROUND: {self.round_number} / {self.total_rounds}"
        )

        self.feedback.config(text="Solve the challenge!")

        self.answer_entry.config(state="normal")
        self.answer_entry.delete(0, tk.END)

        self.submit_button.config(state="normal")
        self.next_button.config(state="disabled")

        if self.game_mode == "COIN":
            self.coin_challenge()

        elif self.game_mode == "DICE":
            self.dice_challenge()

    # ======================================
    # COIN CHALLENGE
    # ======================================

    def coin_challenge(self):

        # Flip three coins
        coins = [
            random.choice(["HEADS", "TAILS"])
            for i in range(3)
        ]

        heads = coins.count("HEADS")

        coin_display = "   |   ".join(coins)

        # Random question
        question_type = random.choice([1, 2])

        if question_type == 1:

            self.correct_answer = str(heads)

            question = (
                f"COIN RESULTS:\n\n"
                f"{coin_display}\n\n"
                f"How many HEADS appeared?"
            )

        else:

            self.correct_answer = "1/2"

            question = (
                f"COIN RESULTS:\n\n"
                f"{coin_display}\n\n"
                f"What is the probability of getting\n"
                f"HEADS in one fair coin toss?\n\n"
                f"Answer as a fraction."
            )

        self.display.config(text=question)

    # ======================================
    # DICE CHALLENGE
    # ======================================

    def dice_challenge(self):

        # Roll two dice
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)

        total = dice1 + dice2

        question_type = random.choice([1, 2])

        if question_type == 1:

            self.correct_answer = str(total)

            question = (
                f"DICE RESULTS:\n\n"
                f"🎲 DIE 1: {dice1}\n"
                f"🎲 DIE 2: {dice2}\n\n"
                f"What is the SUM of the two dice?"
            )

        else:

            self.correct_answer = "1/2"

            question = (
                f"DICE RESULTS:\n\n"
                f"🎲 DIE 1: {dice1}\n"
                f"🎲 DIE 2: {dice2}\n\n"
                f"What is the probability of rolling\n"
                f"an EVEN number on one fair die?\n\n"
                f"Answer as a fraction."
            )

        self.display.config(text=question)

    # ======================================
    # CHECK ANSWER
    # ======================================

    def check_answer(self):

        user_answer = self.answer_entry.get().strip()

        if user_answer == "":
            messagebox.showwarning(
                "No Answer",
                "Please enter your answer first!"
            )
            return

        # Accept equivalent fraction and decimal answers
        correct = user_answer.replace(" ", "") in {
            self.correct_answer,
            "0.5" if self.correct_answer == "1/2" else "",
            "50%" if self.correct_answer == "1/2" else ""
        }

        if correct:

            self.score += 10

            self.feedback.config(
                text="CORRECT! +10 POINTS",
                fg="#67e6a5"
            )

        else:

            self.feedback.config(
                text=f"WRONG! Correct answer: {self.correct_answer}",
                fg="#ff8585"
            )

        self.score_label.config(
            text=f"SCORE: {self.score}"
        )

        # Prevent multiple submissions
        self.answer_entry.config(state="disabled")
        self.submit_button.config(state="disabled")
        self.next_button.config(state="normal")

        if self.round_number == self.total_rounds:
            self.next_button.config(text="VIEW FINAL SCORE")
        else:
            self.next_button.config(text="NEXT ROUND")

    # ======================================
    # FINISH GAME
    # ======================================

    def finish_game(self):

        self.game_active = False

        if self.score == 100:
            result = "PERFECT SCORE! EXCELLENT!"
        elif self.score >= 70:
            result = "GREAT JOB!"
        elif self.score >= 40:
            result = "GOOD EFFORT! KEEP PRACTICING!"
        else:
            result = "KEEP LEARNING AND TRY AGAIN!"

        self.display.config(
            text=(
                "GAME FINISHED!\n\n"
                f"FINAL SCORE: {self.score}/100\n\n"
                f"{result}"
            )
        )

        self.feedback.config(
            text="Thank you for playing MathBox!",
            fg="#f5c542"
        )

        self.answer_entry.config(state="disabled")
        self.submit_button.config(state="disabled")
        self.next_button.config(
            text="PLAY AGAIN",
            state="normal",
            command=self.restart_game
        )

    # ======================================
    # RESTART GAME
    # ======================================

    def restart_game(self):

        self.display.config(
            text="Choose your game to begin again!"
        )

        self.score = 0
        self.round_number = 0

        self.score_label.config(text="SCORE: 0")
        self.round_label.config(text="ROUND: 0 / 10")

        self.answer_entry.config(state="disabled")
        self.answer_entry.delete(0, tk.END)

        self.next_button.config(
            text="NEXT ROUND",
            state="disabled",
            command=self.next_round
        )

        self.coin_button.config(state="normal")
        self.dice_button.config(state="normal")

        self.feedback.config(
            text="Choose Coin Game or Dice Game!"
        )


# ==========================================
# RUN MATHBOX
# ==========================================

if __name__ == "__main__":

    root = tk.Tk()

    game = MathBox(root)

    root.mainloop()
