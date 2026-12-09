import string
import random
import tkinter as tk


chars = string.ascii_letters + string.digits + "!@#$%^&()-_=+/."


def generate_password(length):
    password = []
    for i in range(length):
        password.append(random.choice(chars))
    return "".join(password)


def main():
    # Main window
    root = tk.Tk()
    root.title("Password Generator")
    root.geometry("560x560")
    root.resizable(False, False)
    root.configure(bg="#0B1220")

    # Color palette
    background = "#0B1220"
    card_color = "#111C2E"
    input_color = "#0A1424"
    primary = "#718BFF"
    primary_hover = "#879DFF"
    text_color = "#F3F6FF"
    muted_color = "#9AA8C2"
    success_color = "#70D6A5"
    error_color = "#FF8D9A"

    def make_button(parent, text, command, bg, hover_bg, fg="#FFFFFF", width=None):
        button = tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg=fg,
            activebackground=hover_bg,
            activeforeground=fg,
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Segoe UI", 11, "bold"),
            padx=18,
            pady=11,
            width=width,
        )
        button.bind("<Enter>", lambda event: button.configure(bg=hover_bg))
        button.bind("<Leave>", lambda event: button.configure(bg=bg))
        return button

    # Centered content
    shell = tk.Frame(root, bg=background)
    shell.pack(fill="both", expand=True, padx=30, pady=25)

    tk.Label(
        shell,
        text="PASSWORD GENERATOR",
        bg=background,
        fg=primary,
        font=("Segoe UI", 10, "bold"),
    ).pack(pady=(5, 9))

    tk.Label(
        shell,
        text="Create a Random Password",
        bg=background,
        fg=text_color,
        font=("Segoe UI", 22, "bold"),
    ).pack()

    tk.Label(
        shell,
        text="Choose a password length and generate a new password.",
        bg=background,
        fg=muted_color,
        font=("Segoe UI", 10),
    ).pack(pady=(8, 22))

    card = tk.Frame(shell, bg=card_color, highlightthickness=1, highlightbackground="#22314B")
    card.pack(fill="both", expand=True)

    input_frame = tk.Frame(card, bg=card_color)
    input_frame.pack(fill="x", padx=30, pady=(30, 18))

    tk.Label(
        input_frame,
        text="Password Length",
        bg=card_color,
        fg=text_color,
        font=("Segoe UI", 11, "bold"),
        anchor="e",
    ).pack(fill="x", pady=(0, 10))

    length_entry = tk.Entry(
        input_frame,
        justify="center",
        bg=input_color,
        fg=text_color,
        insertbackground=text_color,
        relief="flat",
        bd=0,
        font=("Segoe UI", 18),
        highlightthickness=1,
        highlightbackground="#2B3B59",
        highlightcolor=primary,
    )
    length_entry.pack(fill="x", ipady=12)
    length_entry.insert(0, "16")

    error_label = tk.Label(
        input_frame,
        text="",
        bg=card_color,
        fg=error_color,
        font=("Segoe UI", 9),
        anchor="e",
    )
    error_label.pack(fill="x", pady=(7, 0))

    result_frame = tk.Frame(card, bg=card_color)

    tk.Label(
        result_frame,
        text="Generated Password",
        bg=card_color,
        fg=text_color,
        font=("Segoe UI", 11, "bold"),
    ).pack(fill="x", padx=30, pady=(25, 10))

    password_entry = tk.Entry(
        result_frame,
        justify="center",
        bg=input_color,
        fg=success_color,
        readonlybackground=input_color,
        relief="flat",
        bd=0,
        font=("Consolas", 14, "bold"),
        state="readonly",
        highlightthickness=1,
        highlightbackground="#2B3B59",
    )
    password_entry.pack(fill="x", padx=30, ipady=14)

    copy_status = tk.Label(
        result_frame,
        text="",
        bg=card_color,
        fg=success_color,
        font=("Segoe UI", 9),
    )
    copy_status.pack(pady=(7, 0))

    def copy_password():
        password = password_entry.get()
        root.clipboard_clear()
        root.clipboard_append(password)
        root.update()
        copy_status.configure(text="Password copied!")

    make_button(
        result_frame,
        "Copy Password",
        copy_password,
        bg="#263A5C",
        hover_bg="#304A73",
        fg=text_color,
    ).pack(pady=(12, 22))

    tk.Label(
        result_frame,
        text="Would you like another password?",
        bg=card_color,
        fg=text_color,
        font=("Segoe UI", 12, "bold"),
    ).pack(pady=(0, 14))

    def generate_and_show():
        try:
            length = int(length_entry.get())
        except ValueError:
            error_label.configure(text="Please enter the password length as a whole number.")
            length_entry.focus_set()
            return

        error_label.configure(text="")
        password = generate_password(length)

        password_entry.configure(state="normal")
        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)
        password_entry.configure(state="readonly")
        copy_status.configure(text="")

        input_frame.pack_forget()
        result_frame.pack(fill="x", expand=True, padx=0, pady=(0, 24))

    def generate_another():
        result_frame.pack_forget()
        length_entry.delete(0, tk.END)
        length_entry.insert(0, "16")
        error_label.configure(text="")
        input_frame.pack(fill="x", padx=30, pady=(30, 18))
        length_entry.focus_set()

    choice_frame = tk.Frame(result_frame, bg=card_color)
    choice_frame.pack(pady=(0, 25))

    make_button(
        choice_frame,
        "Yes, Generate Another",
        generate_another,
        bg=primary,
        hover_bg=primary_hover,
    ).pack(side="right", padx=6)

    make_button(
        choice_frame,
        "No, Exit",
        root.destroy,
        bg="#29364B",
        hover_bg="#394A65",
        fg=text_color,
    ).pack(side="right", padx=6)

    make_button(
        input_frame,
        "Generate Password",
        generate_and_show,
        bg=primary,
        hover_bg=primary_hover,
    ).pack(fill="x", pady=(17, 0))

    tk.Label(
        shell,
        text="Simple and Fast Password Generation",
        bg=background,
        fg="#667792",
        font=("Segoe UI", 9),
    ).pack(pady=(15, 0))

    length_entry.focus_set()
    root.bind("<Return>", lambda event: generate_and_show() if input_frame.winfo_ismapped() else None)
    root.mainloop()


if __name__ == "__main__":
    main()
