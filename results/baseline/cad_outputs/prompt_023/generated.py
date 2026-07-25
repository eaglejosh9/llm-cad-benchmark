OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_023/output.stl"

import cadquery as cq

# Define dimensions
block_size = 50
gear_cutout_radius = 10
gear_teeth_count = 20
gear_tooth_height = 3
c_extrusion_width = 5
c_extrusion_depth = 10
base_diameter = 40
protrusion_radius = 8

# Create the square block with a gear-like cutout
block = cq.Workplane("XY").box(block_size, block_size, block_size)
gear_cutout = (
    cq.Workplane("XY")
    .circle(gear_cutout_radius)
    .workplane(offset=-gear_tooth_height / 2)
    .gear(gear_teeth_count, gear_cutout_radius * 2, gear_tooth_height)
    .cutThruAll()
)
block = block.cut(gear_cutout)

# Create C-shaped extrusions on the sides
c_extrusion = (
    cq.Workplane("XY")
    .rect(c_extrusion_width, block_size)
    .extrude(c_extrusion_depth)
    .faces(">Z")
    .fillet(2)
    .faces("<Z")
    .fillet(2)
)

# Add C-shaped extrusions to the sides of the block
block = (
    block.union(
        c_extrusion.rotate((0, 0, 0), (0, 1, 0), 90).translate((block_size / 2, 0, 0))
    )
    .union(
        c_extrusion.rotate((0, 0, 0), (0, 1, 0), -90).translate((-block_size / 2, 0, 0))
    )
    .union(c_extrusion.translate((0, block_size / 2, 0)))
    .union(c_extrusion.rotate((0, 0, 0), (0, 1, 0), 180).translate((0, -block_size / 2, 0)))
)

# Create the cylindrical base with a smaller concentric protrusion
base = (
    cq.Workplane("XY")
    .circle(base_diameter / 2)
    .extrude(-block_size / 2)
    .faces("<Z")
    .fillet(5)
)
protrusion = (
    cq.Workplane("XY")
    .circle(protrusion_radius)
    .extrude(block_size / 2 - protrusion_radius)
    .translate((0, 0, block_size / 2 - protrusion_radius))
)

# Combine the base and protrusion
base_with_protrusion = base.union(protrusion)

# Combine all parts into the final result
result = block.union(base_with_protrusion)

cq.exporters.export(result, OUTPUT_STL)
