OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_077/output.stl"

import cadquery as cq
import numpy as np

# Define the airfoil parameters
naca_series = "0012"  # NACA 0012 airfoil
chord_length = 1.0
num_points = 100

# Generate the NACA 4-digit series airfoil points
def naca4_airfoil(naca_series, chord_length, num_points):
    m = int(naca_series[0]) / 100.0
    p = int(naca_series[1]) / 10.0
    t = int(naca_series[2:4]) / 100.0

    x = [i * chord_length / (num_points - 1) for i in range(num_points)]
    y_upper = []
    y_lower = []

    for xi in x:
        if xi <= p * chord_length:
            yt = t * (0.2969 * (xi / chord_length)**0.5 - 0.1260 * (xi / chord_length) -
                      0.3516 * (xi / chord_length)**2 + 0.2843 * (xi / chord_length)**3 - 0.1015 * (xi / chord_length)**4)
        else:
            yt = t * (0.2969 * (p**2) * (chord_length - xi) / (chord_length - p)**0.5 -
                      0.1260 * p * (chord_length - xi) / (chord_length - p) -
                      0.3516 * p**2 * (chord_length - xi)**2 / (chord_length - p)**2 +
                      0.2843 * p**3 * (chord_length - xi)**3 / (chord_length - p)**3 -
                      0.1015 * p**4 * (chord_length - xi)**4 / (chord_length - p)**4)

        yc = m * (2 * p * xi / chord_length - (xi / chord_length)**2) if xi <= p * chord_length else \
             m * (2 * p * (chord_length - xi) / chord_length - ((chord_length - xi) / chord_length)**2)
        theta = 0.10611 * yc**0.5

        xu = xi - yt * np.sin(theta)
        yu = yc + yt * np.cos(theta)

        xl = xi + yt * np.sin(theta)
        yl = yc - yt * np.cos(theta)

        y_upper.append(yu)
        y_lower.append(yl)

    return x, y_upper, y_lower

x, y_upper, y_lower = naca4_airfoil(naca_series, chord_length, num_points)

# Create the airfoil shape
result = cq.Workplane("XY").polyline([(xi, yi) for xi, yi in zip(x, y_upper)]).close() \
                           .polyline([(xi, yi) for xi, yi in zip(reversed(x), reversed(y_lower))]).close()

cq.exporters.export(result, OUTPUT_STL)
