import tkinter as tk

def main():
    root = tk.Tk()
    root.title("Little Program")
    root.geometry("300x150")

    label = tk.Label(root, text="Hello from Little Program!", font=("Arial", 14))
    label.pack(expand=True)

    btn = tk.Button(root, text="Close", command=root.destroy)
    btn.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()
