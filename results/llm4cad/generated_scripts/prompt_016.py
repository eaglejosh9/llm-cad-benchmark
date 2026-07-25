OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_016.stl"

import cadquery as cq

# Define dimensions
base_length = 100
base_width = 50
base_height = 20
half_cylinder_radius = 15
half_cylinder_height = base_height

# Create the rectangular prism base
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Create the half-cylinder on top of the base
half_cylinder = (
    cq.Workplane("XY")
    .circle(half_cylinder_radius)
    .extrude(half_cylinder_height / 2)  # Extrude only half the height to make it a half-cylinder
    .translate((0, 0, base_height))  # Position the half-cylinder on top of the base
)

# Combine the base and the half-cylinder
result = base.union(half_cylinder)

cq.exporters.export(result, OUTPUT_STL)
