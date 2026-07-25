OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_006/output.stl"

import cadquery as cq

# Define dimensions
cylinder_radius = 10
cylinder_height = 50
square_hole_size = 8

# Create the cylinder
cylinder = cq.Workplane("XY").circle(cylinder_radius).extrude(cylinder_height)

# Create the square hole
square_hole = cq.Workplane("XY").rect(square_hole_size, square_hole_size).cutBlind(-cylinder_height)

# Combine the cylinder and the square hole
result = cylinder.cut(square_hole)

cq.exporters.export(result, OUTPUT_STL)
