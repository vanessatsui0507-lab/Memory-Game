import tkinter as tk


Target_words = [
    "balanogloss",
    "taxidermist",
    "parrallelepipede",
    "sasageyo",
    "gentleman",
    "nicola",
    "lily",
    "stephanie",
    "regina",
    "jojo",
]


def start_timer() -> None:
    countdown(30)


def countdown(seconds: int) -> None:
    if seconds > 0:
        label1.config(text=f"Time left: {seconds} sec", fg="black")
        root.after(1000, countdown, seconds - 1)
    else:
        label1.config(text="Time’s up!", fg="black")
        entry.config(state="disabled")
        check_answer()


def check_answer() -> None:
    user_text = entry.get().lower()
    input_words = user_text.split()
    matches = [word for word in input_words if word in Target_words]

    if matches:
        result_label.config(text="You have a sufficient brain capacity", fg="green")
    else:
        result_label.config(
            text="Your brain size is tiny so you have bad memory", fg="blue"
        )


root = tk.Tk()
root.title("Memory Game")

label1 = tk.Label(
    root,
    text="Enter our agreed words to prove you can remember things",
    font=("Arial", 15),
    fg="black",
)
label1.pack(pady=(10, 2))

label2 = tk.Label(
    root,
    text="Please click start timer immediately. Vanessa would know if you cheated anyway since she is omniscient",
    font=("Arial", 10),
    fg="red",
)
label2.pack(pady=(0, 10))

start_button = tk.Button(root, text="Start Timer", command=start_timer)
start_button.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 14), width=40)
entry.pack(pady=10)

submit_button = tk.Button(root, text="Submit", command=check_answer)
submit_button.pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=10)

root.mainloop()
