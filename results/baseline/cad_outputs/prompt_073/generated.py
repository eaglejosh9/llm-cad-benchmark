OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_073/output.stl"

import cadquery as cq

# Define the dimensions of the cylinder
diameter = 10  # mm
height = 50    # mm

# Create a cylinder
result = cq.Workplane("XY").circle(diameter / 2).extrude(height)

cq.exporters.export(result, OUTPUT_STL)
