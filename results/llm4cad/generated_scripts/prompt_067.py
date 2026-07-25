OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_067.stl"

import cadquery as cq

# Define the dimensions of the cylinder
diameter = 10  # in millimeters
height = 50    # in millimeters

# Create a cylinder
result = (
    cq.Workplane("XY")
    .circle(diameter / 2)
    .extrude(height)
)

# The result is now a cylindrical pillar

cq.exporters.export(result, OUTPUT_STL)
