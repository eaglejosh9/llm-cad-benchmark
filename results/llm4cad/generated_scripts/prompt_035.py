OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_035.stl"

import cadquery as cq
import numpy as np

# Define parameters
coil_diameter = 40.0  # mm
pitch = 6.0            # mm
free_length = 53.0     # mm
wire_radius = 1.61     # mm

# Calculate the number of coils
num_coils = free_length / pitch

# Number of points to define the helix
num_points = 100

# Create a list of points for the helix
points = []
for i in range(num_points):
    t = i * (2 * np.pi) / num_points
    x = coil_diameter / 2 * np.cos(t)
    y = coil_diameter / 2 * np.sin(t)
    z = i * pitch / num_points * free_length
    points.append((x, y, z))

# Create a spline path from the points
helix_path = cq.Workplane("XY").spline(points)

# Create the wire along the helix path using sweep
wire_profile = cq.Workplane("XY").circle(wire_radius)
result = wire_profile.sweep(helix_path)

# The result is now a spring object

cq.exporters.export(result, OUTPUT_STL)
