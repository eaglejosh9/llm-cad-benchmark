OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_015.stl"

import cadquery as cq

# Define the dimensions of the cuboid
length = 10.0  # Length of the cuboid
width = 5.0    # Width of the cuboid
height = 3.0   # Height of the cuboid

# Create a rectangular prism (cuboid)
result = cq.Workplane("XY").box(length, width, height)

# The 'result' variable now holds the constructed cuboid

cq.exporters.export(result, OUTPUT_STL)
