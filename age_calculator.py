
# Yunik
# Age Calculator using Python and Tkinter

import tkinter as tk
from datetime import date


# Function to calculate age
def calculate_age():

    try:
        # Get birth year from the input box
        birth_year = int(year_entry.get())

        # Get the current year
        current_year = date.today().year

        # Check if the birth year is valid
        if birth_year <= 0 or birth_year > current_year:
            result_label.config(text="Please enter a valid birth year.")
            return

        # Calculate age
        age = current_year - birth_year

        # Display the result
        result_label.config(text=f"Your age is: {age} years old")

    except ValueError:
        # Handle invalid input
        result_label.config(text="Please enter a valid year.")


# Create the main application window
root = tk.Tk()

# Set window title
root.title("Age Calculator")

# Prevent window resizing
root.resizable(False, False)

# Set window size
root.geometry("400x400")


# Main heading
label = tk.Label(
    root,
    text="Age Calculator",
    font=("Arial", 20)
)
label.pack(pady=20)


# Birth year input
year_label = tk.Label(root, text="Enter your birth year")
year_label.pack()

year_entry = tk.Entry(root, width=20)
year_entry.pack(pady=10)


# Calculate button
calculate_button = tk.Button(
    root,
    text="Calculate Age",
    command=calculate_age
)
calculate_button.pack(pady=20)


# Display result
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 16)
)
result_label.pack(pady=10)


# Run the application
root.mainloop()
