OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_047/output.stl"

import cadquery as cq

# Create a solid box
box = cq.Workplane("XY").box(50, 50, 20)

# Create a hole in the center of the box
hole = cq.Workplane("XY", origin=(25, 25, 10)).circle(10).extrude(-20)

# Subtract the hole from the box
result = box.cut(hole)

cq.exporters.export(result, OUTPUT_STL)
