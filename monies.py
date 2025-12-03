from tkinter import *
from tkinter import messagebox

# Function to calculate Simple and Compound Interest
def calculate_interest(formula):
    try:#test block
        principal = float(entry_principal.get())
        rate = float(entry_rate.get())
        time = float(entry_time.get())

        if formula == 0:
            simple_interest = (principal * rate * time) / 100
            label_result_si.config(text=f"Simple Interest: ₹{simple_interest:.2f}")
        
        elif formula == 1:
            compound_interest = principal * ((1 + rate / 100) ** time) - principal
            label_result_ci.config(text=f"Compound Interest: ₹{compound_interest:.2f}")

        
    except ValueError:#if error in your try it will come to except
        messagebox.showerror("Error!", "Entry values were not filled :(")
        label_result_ci.config(text="")

# Setup main window
window = Tk()
window.title("Interest Calculator App")
window.geometry("400x400")

# Labels and Entry fields
Label(window, text="Principal Amount (₹):").grid(row=0, column=2, padx=10, pady=10, sticky="w")
entry_principal = Entry(window)
entry_principal.grid(row=0, column=3, padx=10, pady=10)

Label(window, text="Rate of Interest (% per year):").grid(row=1, column=2, padx=10, pady=10, sticky="w")
entry_rate = Entry(window)
entry_rate.grid(row=1, column=3, padx=10, pady=10)

Label(window, text="Time Period (in years):").grid(row=2, column=2, padx=10, pady=10, sticky="w")
entry_time = Entry(window)
entry_time.grid(row=2, column=3, padx=10, pady=10)

# Button to calculate
btn_calculate = Button(window, text="Calculate Simple Interest", command= lambda : calculate_interest(0))
btn_calculate.grid(row=3, column=2, columnspan=2, pady=15)

btn_calculate_1 = Button(window, text="Calculate Compound Interest", command= lambda : calculate_interest(1))
btn_calculate_1.grid(row=4, column=2, columnspan=2, pady=15)

# Labels to display results
label_result_si = Label(window, text="", fg="blue")
label_result_si.grid(row=6, column=2, columnspan=2)

label_result_ci = Label(window, text="", fg="green")
label_result_ci.grid(row=8, column=2, columnspan=2)

# Start GUI event loop
window.mainloop()
