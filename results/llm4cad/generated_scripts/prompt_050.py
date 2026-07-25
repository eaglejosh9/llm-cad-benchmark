OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_050.stl"

import cadquery as cq

# Define parameters for the rings
inner_diameter = 20
outer_diameter = 40
heights = [5, 10, 15]  # Heights of each ring

# Create a list to hold all the rings
rings_list = []

# Loop through each height and create a ring
for i, height in enumerate(heights):
    # Calculate the position for stacking
    z_position = sum(heights[:i])
    
    # Create a single ring using a cylinder with a hole
    ring = (
        cq.Workplane("XY")
        .circle(outer_diameter / 2)
        .extrude(height)
        .faces(">Z")
        .circle(inner_diameter / 2)
        .cutThruAll()
        .translate((0, 0, z_position))
    )
    
    # Convert the Workplane to a solid and add it to the list
    rings_list.append(ring.val())

# Combine all rings into a single compound object
result = cq.Compound.makeCompound(rings_list)

# The export will be handled externally via: 

cq.exporters.export(result, OUTPUT_STL)
