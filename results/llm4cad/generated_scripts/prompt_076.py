OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_076.stl"

import cadquery as cq

def naca_0012(chord_length):
    # Define the parameters for the NACA 0012 airfoil
    x = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
    y_upper = [
        0.0,
        0.0060,
        0.0120,
        0.0175,
        0.0230,
        0.0280,
        0.0330,
        0.0375,
        0.0415,
        0.0450,
        0.0475
    ]
    y_lower = [
        0.0,
        -0.0060,
        -0.0120,
        -0.0175,
        -0.0230,
        -0.0280,
        -0.0330,
        -0.0375,
        -0.0415,
        -0.0450,
        -0.0475
    ]

    # Scale the coordinates by the chord length
    x = [xi * chord_length for xi in x]
    y_upper = [yi * chord_length for yi in y_upper]
    y_lower = [yi * chord_length for yi in y_lower]

    # Create the airfoil shape using CadQuery
    points_upper = [(x[i], y_upper[i]) for i in range(len(x))]
    points_lower = [(x[i], y_lower[i]) for i in range(len(x) - 1, -1, -1)]

    return cq.Workplane("XY").polyline(points_upper + points_lower).close()

# Define the parameters for the airfoil
chord_length = 10.0  # Chord length of the airfoil in mm
span_length = 50.0   # Span length of the wing in mm

# Create the airfoil shape
airfoil_shape = naca_0012(chord_length)

# Extrude the airfoil to create a wing-like structure
result = airfoil_shape.extrude(span_length)

# The result is now ready for export as an STL file

cq.exporters.export(result, OUTPUT_STL)
