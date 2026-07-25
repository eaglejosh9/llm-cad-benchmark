OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_025/output.stl"

import cadquery as cq

# Define dimensions
block_length = 100
block_width = 50
block_height = 30
cutout_length = 20
cutout_width = 10
tube_radius = 4
tube_height = block_height
cross_width = 8
cross_height = 8

# Create the main rectangular block
result = cq.Workplane("XY").box(block_length, block_width, block_height)

# Cut out opposite rectangular sections
result = result.cut(
    cq.Workplane("XY")
    .rect(cutout_length, cutout_width)
    .extrude(-block_height / 2)
    .translate((block_length / 2 - cutout_length / 2, block_width / 2 - cutout_width / 2, 0))
)

result = result.cut(
    cq.Workplane("XY")
    .rect(cutout_length, cutout_width)
    .extrude(-block_height / 2)
    .translate((-block_length / 2 + cutout_length / 2, block_width / 2 - cutout_width / 2, 0))
)

# Add four cylindrical tubes on one side
for i in range(4):
    result = result.union(
        cq.Workplane("XY")
        .circle(tube_radius)
        .extrude(tube_height)
        .translate((block_length / 2 - tube_radius * 2 - 5, block_width / 2 - tube_radius - i * (tube_radius * 2 + 3), 0))
    )

# Add a cross-shaped object between the tube sets
cross = (
    cq.Workplane("XY")
    .rect(cross_width, cross_height)
    .extrude(block_height / 2)
    .translate((block_length / 2 - cross_width / 2, block_width / 4, block_height / 4))
)

result = result.union(cross)

cq.exporters.export(result, OUTPUT_STL)
