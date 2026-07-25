OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_031.stl"

import cadquery as cq

# Define dimensions
block_length = 100
block_width = 50
block_height = 30
plate_thickness = 2
plate_spacing = 5
num_plates = 10

# Create the base block
base_block = cq.Workplane("XY").box(block_length, block_width, block_height)

# Create a single plate and then replicate it
single_plate = (
    cq.Workplane("YZ")
    .rect(block_width, plate_thickness)
    .extrude(-block_length / 2)  # Extend towards the negative X direction
)

# Position the plates along the X-axis
plates = []
for i in range(num_plates):
    offset = (i * (plate_spacing + plate_thickness)) - ((num_plates - 1) * (plate_spacing + plate_thickness)) / 2
    plates.append(single_plate.translate((offset, 0, block_height / 2)).val())

# Combine the base block and all plates into a single object
result = base_block.union(cq.Compound.makeCompound(plates))

cq.exporters.export(result, OUTPUT_STL)
