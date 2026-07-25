OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_058.stl"

import cadquery as cq

# Define the dimensions of the cylinder
radius = 23.7  # in centimeters
height = 47.4  # in centimeters

# Create the cylinder
result = (
    cq.Workplane("XY")
    .circle(radius)
    .extrude(height)
)

# The result is now a CadQuery object representing the cylinder

cq.exporters.export(result, OUTPUT_STL)
