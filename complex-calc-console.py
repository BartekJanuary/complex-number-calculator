import math
import tkinter as tk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from matplotlib.patches import Arc


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("you must be messing with me, stop it.")
    return a / b


OPERATIONS = {"+": add, "-": subtract, "*": multiply, "/": divide}


def parse_number(text):
    return complex(text.replace(" ", "").replace("i", "j"))


def format_number(z):
    real = round(z.real, 6)
    imag = round(z.imag, 6)
    sign = "+" if imag >= 0 else "-"
    return f"{real} {sign} {abs(imag)}i"


def draw_plot(points):
    axes.clear()

    extent = max(max(abs(z.real), abs(z.imag)) for _, z, _ in points)
    limit = max(1, extent) * 1.3

    axes.axhline(0, color="black", linewidth=1)
    axes.axvline(0, color="black", linewidth=1)
    axes.grid(True, linestyle=":", alpha=0.6)
    ## rysowanie lini czerwonej zielonej niebieskiej i danych do nich
    for index, (name, z, color) in enumerate(points):
        axes.annotate("", xy=(z.real, z.imag), xytext=(0, 0),
                      arrowprops=dict(arrowstyle="->", color=color, linewidth=2))
        axes.plot(z.real, z.imag, "o", color=color, label=f"{name} = {format_number(z)}")
        axes.plot([0, z.real], [0, 0], "--", color=color, linewidth=1, alpha=0.7)
        axes.plot([z.real, z.real], [0, z.imag], "--", color=color, linewidth=1, alpha=0.7)

        modulus = abs(z)
        angle = math.degrees(math.atan2(z.imag, z.real))

        axes.text(z.real / 2, z.imag / 2, f"|{name}| = {modulus:.2f}", color=color, fontsize=8,
                  ha="center", va="bottom", rotation=angle, rotation_mode="anchor")

        if modulus > 0 and angle != 0:
            arc_radius = min(modulus * 0.75, limit * (0.22 + index * 0.14))
            theta1, theta2 = (0, angle) if angle > 0 else (angle, 0)
            arc = Arc((0, 0), arc_radius * 2, arc_radius * 2, angle=0,
                      theta1=theta1, theta2=theta2, color=color, linewidth=2.2, zorder=4)
            axes.add_patch(arc)
            ## Kat liczenie radiana pi do czegos zrozumianego dla czlowieka
            mid_angle_rad = math.radians(angle / 2)
            label_radius = arc_radius + limit * 0.06
            axes.text(label_radius * math.cos(mid_angle_rad),
                      label_radius * math.sin(mid_angle_rad),
                      f"{angle:.1f}°", color=color, fontsize=9, fontweight="bold",
                      ha="center", va="center", zorder=5,
                      bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor=color, alpha=0.9))

    axes.set_xlim(-limit, limit)
    axes.set_ylim(-limit, limit)
    axes.set_aspect("equal")
    axes.set_xlabel("Re")
    axes.set_ylabel("Im")
    axes.set_title("Complex plane")
    axes.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=3, fontsize=8)
    canvas.draw()


def calculate(operator):
    try:
        a = parse_number(entry_a.get())
        b = parse_number(entry_b.get())
        result = OPERATIONS[operator](a, b)
    except ZeroDivisionError as error:
        result_var.set(str(error))
        return
    except ValueError:
        result_var.set("Invalid number. Use e.g. 3+4i, 2-i, 5, 7i")
        return

    modulus = math.hypot(result.real, result.imag)
    angle = math.degrees(math.atan2(result.imag, result.real))
    result_var.set(f"Result: {format_number(result)}")
    details_var.set(f"|z| = {modulus:.4f} arg = {angle:.2f}°")

    draw_plot([("z1", a, "royalblue"), ("z2", b, "green"), ("result", result, "red")])


root = tk.Tk()
root.title("Complex number calculator")
root.resizable(False, False)

frame = tk.Frame(root, padx=10, pady=10)
frame.pack()

tk.Label(frame, text="First number (z1):").grid(row=0, column=0, sticky="w")
entry_a = tk.Entry(frame, width=20, font=("Arial", 12))
entry_a.grid(row=0, column=1, pady=2)
entry_a.insert(0, "3+4i")

tk.Label(frame, text="Second number (z2):").grid(row=1, column=0, sticky="w")
entry_b = tk.Entry(frame, width=20, font=("Arial", 12))
entry_b.grid(row=1, column=1, pady=2)
entry_b.insert(0, "2-i")

buttons = tk.Frame(frame)
buttons.grid(row=2, column=0, columnspan=2, pady=8)
for op in OPERATIONS:
    tk.Button(buttons, text=op, width=5, font=("Arial", 12),
              command=lambda o=op: calculate(o)).pack(side="left", padx=3)

result_var = tk.StringVar(value="Result:")
details_var = tk.StringVar()
tk.Label(frame, textvariable=result_var, font=("Arial", 13, "bold")).grid(row=3, column=0, columnspan=2)
tk.Label(frame, textvariable=details_var).grid(row=4, column=0, columnspan=2)

window_rgb = root.winfo_rgb(frame.cget("bg"))
window_color = "#%02x%02x%02x" % tuple(c // 256 for c in window_rgb)

figure = Figure(figsize=(5, 5.5), dpi=100, layout="constrained", facecolor=window_color)
axes = figure.add_subplot(111)
canvas = FigureCanvasTkAgg(figure, master=frame)
canvas.get_tk_widget().grid(row=5, column=0, columnspan=2, pady=8)
draw_plot([("z1", 0j, "royalblue")])

root.mainloop()
