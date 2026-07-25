OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_040/output.stl"

import cadquery as cq

# Create the body of the whistle
body = (
    cq.Workplane("XY")
    .box(20, 10, 5)
    .edges("|Z")
    .fillet(2)
)

# Create the top part with a hole for sound to escape
top_part = (
    cq.Workplane("XY", origin=(0, 0, 5))
    .circle(4)
    .extrude(1)
    .faces(">Z")
    .hole(3)
)

# Combine the body and the top part
result = body.union(top_part)

cq.exporters.export(result, OUTPUT_STL)
