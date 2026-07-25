OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_038/output.stl"

import cadquery as cq

# Create a circular object (cylinder)
radius = 10.0
height = 20.0

result = cq.Workplane("XY").circle(radius).extrude(height)

cq.exporters.export(result, OUTPUT_STL)
