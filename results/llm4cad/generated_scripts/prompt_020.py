OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_020.stl"

import cadquery as cq

# Define dimensions
length = 100
width = 50
height = 30
radius = 5

# Create a rectangular cuboid with rounded edges and corners
result = (
    cq.Workplane("XY")
    .box(length, width, height)
    .edges("|Z")
    .fillet(radius)
)

# The result is now ready to be exported as an STL file using the external export function.

cq.exporters.export(result, OUTPUT_STL)
