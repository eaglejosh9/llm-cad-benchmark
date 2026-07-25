OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_048.stl"

import cadquery as cq

# Define dimensions
pillar_radius = 10
pillar_height = 100
cross_width = 20
cross_height = 5

# Create the pillar
pillar = cq.Workplane("XY").circle(pillar_radius).extrude(pillar_height)

# Create the cross pieces
cross_x = (
    cq.Workplane("YZ")
    .rect(cross_width, cross_height)
    .translate((0, -pillar_height / 2, 0))
    .rotate((0, 0, 0), (1, 0, 0), 90)
    .extrude(2 * pillar_radius)  # Extrude to make it a solid
)

cross_y = (
    cq.Workplane("XZ")
    .rect(cross_width, cross_height)
    .translate((-pillar_radius, 0, -pillar_height / 2))
    .rotate((0, 0, 0), (0, 1, 0), 90)
    .extrude(2 * pillar_radius)  # Extrude to make it a solid
)

# Combine the pillar and the cross
result = pillar.union(cross_x).union(cross_y)

cq.exporters.export(result, OUTPUT_STL)
