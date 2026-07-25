OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_011/output.stl"

import cadquery as cq

# Define dimensions
base_length = 10.0
base_height = 5.0
height = 20.0
wall_thickness = 1.0

# Create the base triangle
triangle_base = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(base_length / 2, base_height)
    .lineTo(-base_length / 2, base_height)
    .close()
)

# Extrude to create the prism
prism = triangle_base.extrude(height)

# Create the hollow part by offsetting and subtracting
hollow_prism = (
    prism
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .offset2D(-wall_thickness)
    .extrude(height - 2 * wall_thickness, both=True)  # Use both=True to extrude from both sides
)

# Subtract the hollow part from the original prism
result = prism.cut(hollow_prism)

cq.exporters.export(result, OUTPUT_STL)
