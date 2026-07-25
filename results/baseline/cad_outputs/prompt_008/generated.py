OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_008/output.stl"

import cadquery as cq

# Define the dimensions of the trapezoid prism
length = 10.0
height = 5.0
top_width = 4.0
bottom_width = 6.0
thickness = 2.0

# Create a trapezoidal face
trapezoid_face = (
    cq.Workplane("XY")
    .rect(bottom_width, thickness)
    .translate((0, 0, -height / 2))
    .lineTo(top_width / 2, height / 2)
    .lineTo(-top_width / 2, height / 2)
    .close()
)

# Extrude the trapezoidal face to create the prism
result = trapezoid_face.extrude(length)

cq.exporters.export(result, OUTPUT_STL)
