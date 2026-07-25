OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_075/output.stl"

import cadquery as cq
import numpy as np

# Define the airfoil shape using NACA 0012 parameters
def naca_0012(t, c):
    x = [i * c / 100 for i in range(0, 101)]
    y_upper = []
    y_lower = []

    for xi in x:
        if xi <= c / 2:
            theta = 0.5 * (29.348 * (xi / c) ** 0.5 - 1.26 * (xi / c) + 3.2 * (xi / c) ** 2)
        else:
            theta = 0.5 * (1.015 * ((c - xi) / c) ** 0.5 - 0.14 * ((c - xi) / c) + 2.7 * ((c - xi) / c) ** 2)

        yc = t / 0.2 * (0.2969 * (xi / c) ** 0.5 - 0.1260 * (xi / c) - 0.3516 * (xi / c) ** 2 + 0.2843 * (xi / c) ** 3 - 0.1015 * (xi / c) ** 4)
        yt = t / 0.2 * (0.0580 * (xi / c) ** 0.5 - 0.0972 * (xi / c))

        xu = xi + yt * np.cos(theta * np.pi / 180)
        xl = xi - yt * np.cos(theta * np.pi / 180)
        yu = yc + yt * np.sin(theta * np.pi / 180)
        yl = yc - yt * np.sin(theta * np.pi / 180)

        y_upper.append(yu)
        y_lower.append(yl)

    points_upper = [(x[i], y_upper[i]) for i in range(len(x))]
    points_lower = [(x[i], y_lower[i]) for i in range(len(x) - 1, -1, -1)]

    return points_upper + points_lower

# Parameters
t = 0.12  # Maximum thickness as a fraction of chord length
c = 1.0   # Chord length

# Create the airfoil shape
points = naca_0012(t, c)
airfoil_shape = cq.Workplane("XY").polyline(points).close().extrude(1)

result = airfoil_shape

cq.exporters.export(result, OUTPUT_STL)
