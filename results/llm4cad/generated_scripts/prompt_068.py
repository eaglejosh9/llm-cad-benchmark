OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_068.stl"

import cadquery as cq

# Define parameters
diameter = 10  # Diameter of the cylinder in mm
height = 50    # Height of the cylinder in mm

# Create the cylinder
result = (
    cq.Workplane("XY")
    .circle(diameter / 2)
    .extrude(height)
)

# The result is assigned to the variable 'result' as required

cq.exporters.export(result, OUTPUT_STL)
