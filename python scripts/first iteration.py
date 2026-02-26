from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import math
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

window = Tk()
window.title('Approxy')
window.geometry('1280x960')

# --- Frame switching function ---
def show_frame(frame):
    frame.tkraise()

# --- Next page button ---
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

# --- Main container ---
container = Frame(window)
container.pack(fill=BOTH, expand=True)

# --- Page 1 (Welcome page) ---
page1 = Frame(container)
page1.place(relx=0, rely=0, relwidth=1, relheight=1)

page1_center = Frame(page1)
page1_center.pack(expand=True)

label1 = Label(page1_center,
               text="Welcome to APProxy!\nPlease choose your education level below:",
               font=("Arial Bold", 20))
label1.pack(pady=10)

listbox = Listbox(page1_center,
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

btn1 = Button(page1_center, text="Accept", command=next_page)
btn1.pack(pady=10)

# --- Tooltip setup ---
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
    descriptions = {
        "High school": "Beginner-friendly academic resources.",
        "Undergraduate": "Advanced university-level tools.",
        "Graduate or PHD": "Specialised tools for research."
    }
    tooltip_label.config(text=descriptions.get(text, ""))
    x = event.x_root + 10
    y = event.y_root + 10
    tooltip.geometry(f"+{x}+{y}")
    tooltip.deiconify()

def hide_tooltip(event):
    tooltip.withdraw()

listbox.bind("<Motion>", show_tooltip)
listbox.bind("<Leave>", hide_tooltip)

# --- High School Page ---
highschool_page = Frame(container)
highschool_page.place(relx=0, rely=0, relwidth=1, relheight=1)

hs_center = Frame(highschool_page)
hs_center.pack(expand=True)

image = Image.open("integral.png").resize((325,250))
photo = ImageTk.PhotoImage(image)
button = Button(hs_center, image=photo, height=250, width=325,
                command=lambda: show_frame(Integration))
button.pack(pady=20)
button.image = photo

Button(hs_center, text="Back", command=lambda: show_frame(page1)).pack(pady=10)

# --- Undergraduate Page ---
undergraduate_page = Frame(container)
undergraduate_page.place(relx=0, rely=0, relwidth=1, relheight=1)

ug_center = Frame(undergraduate_page)
ug_center.pack(expand=True)

Label(ug_center, text="Undergraduate Section", font=("Arial Bold", 24)).pack(pady=20)
Button(ug_center, text="Back", command=lambda: show_frame(page1)).pack(pady=10)

# --- Integration Page ---
Integration = Frame(container)
Integration.place(relx=0, rely=0, relwidth=1, relheight=1)

int_center = Frame(Integration)
int_center.pack(expand=True)

img1 = Image.open("trapez metode.png").resize((325,250))
photo1 = ImageTk.PhotoImage(img1)
Button(int_center, image=photo1, height=250, width=325,
       command=lambda: show_frame(Trapezsolve)).pack(pady=20)
Button(int_center, text="Back", command=lambda: show_frame(highschool_page)).pack(pady=10)
photo1.image = img1

# --- Trapezoid Solve Page ---
Trapezsolve = Frame(container)
Trapezsolve.place(relx=0, rely=0, relwidth=1, relheight=1)

ts_center = Frame(Trapezsolve)
ts_center.pack(expand=True)

Label(ts_center, text = "Trapezoidal Rule", font=("Arial Bold", 24)).pack(pady=10)

plot_frame = Frame(ts_center)
plot_frame.pack(pady=10)

dx_var = StringVar()
a_var = StringVar()
b_var = StringVar()
tol_var = StringVar()
func_var = StringVar()

inputs = [("Step size:", dx_var),
          ("Lower bound a:", a_var),
          ("Upper bound b:", b_var),
          ("Tolerance:", tol_var),
          ("Function f(x):", func_var)]

for label_text, var in inputs:
    Label(ts_center, text=label_text).pack(pady=2)
    Entry(ts_center, textvariable=var, width=20).pack(pady=2)

result_label = Label(ts_center, text="", font=("Arial", 14))
result_label.pack(pady=10)

def calculate():
    try:
        dx_val = float(dx_var.get())
        a_val = float(a_var.get())
        b_val = float(b_var.get())
        tol_val = float(tol_var.get())  # optional

        expr = func_var.get()
        f = lambda x: eval(expr, {"x": x, **vars(math), "__builtins__": {}})

        x_values = []
        current = a_val
        while current <= b_val:
            x_values.append(current)
            current += dx_val

        y_values = [f(x) for x in x_values]

        approx = sum((y_values[i]+y_values[i+1])/2*dx_val for i in range(len(y_values)-1))
        result_label.config(text=f"Approximation: {approx:.6f}")

        # Clear previous plot
        for widget in plot_frame.winfo_children():
            widget.destroy()

        xlist = list(np.linspace(a_val, b_val, 30000))
        ylist=[]
        for i in range(len(xlist)):
            ylist.append(f(xlist[i]))

        fig, ax = plt.subplots(figsize=(5,3))
        ax.plot(x_values, y_values, marker='o', label='Approximation')
        ax.plot(xlist,ylist, label='Function')
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_title("Function plot")
        ax.grid(True)
        ax.legend()

        canvas = FigureCanvasTkAgg(fig, master=plot_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, pady=5)
    except Exception as e:
        result_label.config(text=f"Error: {e}")

Button(ts_center, text="Calculate", command=calculate).pack(pady=10)
Button(ts_center, text="Back", command=lambda: show_frame(Integration)).pack(pady=5)

# --- Show the first page ---
show_frame(page1)
window.mainloop()


