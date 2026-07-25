OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_044.stl"

import cadquery as cq

# Define dimensions for the letter T
height = 50
width = 10
thickness = 5

# Create the vertical part of the T
vertical_part = (
    cq.Workplane("XY")
    .box(width, height, thickness)
)

# Create the horizontal part of the T
horizontal_part = (
    cq.Workplane("XY")
    .moveTo(-width / 2, height / 2)
    .box(height, width, thickness)
)

# Combine both parts to form the letter T
result = vertical_part.union(horizontal_part)

# The result is now ready for export as an STL file

cq.exporters.export(result, OUTPUT_STL)
