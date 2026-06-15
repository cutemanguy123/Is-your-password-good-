import customtkinter as ctk

app = ctk.CTk()
app.geometry("500x400")
app.title("Password Checker")

label = ctk.CTkLabel(app, text="Password:")
label.pack(pady=10)

entry = ctk.CTkEntry(app, width=250)
entry.pack(pady=10)

result = ctk.CTkTextbox(app, width=400, height=200)
result.pack(pady=10)

def check_password():
    result.delete("1.0", "end")

    a = entry.get()

    digits = ["0", "1" ,"2" ,"3", "4", "5", "6", "7", "8", "9"]
    UL = [
        "A", "B", "C", "D", "E", "F", "G",
        "H", "I", "J", "K", "L", "M", "N",
        "O", "P", "Q", "R", "S", "T", "U",
        "V", "W", "X", "Y", "Z"
    ]

    LL = [
        "a", "b", "c", "d", "e", "f", "g",
        "h", "i", "j", "k", "l", "m", "n",
        "o", "p", "q", "r", "s", "t", "u",
        "v", "w", "x", "y", "z"
    ]

    symbols = ["#", "!", "'", "^", "+", "£", "$", ">", "<", "%", "½", "&", "/", "{", "(", "[", ")", "]", "=", "}"]

    if len(a) < 8:
        result.insert("end", "Password is too short!\n")

    if not any(char in UL for char in a):
        result.insert("end", "Put an uppercase letter in the password!\n")

    if not any(char in LL for char in a):
        result.insert("end", "Put a lowercase letter in the password!\n")

    if not any(char in digits for char in a):
        result.insert("end", "Put a number in the password!\n")

    if not any(char in symbols for char in a):
        result.insert("end", "Put a symbol in the password!\n")

button = ctk.CTkButton(app, text="Check Password", command=check_password)
button.pack(pady=10)

app.mainloop()
