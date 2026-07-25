OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_008.stl"

import cadquery as cq

# Define dimensions
base_length = 10.0
top_length = 6.0
height = 8.0
thickness = 2.0

# Create the trapezoidal face
trapezoid_face = (
    cq.Workplane("XY")
    .moveTo(0, base_length / 2)
    .lineTo(height, top_length / 2)
    .lineTo(height, -top_length / 2)
    .lineTo(0, -base_length / 2)
    .close()
)

# Extrude the trapezoidal face to create a prism
result = trapezoid_face.extrude(-thickness)

# The result is now a trapezoid thin prism

cq.exporters.export(result, OUTPUT_STL)
