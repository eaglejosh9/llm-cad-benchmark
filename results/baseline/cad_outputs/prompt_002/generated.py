OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_002/output.stl"

import cadquery as cq

# Define dimensions
block_length = 100
block_width = 50
block_height = 30
semicyl_radius = 10

# Create the rectangular block
block = cq.Workplane("XY").box(block_length, block_width, block_height)

# Create a semicylinder for the cutout
semicylinder = (
    cq.Workplane("YZ")
    .circle(semicyl_radius)
    .extrude(block_length / 2)
    .rotate((0, 0, 0), (1, 0, 0), 90)
)

# Position the semicylinder at the center of the block
semicylinder = semicylinder.translate((block_length / 4, 0, -block_height / 2))

# Cut the semicylinder from the block to form the U-shaped channel
result = block.cut(semicylinder)

cq.exporters.export(result, OUTPUT_STL)
