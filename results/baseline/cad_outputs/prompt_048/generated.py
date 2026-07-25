OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_048/output.stl"

import cadquery as cq

# Create the base cylinder for the pillar
pillar = cq.Workplane("XY").cylinder(10, 50)

# Create the cross shape
cross_width = 2
cross_height = 40
cross = (
    cq.Workplane("YZ")
    .rect(cross_width, cross_height)
    .extrude(10)
    .union(
        cq.Workplane("XZ")
        .rect(cross_height, cross_width)
        .extrude(10)
    )
)

# Position the cross on top of the pillar
cross = cross.translate((0, 0, 25))

# Combine the pillar and the cross
result = pillar.union(cross)

cq.exporters.export(result, OUTPUT_STL)
