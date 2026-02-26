from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
from PIL.ImageFile import ImageFile
import math

window = Tk()
window.title('Approxy')
window.geometry('1280x960')
# funktion til at skifte frames
def show_frame(frame):
    frame.tkraise()
#funktion når vi klikker vores accept knap
def next_page():
    selection = listbox.curselection()
    
    if not selection:
        messagebox.showwarning("Warning", "Please select an option.")
        return
    
    choice = listbox.get(selection[0])
    
    if choice == "High school":
        show_frame(highschool_page)
    elif choice == "Undergraduate":
        show_frame(undergraduate_page)
#Titel i toppen
title = Label(window, text='Approxy', font=("Arial Bold", 50))
title.grid()
#kontainer (mærsk)
container=Frame(window)
container.place(relx=0.5,rely=0.55, anchor=CENTER, width=400, height=400)

container.grid_propagate(False)
#Side 1
page1 = Frame(container)
page1.grid(row=0, column=0, sticky="nsew")

label1 = Label(page1,
               text="Welcome to APProxy!\nPlease choose your education level below:",
               font=("Arial Bold", 12))
label1.pack(pady=10)

listbox = Listbox(page1,
                  height=3,
                  width=20,
                  bg="grey",
                  fg="white",
                  highlightcolor="yellow",
                  font=("Arial Bold", 22),
                  selectmode="single")

listbox.insert(END, "High school")
listbox.insert(END, "Undergraduate")
listbox.insert(END, "Graduate or PHD")
listbox.pack(pady=20)

btn1 = Button(page1, text="Accept", command=next_page)
btn1.pack(pady=10)

tooltip = Toplevel(window)
tooltip.withdraw()  
tooltip.overrideredirect(True)  

tooltip_label = Label(tooltip,
                      text="",
                      background="#ffffe0",
                      relief="solid",
                      borderwidth=1,
                      font=("Arial", 10))
tooltip_label.pack()

def show_tooltip(event):
    index = listbox.nearest(event.y)

    if index < 0:
        tooltip.withdraw()
        return

    text = listbox.get(index)

    if text == "High school":
        description = "Beginner-friendly academic resources."
    elif text == "Undergraduate":
        description = "Advanced university-level tools."
    elif text == "Graduate or PHD":
        description = "Specialised tools for research."

    tooltip_label.config(text=description)

    # Sæt tooltip tæt på kursor
    x = event.x_root + 10
    y = event.y_root + 10
    tooltip.geometry(f"+{x}+{y}")
    tooltip.deiconify()

def hide_tooltip(event):
    tooltip.withdraw()

listbox.bind("<Motion>", show_tooltip)
listbox.bind("<Leave>", hide_tooltip)

#high school side
highschool_page = Frame(container)
highschool_page.grid(row=0, column=0, sticky="nsew")
    #load billede
image=Image.open("integral.png")
image=image.resize((325,250))
photo=ImageTk.PhotoImage(image)

button=Button(highschool_page, image = photo, height=250, width=325, text="Integration", command=lambda: show_frame(Integration))
button.grid(sticky="nsew")
button.image = photo

#Label(highschool_page,
      #text="High School Section",
      #font=("Arial Bold", 20)).pack(pady=40)
#Button(highschool_page,
       #text="Back",
       #command=lambda: show_frame(page1)).pack()

#under graduate side
undergraduate_page = Frame(container)
undergraduate_page.grid(row=0, column=0, sticky="nsew")

Label(undergraduate_page,
      text="Undergraduate Section",
      font=("Arial Bold", 20)).pack(pady=40)

Button(undergraduate_page,
       text="Back",
       command=lambda: show_frame(page1)).pack()

#integrationsside
Integration = Frame(container)
Integration.grid(row=0, column=0, sticky="nsew")

#load billede
img1 = Image.open("trapez metode.png")
img1 = img1.resize((325,250))
photo1 = ImageTk.PhotoImage(img1)

button=Button(Integration, image = photo1, height=250, width=325, text="Trapez", command=lambda: show_frame(Trapezsolve))
button.grid(sticky="nsew")

#trapez solve
Trapezsolve = Frame(container)
Trapezsolve.grid(row=0,column=0,sticky="nsew")

#titeltrapez=Label(Trapezsolve, font=("Arial Bold", 30), text="Trapezoidal rule")
#titeltrapez.grid()

def calculate():
    try:
        dx_val = float(dx_var.get())
        a_val = float(a_var.get())
        b_val = float(b_var.get())
        tol_val = float(tol_var.get())  # optional, not used in basic trapezoidal
        
        # Create function from user input
        expr = func_var.get()
        f = lambda x: eval(expr, {"x": x, **vars(math), "__builtins__": {}})
        
        # Generate x values
        x_values = []
        current = a_val
        while current <= b_val:
            x_values.append(current)
            current += dx_val
        
        # Compute y values
        y_values = [f(x) for x in x_values]
        
        # Simple Trapezoidal approximation
        approx = 0
        for i in range(len(y_values)-1):
            approx += (y_values[i] + y_values[i+1])/2 * dx_val
        
        result_label.config(text=f"Approximation: {approx:.6f}")
    
    except Exception as e:
        result_label.config(text=f"Error: {e}")

# Title
Label(Trapezsolve, text="Trapezoidal Rule", font=("Arial Bold", 24)).grid(row=0, column=0, columnspan=2, pady=10)

# Inputs
dx_var = StringVar()
a_var = StringVar()
b_var = StringVar()
tol_var = StringVar()
func_var = StringVar()

inputs = [("Step size dx:", dx_var),
          ("Lower bound a:", a_var),
          ("Upper bound b:", b_var),
          ("Tolerance:", tol_var),
          ("Function f(x):", func_var)]

for i, (label_text, var) in enumerate(inputs, start=1):
    Label(Trapezsolve, text=label_text).grid(row=i, column=0, sticky="e", padx=5, pady=5)
    Entry(Trapezsolve, textvariable=var, width=20).grid(row=i, column=1, padx=5, pady=5)

# Calculate button
Button(Trapezsolve, text="Calculate", command=calculate).grid(row=len(inputs)+1, column=0, columnspan=2, pady=15)

# Result label
result_label = Label(Trapezsolve, text="", font=("Arial", 14))
result_label.grid(row=len(inputs)+2, column=0, columnspan=2, pady=10)


# Hvis den første side
show_frame(page1)




window.mainloop()


