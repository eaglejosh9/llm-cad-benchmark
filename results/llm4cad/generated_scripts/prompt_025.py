OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_025.stl"

import cadquery as cq

# Define dimensions
block_length = 100
block_width = 50
block_height = 20

cutout_length = 40
cutout_width = 20
cutout_depth = 10

tube_radius = 3
tube_height = block_height
num_tubes = 4
tube_spacing = (block_width - 2 * tube_radius) / (num_tubes + 1)

cross_width = 5
cross_height = 15

# Create the main rectangular block
result = cq.Workplane("XY").box(block_length, block_width, block_height)

# Cut out opposite rectangular cutouts
cutout_offset = (block_length - cutout_length) / 2
result = result.cut(
    cq.Workplane("XY")
    .rect(cutout_length, cutout_width)
    .extrude(-cutout_depth)
    .translate((cutout_offset, 0, block_height))
)

# Add four cylindrical tubes on one side
for i in range(num_tubes):
    tube_position = (block_length - tube_radius, tube_spacing * (i + 1), block_height / 2)
    result = result.union(
        cq.Workplane("XY")
        .circle(tube_radius)
        .extrude(tube_height)
        .translate(tube_position)
    )

# Add a cross-shaped object between the tube sets
cross_offset = (block_length - cross_width) / 2
result = result.union(
    cq.Workplane("XY")
    .rect(cross_width, block_width)
    .extrude(cross_height)
    .translate((cross_offset, 0, block_height + cross_height / 2))
)

# The final object is now stored in the 'result' variable

cq.exporters.export(result, OUTPUT_STL)
