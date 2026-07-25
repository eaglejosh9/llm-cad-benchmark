OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_018/output.stl"

import cadquery as cq

# Define the dimensions of the larger rectangular prism
large_length = 100
large_width = 50
large_height = 30

# Define the dimensions of the smaller rectangular prism
small_length = 20
small_width = 10
small_height = 25

# Create the larger rectangular prism
large_prism = cq.Workplane("XY").box(large_length, large_width, large_height)

# Create the smaller rectangular prism and position it on the right side of the larger one
small_prism = (
    cq.Workplane("XY")
    .box(small_length, small_width, small_height)
    .translate((large_length / 2 + small_length / 2, 0, large_height / 2 - small_height / 2))
)

# Combine the two prisms
result = large_prism.union(small_prism)

cq.exporters.export(result, OUTPUT_STL)
