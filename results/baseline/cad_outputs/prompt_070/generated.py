OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_070/output.stl"

import cadquery as cq

# Define the dimensions of the cylinder
diameter = 10  # in millimeters
height = 50    # in millimeters

# Create a cylinder
result = cq.Workplane("XY").cylinder(height, diameter / 2)

cq.exporters.export(result, OUTPUT_STL)
