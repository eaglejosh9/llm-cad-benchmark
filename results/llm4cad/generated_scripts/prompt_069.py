OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_069.stl"

import cadquery as cq

# Define dimensions
diameter = 100  # Example diameter in mm
height = 500    # Example height in mm

# Create the cylinder
result = (
    cq.Workplane("XY")
    .circle(diameter / 2)
    .extrude(height)
)

# The result is now a solid cylinder that can be exported as an STL file.

cq.exporters.export(result, OUTPUT_STL)
