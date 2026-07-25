OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_075.stl"

import cadquery as cq
import math

# Define the parameters for the airfoil
chord_length = 100  # Chord length of the airfoil
naca_series = "0012"  # NACA series (e.g., "0012")

def naca4digit(sections, chord_length):
    """Generate a NACA 4-digit airfoil profile."""
    y_upper = []
    y_lower = []
    
    for x_c in sections:
        t = float(naca_series[2:4]) / 100.0
        yc = (0.2969 * (x_c / chord_length) ** 0.5 - 0.1260 * (x_c / chord_length) -
              0.3516 * (x_c / chord_length) ** 2 + 0.2843 * (x_c / chord_length) ** 3 -
              0.1015 * (x_c / chord_length) ** 4)
        yt = t * (0.2969 * (x_c / chord_length) ** 0.5 - 0.1260 * (x_c / chord_length) -
                  0.3516 * (x_c / chord_length) ** 2 + 0.2843 * (x_c / chord_length) ** 3 -
                  0.1015 * (x_c / chord_length) ** 4)
        
        theta = 0.0
        if x_c != 0:
            theta = math.atan(2 * yc / x_c)
        
        xu = x_c - yt * math.sin(theta)
        xl = x_c + yt * math.sin(theta)
        yu = yc + yt * math.cos(theta)
        yl = yc - yt * math.cos(theta)
        
        y_upper.append((xu, yu))
        y_lower.append((xl, yl))
    
    return y_upper, y_lower

# Generate the airfoil profile
sections = [i for i in range(0, chord_length + 1)]
y_upper, y_lower = naca4digit(sections, chord_length)

# Create the airfoil shape using CadQuery
result = cq.Workplane("XY").polyline(y_upper).close().mirrorY().extrude(chord_length / 2)

cq.exporters.export(result, OUTPUT_STL)
