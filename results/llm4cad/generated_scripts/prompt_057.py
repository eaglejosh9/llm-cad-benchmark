OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_057.stl"

import cadquery as cq

# Define the dimensions of the cylinder
radius = 0.126  # in meters
height = 0.252  # in meters

# Create the cylinder
result = (
    cq.Workplane("XY")
    .circle(radius)
    .extrude(height)
)

# The result is now a CadQuery object representing the cylinder

cq.exporters.export(result, OUTPUT_STL)
