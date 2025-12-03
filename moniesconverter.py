from tkinter import *
from tkinter import messagebox

def convert(convertto):
    try:
        monies = float(entry_monies.get())
        convert_to_usd = monies * 0.27
        convert_to_aud = monies * 0.41
        convert_to_inr = monies * 24.54
        convert_to_php = monies * 16.04

        if convertto == 0:
            label_result_usd.config(text=f"AED to USD is: {convert_to_usd:.2f}")
        
        elif convertto == 1:
            label_result_aud.config(text=f"AED to AUD is: {convert_to_aud:.2f}")

        elif convertto == 2:
            label_result_inr.config(text=f"AED to INR is: {convert_to_inr:.2f}")

        elif convertto == 3:
            label_result_php.config(text=f"AED to PHP is: {convert_to_php:.2f}")

        
    except ValueError:#if error in your try it will come to except
        messagebox.showerror("Error!", "Entry values were not filled or filled incorrectly :(")

# Setup main window
window = Tk()
window.title("Currency Converter App")
window.geometry("300x400")

# Labels and Entry fields
Label(window, text="Enter in Dirhams (AED): ").grid(row=0, column=2, padx=10, pady=10, sticky="w")
entry_monies = Entry(window)
entry_monies.grid(row=0, column=3, padx=10, pady=10)

# Button to calculate
btn_calculate = Button(window, text="Calculate US Dollar", command= lambda : convert(0))
btn_calculate.grid(row=3, column=2, columnspan=2, pady=15)

btn_calculate_1 = Button(window, text="Calculate Australian Dollar", command= lambda : convert(1))
btn_calculate_1.grid(row=4, column=2, columnspan=2, pady=15)

btn_calculate_2 = Button(window, text="Convert to Indian Rupees", command= lambda : convert(2))
btn_calculate_2.grid(row=6, column=2, columnspan=2, pady=15)

btn_calculate_2 = Button(window, text="Convert to Philippine Peso", command= lambda : convert(3))
btn_calculate_2.grid(row=8, column=2, columnspan=2, pady=15)

# Labels to display results
label_result_usd = Label(window, text="", fg="blue")
label_result_usd.grid(row=10, column=2, columnspan=2)

label_result_aud = Label(window, text="", fg="green")
label_result_aud.grid(row=12, column=2, columnspan=2)

label_result_inr = Label(window, text="", fg="orange")
label_result_inr.grid(row=14, column=2, columnspan=2)

label_result_php = Label(window, text="", fg="red")
label_result_php.grid(row=16, column=2, columnspan=2)

# Start GUI event loop
window.mainloop()
