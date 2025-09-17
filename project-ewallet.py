import tkinter as tk
from tkinter import messagebox

# Start with an empty account database
# Accounts are now keyed by name instead of account number
accounts = {}

# Check balance by name
def check_balance():
    name = entry_account.get().strip()
    if not name:
        messagebox.showerror("Error", "Please enter a name!")
        return

    if name in accounts:
        acc_no = accounts[name]["acc_no"]
        bal = accounts[name]["balance"]
        messagebox.showinfo("Balance", f"Account: {name}\nAccount No: {acc_no}\nBalance: ₹{bal}")
    else:
        messagebox.showerror("Error", "Account not found!")

# Transfer money
def transfer_money():
    sender_name = entry_sender.get().strip()
    receiver_name = entry_receiver.get().strip()
    try:
        amount = int(entry_amount.get())
    except ValueError:
        messagebox.showerror("Error", "Enter a valid amount!")
        return

    if not sender_name or not receiver_name:
        messagebox.showerror("Error", "Please enter both sender and receiver names!")
        return

    if sender_name not in accounts or receiver_name not in accounts:
        messagebox.showerror("Error", "Invalid account name(s)!")
        return
    if accounts[sender_name]["balance"] < amount:
        messagebox.showerror("Error", "Insufficient balance!")
        return

    accounts[sender_name]["balance"] -= amount
    accounts[receiver_name]["balance"] += amount
    messagebox.showinfo("Success",
        f"₹{amount} transferred from {sender_name} to {receiver_name}")

# Add new account
def add_account():
    acc_no = entry_new_acc.get().strip()
    name = entry_new_name.get().strip()
    try:
        bal = int(entry_new_bal.get())
    except ValueError:
        messagebox.showerror("Error", "Enter a valid balance!")
        return

    if not acc_no or not name:
        messagebox.showerror("Error", "Fill all fields!")
        return
    if name in accounts:
        messagebox.showerror("Error", "Account name already exists!")
        return

    accounts[name] = {"acc_no": acc_no, "balance": bal}
    messagebox.showinfo("Success", f"Account '{name}' created with Account No: {acc_no} and Balance: ₹{bal}")

# GUI
root = tk.Tk()
root.title("Money Transfer App")
root.geometry("400x500")

# Check Balance
tk.Label(root, text="Check Balance", font=("Arial", 12, "bold")).pack(pady=5)
tk.Label(root, text="Enter Name:").pack()
entry_account = tk.Entry(root)
entry_account.pack()
tk.Button(root, text="Check Balance", command=check_balance).pack(pady=5)

# Money Transfer
tk.Label(root, text="\nMoney Transfer", font=("Arial", 12, "bold")).pack(pady=5)
tk.Label(root, text="Sender Name:").pack()
entry_sender = tk.Entry(root)
entry_sender.pack()
tk.Label(root, text="Receiver Name:").pack()
entry_receiver = tk.Entry(root)
entry_receiver.pack()
tk.Label(root, text="Amount:").pack()
entry_amount = tk.Entry(root)
entry_amount.pack()
tk.Button(root, text="Transfer", command=transfer_money).pack(pady=10)

# Add Account
tk.Label(root, text="\nAdd New Account", font=("Arial", 12, "bold")).pack(pady=5)
tk.Label(root, text="Account No:").pack()
entry_new_acc = tk.Entry(root)
entry_new_acc.pack()
tk.Label(root, text="Name:").pack()
entry_new_name = tk.Entry(root)
entry_new_name.pack()
tk.Label(root, text="Initial Balance:").pack()
entry_new_bal = tk.Entry(root)
entry_new_bal.pack()
tk.Button(root, text="Add Account", command=add_account).pack(pady=10)

root.mainloop()
