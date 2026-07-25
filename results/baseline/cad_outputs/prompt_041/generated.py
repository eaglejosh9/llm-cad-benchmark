OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_041/output.stl"

import cadquery as cq

# Create a base concrete block
concrete_block = cq.Workplane("XY").box(100, 50, 20)

# Define the size and position of the holes
hole_diameter = 4
holes_positions = [
    (10, 10),
    (30, 10),
    (50, 10),
    (70, 10),
    (90, 10),
    (10, 30),
    (30, 30),
    (50, 30),
    (70, 30),
    (90, 30)
]

# Create holes in the concrete block
for x, y in holes_positions:
    concrete_block = concrete_block.faces(">Z").workplane().center(x, y).hole(hole_diameter)

# Assign the final object to 'result'
result = concrete_block

cq.exporters.export(result, OUTPUT_STL)
