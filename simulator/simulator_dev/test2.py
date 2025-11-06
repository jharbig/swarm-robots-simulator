import tkinter as tk
import math


def draw_graph(canvas, width, height):
    # Set up graph parameters
    graph_width = width - 40
    graph_height = height - 40
    origin_x = 20
    origin_y = height // 2

    # Draw axes
    canvas.create_line(origin_x, 20, origin_x, height - 20, arrow=tk.LAST)
    canvas.create_line(20, origin_y, width - 20, origin_y, arrow=tk.LAST)

    # Draw sine wave
    step = 0.1
    scale = 50  # Scale for the sine wave amplitude
    prev_x = origin_x
    prev_y = origin_y

    for x in range(0, graph_width):
        angle = x * step
        y = math.sin(angle)
        canvas_x = origin_x + x
        canvas_y = origin_y - int(y * scale)

        # Draw line segment
        canvas.create_line(prev_x, prev_y, canvas_x, canvas_y, fill="blue")

        prev_x = canvas_x
        prev_y = canvas_y


# Set up Tkinter window
root = tk.Tk()
root.title("Sine Wave Plot")

width = 600
height = 400
canvas = tk.Canvas(root, width=width, height=height, bg='white')
canvas.pack()

# Draw the graph
draw_graph(canvas, width, height)

# Run the Tkinter event loop
root.mainloop()
