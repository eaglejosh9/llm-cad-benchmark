OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_068/output.stl"

import cadquery as cq

# Define the dimensions of the cylinder pillar
diameter = 10  # Example diameter in mm
height = 50    # Example height in mm

# Create a cylinder pillar
result = cq.Workplane("XY").circle(diameter / 2).extrude(height)

cq.exporters.export(result, OUTPUT_STL)
