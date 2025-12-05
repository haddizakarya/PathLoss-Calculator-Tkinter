import tkinter as tk
from tkinter import messagebox, filedialog
import math
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import csv

# Global variables to store last plot data
last_distances = []
last_PL = []
last_figure = None

def compute_path_loss():
    try:
        d = float(entry_distance.get())
        f = float(entry_frequency.get())

        if d <= 0 or f <= 0:
            raise ValueError

        pl = 20 * math.log10(d) + 20 * math.log10(f) + 32.44
        label_result.config(text=f"Path Loss: {pl:.2f} dB")

    except ValueError:
        messagebox.showerror("Error", "Please enter valid positive numbers.")

def plot_graph():
    global last_distances, last_PL, last_figure

    try:
        f = float(entry_frequency.get())
        if f <= 0:
            raise ValueError

        distances = [x / 10 for x in range(1, 501)]  # 0.1 km → 50 km
        PL = [20 * math.log10(d) + 20 * math.log10(f) + 32.44 for d in distances]

        last_distances = distances
        last_PL = PL

        fig, ax = plt.subplots(figsize=(5, 3))
        ax.plot(distances, PL)
        ax.set_xlabel("Distance (km)")
        ax.set_ylabel("Path Loss (dB)")
        ax.set_title("FSPL vs Distance")
        ax.grid(True)
        
        plt.tight_layout()

        last_figure = fig

        # Clear old graph
        for widget in frame_plot.winfo_children():
            widget.destroy()

        canvas = FigureCanvasTkAgg(fig, master=frame_plot)
        canvas.draw()
        canvas.get_tk_widget().pack()

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid frequency.")

def save_png():
    global last_figure

    if last_figure is None:
        messagebox.showerror("Error", "No graph to save. Please draw a graph first.")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG files", "*.png"), ("All Files", "*.*")]
    )

    if file_path:
        last_figure.savefig(file_path)
        messagebox.showinfo("Saved", "PNG file saved successfully!")

def save_csv():
    global last_distances, last_PL

    if not last_distances:
        messagebox.showerror("Error", "No graph data to save. Please draw a graph first.")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV files", "*.csv"), ("All Files", "*.*")]
    )

    if file_path:
        with open(file_path, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Distance (km)", "Path Loss (dB)"])

            for d, pl in zip(last_distances, last_PL):
                writer.writerow([d, pl])

        messagebox.showinfo("Saved", "CSV file saved successfully!")

# GUI
root = tk.Tk()
root.title("Path Loss Calculator - FSPL")
root.geometry("700x550")
root.resizable(False, False)

title = tk.Label(root, text="Free Space Path Loss Calculator", font=("Arial", 14, "bold"))
title.pack(pady=10)

# Distance input
frame_distance = tk.Frame(root)
frame_distance.pack(pady=5)
tk.Label(frame_distance, text="Distance d (km):", font=("Arial", 11)).pack(side=tk.LEFT)
entry_distance = tk.Entry(frame_distance, width=10)
entry_distance.pack(side=tk.LEFT, padx=10)

# Frequency input
frame_frequency = tk.Frame(root)
frame_frequency.pack(pady=5)
tk.Label(frame_frequency, text="Frequency f (MHz):", font=("Arial", 11)).pack(side=tk.LEFT)
entry_frequency = tk.Entry(frame_frequency, width=10)
entry_frequency.pack(side=tk.LEFT, padx=10)

# Buttons
frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

btn_compute = tk.Button(frame_buttons, text="Compute Path Loss", font=("Arial", 11, "bold"),
                        bg="#1e90ff", fg="white", command=compute_path_loss)
btn_compute.grid(row=0, column=0, padx=10)

btn_plot = tk.Button(frame_buttons, text="Show Graph", font=("Arial", 11, "bold"),
                     bg="#32cd32", fg="white", command=plot_graph)
btn_plot.grid(row=0, column=1, padx=10)

btn_save_png = tk.Button(frame_buttons, text="Save PNG", font=("Arial", 11, "bold"),
                         bg="#ff8c00", fg="white", command=save_png)
btn_save_png.grid(row=0, column=2, padx=10)

btn_save_csv = tk.Button(frame_buttons, text="Save CSV", font=("Arial", 11, "bold"),
                         bg="#8a2be2", fg="white", command=save_csv)
btn_save_csv.grid(row=0, column=3, padx=10)

# Result label
label_result = tk.Label(root, text="Path Loss: --- dB", font=("Arial", 12))
label_result.pack(pady=5)

# Plot area
frame_plot = tk.Frame(root, bd=2, relief=tk.SUNKEN, width=500, height=300)
frame_plot.pack(pady=10)

root.mainloop()
