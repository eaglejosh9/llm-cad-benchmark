OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_004.stl"

import cadquery as cq

# Define the size of the square and hexagon
size = 20  # This is the side length of the square and the distance between opposite sides of the hexagon

# Create a square
square = cq.Workplane("XY").box(size, size, 1)

# Create a hexagon centered at the origin with the same width as the square
hexagon = (
    cq.Workplane("XY")
    .polygon(6, size)
    .extrude(1)
)

# Subtract the hexagon from the square to create the desired shape
result = square.cut(hexagon)

# The result is now a 3D object that can be exported as an STL file

cq.exporters.export(result, OUTPUT_STL)
