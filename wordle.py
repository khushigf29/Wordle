import tkinter as tk
from tkinter import messagebox
import random

words = []
target_word = ""
max_attempts = 6
attempt = 0
feedback_labels = []

def load_words(file_path):
    global words
    try:
        with open(file_path, "r") as file:
            words = [line.strip().upper() for line in file if len(line.strip()) == 5]

        if not words:
            raise ValueError("No valid 5-letter words found")

    except FileNotFoundError:
        messagebox.showerror("Error", f"File '{file_path}' not found")
        exit()

def pick_random_word():
    global target_word
    target_word = random.choice(words)

#  Mark Letters 
def mark_letters(guess):
    marked = []
    used = [False] * len(target_word)

    # Correct position (Green)
    for i, letter in enumerate(guess):
        if letter == target_word[i]:
            marked.append(("green", letter))
            used[i] = True
        else:
            marked.append((None, letter))

    # Wrong position (Orange)
    for i, letter in enumerate(guess):
        if marked[i][0] is None and letter in target_word:
            for j, target_letter in enumerate(target_word):
                if letter == target_letter and not used[j]:
                    marked[i] = ("orange", letter)
                    used[j] = True
                    break

    return marked

# Submit Guess 
def submit_guess():
    global attempt

    guess = input_entry.get().strip().upper()

    if len(guess) != 5 or not guess.isalpha():
        messagebox.showerror("Error", "Please enter a valid 5-letter word")
        return

    if attempt >= max_attempts:
        messagebox.showinfo("Game Over", f"You're out of attempts!\nWord was: {target_word}")
        root.destroy()
        return

    marked = mark_letters(list(guess))

    for i, (color, letter) in enumerate(marked):
        feedback_labels[attempt][i].config(
            text=letter,
            bg=color if color else "white",
            fg="black"
        )

    attempt += 1
    input_entry.delete(0, tk.END)

    if guess == target_word:
        messagebox.showinfo("Congratulations", f"You guessed the word: {target_word}")
        root.destroy()
    elif attempt >= max_attempts:
        messagebox.showinfo("Game Over", f"You're out of attempts!\nWord was: {target_word}")
        root.destroy()

#  UI 
def create_ui():
    global feedback_labels, input_entry

    instructions = tk.Label(root, text="Guess the 5-letter word", font=("Arial", 16))
    instructions.pack(pady=10)

    input_entry = tk.Entry(root, font=("Arial", 14), justify="center", width=10)
    input_entry.pack(pady=5)
    input_entry.bind("<Return>", lambda event: submit_guess())

    submit_button = tk.Button(root, text="Submit", font=("Arial", 12), command=submit_guess)
    submit_button.pack(pady=5)

    feedback_frame = tk.Frame(root)
    feedback_frame.pack(pady=20)

    feedback_labels = []

    for _ in range(max_attempts):
        row = []
        for _ in range(5):
            label = tk.Label(
                feedback_frame,
                text="",
                font=("Arial", 16),
                width=2,
                height=1,
                relief="solid"
            )
            label.grid(row=len(feedback_labels), column=len(row), padx=5, pady=5)
            row.append(label)
        feedback_labels.append(row)

if __name__ == "__main__":
    load_words("words.txt")
    pick_random_word()

    root = tk.Tk()
    root.title("Wordle Game")
    root.geometry("400x500")

    create_ui()
    root.mainloop()
