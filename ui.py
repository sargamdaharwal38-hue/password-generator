import tkinter as tk
from tkinter import messagebox
from logic import generate_password
from database import save_password, fetch_passwords

def start_app():

    def generate():
        try:
            length = int(length_entry.get())
            use_upper = upper_var.get()
            use_numbers = number_var.get()
            use_symbols = symbol_var.get()

            pwd = generate_password(length, use_upper, use_numbers, use_symbols)
            output_entry.delete(0, tk.END)
            output_entry.insert(0, pwd)
        except:
            messagebox.showerror("Error", "Invalid Input!")

    def copy_password():
        app.clipboard_clear()
        app.clipboard_append(output_entry.get())
        messagebox.showinfo("Copied", "Password copied to clipboard!")

    def save_to_db():
        pwd = output_entry.get()
        if pwd:
            save_password(pwd)
            messagebox.showinfo("Saved", "Password saved to database!")
        else:
            messagebox.showwarning("Warning", "Generate password first!")

    def view_saved():
        saved = fetch_passwords()
        new_win = tk.Toplevel(app)
        new_win.title("Saved Passwords")

        for i, p in saved:
            tk.Label(new_win, text=f"{i}. {p}").pack()

    app = tk.Tk()
    app.title("Smart Password Generator")
    app.geometry("350x350")

    tk.Label(app, text="Password Length").pack()
    length_entry = tk.Entry(app)
    length_entry.pack()

    upper_var = tk.BooleanVar()
    tk.Checkbutton(app, text="Include Uppercase", variable=upper_var).pack()

    number_var = tk.BooleanVar()
    tk.Checkbutton(app, text="Include Numbers", variable=number_var).pack()

    symbol_var = tk.BooleanVar()
    tk.Checkbutton(app, text="Include Symbols", variable=symbol_var).pack()

    tk.Button(app, text="Generate Password", command=generate).pack(pady=5)

    output_entry = tk.Entry(app, font=("Arial", 14))
    output_entry.pack(pady=5)

    tk.Button(app, text="Copy", command=copy_password).pack()
    tk.Button(app, text="Save to Database", command=save_to_db).pack(pady=3)
    tk.Button(app, text="View Saved Passwords", command=view_saved).pack()

    app.mainloop()
