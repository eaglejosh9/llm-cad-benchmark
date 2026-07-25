OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_071.stl"

import cadquery as cq

# Define the diameter and height of the cylinder
diameter = 1.26e-3  # in meters
height = 0.1  # in meters (example height)

# Create the cylinder
result = (
    cq.Workplane("XY")
    .circle(diameter / 2)
    .extrude(height)
)

# The result is now a CadQuery object representing the cylinder

cq.exporters.export(result, OUTPUT_STL)
