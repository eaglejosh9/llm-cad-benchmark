OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_016/output.stl"

import cadquery as cq

# Define dimensions
base_length = 10
base_width = 5
base_height = 2
cylinder_radius = 2.5
cylinder_height = base_height

# Create the rectangular prism base
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Create the half-cylinder on top
half_cylinder = (
    cq.Workplane("XY")
    .circle(cylinder_radius)
    .extrude(cylinder_height / 2)
    .translate((0, 0, base_height))
)

# Combine the base and the half-cylinder
result = base.union(half_cylinder)

cq.exporters.export(result, OUTPUT_STL)
