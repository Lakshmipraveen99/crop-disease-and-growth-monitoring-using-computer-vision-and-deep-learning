import tkinter as tk
from tkinter import filedialog, messagebox

root = tk.Tk()
root.title("Crop Monitoring System")
root.geometry("600x450")
root.configure(bg="lightgreen")

title = tk.Label(
    root,
    text="CROP DISEASE IDENTIFICATION",
    font=("Arial", 18, "bold"),
    bg="lightgreen"
)
title.pack(pady=30)

def upload_image():
    global image_path
    image_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.png *.jpeg")]
    )
    if image_path:
        messagebox.showinfo("Success", "Image Uploaded Successfully")

upload_button = tk.Button(
    root,
    text="Upload Vegetable Image",
    command=upload_image
)
upload_button.pack(pady=15)

def scan_image():
    messagebox.showinfo("Scanning", "Image Scanning Started")

scan_button = tk.Button(
    root,
    text="Scan Image",
    command=scan_image
)
scan_button.pack(pady=15)

def growth_monitor():
    messagebox.showinfo("Growth", "Growth Monitoring Started")

growth_button = tk.Button(
    root,
    text="Growth Monitoring",
    command=growth_monitor
)
growth_button.pack(pady=15)

root.mainloop()