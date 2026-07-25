OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_054.stl"

import cadquery as cq

# Calculate the length (and width) of the base
h = 10000  # height in mm
surface_area = 40  # surface area in mm^2

# Solving the quadratic equation l^2 + 2lh - A/2 = 0
a = 1
b = 2 * h
c = -surface_area / 2

discriminant = b**2 - 4*a*c
l = (-b + discriminant**0.5) / (2*a)

# Create the cuboid
result = cq.Workplane("XY").box(l, l, h)

cq.exporters.export(result, OUTPUT_STL)
