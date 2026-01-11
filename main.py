import tkinter as tk

root = tk.Tk()
root.title("Length Converter App")
root.geometry("400x400")

def convert_length():
    """We will be converting inches to centimeteres"""
    try:
        inches = float(entry_value.get())
        centimeters = inches * 2.54
        label_result.config(text=f"Result: {centimeters:.2f} cm")
    except ValueError:
        label_result.config(text="Please enter a valid number")

label_title = tk.Label(root, text="Inches to Centimeters", font=("Arial", 18))
label_title.pack(pady=30)

entry_value = tk.Entry(root, font=("Arial", 14), justify="center")
entry_value.pack(pady=15)

btn_convert = tk.Button(root, text="Convert", font=("Arial", 14), command=convert_length)
btn_convert.pack(pady=20)

label_result = tk.Label(root, text="Result:", font=("Arial", 14))
label_result.pack(pady=15)

root.mainloop()