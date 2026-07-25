OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_053.stl"

import cadquery as cq

# Define the radius and height of the cylinder
radius = 5.0
height = 4 / 3.141592653589793  # Calculated height

# Create the cylinder
result = cq.Workplane("XY").cylinder(height, radius)

cq.exporters.export(result, OUTPUT_STL)
