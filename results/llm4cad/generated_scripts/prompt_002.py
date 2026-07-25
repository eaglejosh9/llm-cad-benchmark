OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_002.stl"

import cadquery as cq

# Define dimensions
block_length = 100
block_width = 50
block_height = 30
semicyl_radius = 10

# Create the rectangular block
result = cq.Workplane("XY").box(block_length, block_width, block_height)

# Create a semicylinder to cut out from the center of the block
semicylinder = (
    cq.Workplane("YZ")
    .circle(semicyl_radius)
    .extrude(block_length / 2)
    .rotate((0, 0, 0), (1, 0, 0), -90)  # Rotate to align with the block's orientation
)

# Position the semicylinder at the center of the block and perform the cut
result = result.cut(semicylinder.translate((block_length / 2, 0, block_height / 2)))

# The final object is now stored in 'result'

cq.exporters.export(result, OUTPUT_STL)
