OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_023.stl"

import cadquery as cq

# Define dimensions
block_size = 50
gear_diameter = 20
gear_teeth = 16
gear_thickness = 8
c_extrusion_height = 10
base_diameter = 30
protrusion_radius = 5
protrusion_height = 10

# Create the square block with a gear-like cutout
block = cq.Workplane("XY").box(block_size, block_size, gear_thickness)

# Function to create a single tooth of the gear
def gear_tooth(teeth, module):
    angle = 360 / teeth
    tooth_height = module * 2.5
    tooth_width = module * 1.5
    tooth_depth = module * 0.5
    
    # Create a single tooth profile
    tooth_profile = cq.Workplane("XY").moveTo(0, -tooth_height / 2).lineTo(tooth_width / 2, tooth_height / 2).lineTo(tooth_width, 0).lineTo(tooth_width / 2, -tooth_height / 2).close()
    
    # Extrude the tooth profile
    tooth = tooth_profile.extrude(gear_thickness)
    
    return tooth

# Create a gear by rotating teeth around the center
module = gear_diameter / gear_teeth
gear = cq.Workplane("XY").circle(gear_diameter / 2).workplane(offset=gear_thickness / 2)
for i in range(gear_teeth):
    angle = i * (360 / gear_teeth)
    tooth = gear_tooth(gear_teeth, module).rotate((0, 0, 0), (0, 0, 1), angle)
    gear = gear.union(tooth)

# Cut the gear from the block
cutout_block = block.cut(gear)

# Create C-shaped extrusions on the sides
c_extrusion = cq.Workplane("XY").rect(block_size, c_extrusion_height).extrude(c_extrusion_height)
c_extrusion_left = c_extrusion.translate((-block_size / 2 - c_extrusion_height / 2, 0, gear_thickness / 2))
c_extrusion_right = c_extrusion.translate((block_size / 2 + c_extrusion_height / 2, 0, gear_thickness / 2))

# Create the cylindrical base with a smaller concentric protrusion
base = cq.Workplane("XY").circle(base_diameter / 2).extrude(protrusion_height)
protrusion = cq.Workplane("XY").circle(protrusion_radius).extrude(protrusion_height + gear_thickness)
base_with_protrusion = base.cut(protrusion)

# Combine all parts
result = cutout_block.union(c_extrusion_left).union(c_extrusion_right).union(base_with_protrusion.translate((0, 0, -protrusion_height)))

cq.exporters.export(result, OUTPUT_STL)
