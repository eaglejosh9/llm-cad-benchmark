OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_049/output.stl"

import cadquery as cq

# Define dimensions for the concrete structure
length = 100
width = 50
height = 30

# Create a box to represent the concrete structure
result = cq.Workplane("front").box(length, width, height)

cq.exporters.export(result, OUTPUT_STL)
