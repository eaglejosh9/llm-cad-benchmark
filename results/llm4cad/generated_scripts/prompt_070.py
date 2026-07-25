OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_070.stl"

import cadquery as cq

# Define the dimensions of the cylinder
diameter = 50  # Example diameter in millimeters
height = 200   # Example height in millimeters

# Create the cylinder using CadQuery
result = (
    cq.Workplane("XY")
    .circle(diameter / 2)
    .extrude(height)
)

# The result is now a solid cylinder that can be exported as an STL file.

cq.exporters.export(result, OUTPUT_STL)
