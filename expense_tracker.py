#expense tracker
import csv
import tkinter as tk
def button():
    save=float(entry.get())
    with open("expenses.csv", "a", newline="") as file:
      writer = csv.writer(file)
      category=categories.get()
      writer.writerow([save,category])
      added=tk.Label(root,text="your expense has been added!!")
      added.pack()

def show_expenses():
       for widget in expenses_frame.winfo_children():
            widget.destroy()  
       history_frame.tkraise()
       totals = {}
       total=0
       with open("expenses.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                  if len(row) < 2:
                   continue
                  amount = float(row[0])
                  category = row[1]
                  total=total+amount
                  if category in totals:
                        totals[category] += amount
                  else:
                        totals[category] = amount
       for category, amount in totals.items():
            label = tk.Label(expenses_frame, text=f"{category}: ₹{amount}")

            label.pack()
       label2 = tk.Label(expenses_frame, text="total amount spent:  ₹"+str(total))
       label2.pack()
   
   

def gohome():
      home_frame.tkraise()

root=tk.Tk()
home_frame = tk.Frame(root)
home_frame.place(relwidth=1, relheight=1)
history_frame = tk.Frame(root)
history_frame.place(relwidth=1, relheight=1)
home_frame.tkraise()
expenses_frame = tk.Frame(history_frame)
expenses_frame.pack()
root.title("expense tracker")
root.geometry("800x400")
label=tk.Label(home_frame,text="EXPENSE TRACKER",font=("Arial",20,"bold"))
label.pack(pady=20)
entry=tk.Entry(home_frame)
options=["food","clothes","hygiene","groceries","personal","others"]
categories=tk.StringVar()
categories.set("others")
dropdown=tk.OptionMenu(home_frame,categories,*options)
button=tk.Button(home_frame,text="add expense",command=button)

backbutton = tk.Button(history_frame,text="Back to Home",command=gohome)

backbutton.pack()

show=tk.Button(home_frame,text="show my expenses",command=show_expenses)
show.pack()
entry.pack()
dropdown.pack()
button.pack()
root.mainloop()

