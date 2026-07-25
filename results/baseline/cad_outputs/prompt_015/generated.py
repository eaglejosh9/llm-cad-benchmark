OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_015/output.stl"

import cadquery as cq

# Define the dimensions of the rectangular prism
length = 10.0
width = 5.0
height = 3.0

# Create a rectangular prism using CadQuery
result = cq.Workplane("XY").box(length, width, height)

cq.exporters.export(result, OUTPUT_STL)
