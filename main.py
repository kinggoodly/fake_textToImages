from tqdm import tqdm
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import time

def check_input():
    user_input = (entry.get().lower()).strip()
    
    match user_input:
        case "steph curry":
            loading()
            show_pop(r"C:\Users\ming\Downloads\curry.jpg")
        case "kd":
            loading()
            show_pop(r"C:\Users\ming\Downloads\kd.jpg")
        case "lebron james":
            loading()
            show_pop(r"C:\Users\ming\Downloads\Goat-close-up.jpg")
        case _:
            messagebox.showerror("Error", f"ไม่พบชื่อ {user_input}")

def show_pop(image_path):
    top = tk.Toplevel(root)
    top.title("tell me what u want")
    img = Image.open(image_path)
    img = img.resize((300, 300))
    photo = ImageTk.PhotoImage(img)

    label = tk.Label(top, image=photo)
    label.image = photo 
    label.pack(padx=10, pady=10)

def loading():
    for i in tqdm(range(100)):
        time.sleep(0.02)

def main():
    global root, entry
    root = tk.Tk()
    root.title("Anything serch")

    tk.Label(root, text="tell me what u want:").pack(pady=10)
    entry = tk.Entry(root, width=40)
    entry.pack(pady=5)

    tk.Button(root, text="Hmmmmm.........", command=check_input).pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    print("========== Process start ==========")
    main()
    print("++++++++++ Generate Success ++++++++")
