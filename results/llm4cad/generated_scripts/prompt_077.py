OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_077.stl"

import cadquery as cq
import numpy as np

def naca_0012(x):
    # NACA 0012 airfoil parameters
    t = 0.12  # Maximum thickness in percent of chord length
    c = 1.0   # Chord length (normalized to 1)
    
    # Calculate the thickness distribution
    yt = 5 * t * (0.2969 * (x / c)**0.5 - 0.1260 * (x / c) -
                  0.3516 * (x / c)**2 + 0.2843 * (x / c)**3 - 0.1015 * (x / c)**4)
    
    # Calculate the camber line and its derivative
    if x <= 0.5:
        yc = 0.2969 * ((x / c)**0.5) - 0.1260 * (x / c) - 0.3516 * (x / c)**2 + 0.2843 * (x / c)**3 - 0.1015 * (x / c)**4
        dyc_dx = 0.2969 * (0.5 / c**0.5) * (x / c)**(-0.5) - 0.1260 / c - 2 * 0.3516 * (x / c) + 3 * 0.2843 * (x / c)**2 - 4 * 0.1015 * (x / c)**3
    else:
        yc = 0.2969 * ((1 - x / c)**0.5) - 0.1260 * (1 - x / c) - 0.3516 * (1 - x / c)**2 + 0.2843 * (1 - x / c)**3 - 0.1015 * (1 - x / c)**4
        dyc_dx = -0.2969 * (0.5 / c**0.5) * (1 - x / c)**(-0.5) + 0.1260 / c + 2 * 0.3516 * (1 - x / c) - 3 * 0.2843 * (1 - x / c)**2 + 4 * 0.1015 * (1 - x / c)**3
    
    # Handle division by zero at x = 0
    if dyc_dx == 0:
        theta = 0
    else:
        theta = np.arctan(dyc_dx)
    
    # Calculate the upper and lower surfaces
    xu = x - yt * np.sin(theta)
    yu = yc + yt * np.cos(theta)
    xl = x + yt * np.sin(theta)
    yl = yc - yt * np.cos(theta)
    
    return (xu, yu), (xl, yl)

# Define the chord length and number of points
chord_length = 1.0
num_points = 50

# Generate the airfoil points
points_upper = [naca_0012(x)[0] for x in np.linspace(0, chord_length, num_points)]
points_lower = [naca_0012(x)[1] for x in np.linspace(chord_length, 0, num_points)]

# Combine the points to form a closed shape
airfoil_points = points_upper + points_lower

# Create the airfoil shape using CadQuery
result = cq.Workplane("XY").polyline(airfoil_points).close().extrude(1.0)

cq.exporters.export(result, OUTPUT_STL)
