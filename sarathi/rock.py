import tkinter as tk
import random

class RPSGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock, Paper, Scissors Pro")
        self.root.geometry("450x550")
        self.root.config(bg="#1e1e1e") 
        self.root.resizable(False, False)

        self.user_score = 0
        self.comp_score = 0
        self.choices = ["Rock", "Paper", "Scissors"]
        self.emojis = {"Rock": "🪨", "Paper": "📄", "Scissors": "✂️"}

        self.setup_ui()

    def setup_ui(self):
     
        title = tk.Label(self.root, text="Rock, Paper, Scissors", font=("Helvetica", 20, "bold"), bg="#1e1e1e", fg="#569cd6")
        title.pack(pady=(20, 10))
        self.score_label = tk.Label(self.root, text="You: 0  |  Computer: 0", font=("Consolas", 14), bg="#1e1e1e", fg="#d4d4d4")
        self.score_label.pack(pady=10)

        arena_frame = tk.Frame(self.root, bg="#1e1e1e")
        arena_frame.pack(pady=20, fill="x")

        self.user_display = tk.Label(arena_frame, text="❓", font=("Helvetica", 60), bg="#1e1e1e", fg="white")
        self.user_display.pack(side="left", expand=True)

        vs_label = tk.Label(arena_frame, text="VS", font=("Helvetica", 16, "bold"), bg="#1e1e1e", fg="#c586c0")
        vs_label.pack(side="left", expand=True)

        self.comp_display = tk.Label(arena_frame, text="❓", font=("Helvetica", 60), bg="#1e1e1e", fg="white")
        self.comp_display.pack(side="right", expand=True)

        tk.Label(self.root, text="Your Choice          Computer's Choice", font=("Helvetica", 10), bg="#1e1e1e", fg="#808080").pack()

        self.result_label = tk.Label(self.root, text="Make your move!", font=("Helvetica", 18, "bold"), bg="#1e1e1e", fg="#ce9178")
        self.result_label.pack(pady=30)

        button_frame = tk.Frame(self.root, bg="#1e1e1e")
        button_frame.pack(pady=10)

        btn_style = {"font": ("Helvetica", 14), "width": 8, "cursor": "hand2"}

        rock_btn = tk.Button(button_frame, text="🪨 Rock", bg="#4fc1ff", fg="black", command=lambda: self.play("Rock"), **btn_style)
        rock_btn.grid(row=0, column=0, padx=10)

        paper_btn = tk.Button(button_frame, text="📄 Paper", bg="#4fc1ff", fg="black", command=lambda: self.play("Paper"), **btn_style)
        paper_btn.grid(row=0, column=1, padx=10)

        scissors_btn = tk.Button(button_frame, text="✂️ Scissors", bg="#4fc1ff", fg="black", command=lambda: self.play("Scissors"), **btn_style)
        scissors_btn.grid(row=0, column=2, padx=10)

        reset_btn = tk.Button(self.root, text="Reset Scores", font=("Helvetica", 12), bg="#f44747", fg="white", cursor="hand2", command=self.reset_game)
        reset_btn.pack(pady=20)

    def play(self, user_choice):
        """Handles the logic for a single round."""
        comp_choice = random.choice(self.choices)

        self.user_display.config(text=self.emojis[user_choice])
        self.comp_display.config(text=self.emojis[comp_choice])

        if user_choice == comp_choice:
            result_text = "It's a Tie! 🤝"
            result_color = "#dcdcaa" # Yellow
        elif (user_choice == "Rock" and comp_choice == "Scissors") or \
             (user_choice == "Paper" and comp_choice == "Rock") or \
             (user_choice == "Scissors" and comp_choice == "Paper"):
            result_text = "You Win! 🎉"
            result_color = "#4ec9b0" # Green
            self.user_score += 1
        else:
            result_text = "Computer Wins! 💻"
            result_color = "#f44747" 
            self.comp_score += 1

        self.result_label.config(text=result_text, fg=result_color)
        self.score_label.config(text=f"You: {self.user_score}  |  Computer: {self.comp_score}")

    def reset_game(self):

        self.user_score = 0
        self.comp_score = 0
        self.score_label.config(text="You: 0  |  Computer: 0")
        self.user_display.config(text="❓")
        self.comp_display.config(text="❓")
        self.result_label.config(text="Make your move!", fg="#ce9178")

if __name__ == "__main__":
    root = tk.Tk()
    app = RPSGame(root)
    root.mainloop()