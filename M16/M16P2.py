import tkinter as tk
from tkinter import messagebox

# Save the calculation to a text file
def save_results(length, width, area):
    with open("rectangle_results.txt", "a") as file:
        file.write(f"Length: {length:.2f}\n")
        file.write(f"Width:  {width:.2f}\n")
        file.write(f"Area:   {area:.2f}\n")
        file.write("--------------------\n")

# Calculate, display, and save the rectangle's area
def calculate_area():
    try:
        length = float(length_entry.get())
        width = float(width_entry.get())

        area = length * width

        result_label.config(text=f"Area: {area:.2f}")

        save_results(length, width, area)

    except ValueError:
        messagebox.showerror("Error", "Enter valid numbers.")

    except OSError:
        messagebox.showerror("Error", "Unable to save results.")

# Create the main window
window = tk.Tk()
window.title("Rectangle Area Calculator")
window.geometry("350x250")

# Create input fields
tk.Label(window, text="Enter length:").pack()
length_entry = tk.Entry(window)
length_entry.pack()

tk.Label(window, text="Enter width:").pack()
width_entry = tk.Entry(window)
width_entry.pack()

# Create the calculation button
tk.Button(window, text="Calculate Area",
          command=calculate_area).pack(pady=15)

# Display the calculated result
result_label = tk.Label(window, text="Area: ")
result_label.pack()

# Run the graphical interface
window.mainloop()
