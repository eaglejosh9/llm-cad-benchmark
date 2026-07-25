OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_020/output.stl"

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

cq.exporters.export(result, OUTPUT_STL)
