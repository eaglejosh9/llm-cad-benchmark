OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_033.stl"

import cadquery as cq

# Define the parameters for the helical coil spring
coil_diameter = 72  # mm
pitch = 6           # mm
free_length = 50    # mm

# Calculate the number of coils
num_coils = free_length / pitch

# Create a single coil profile (a circle)
coil_radius = coil_diameter / 2
coil_profile = cq.Workplane("XY").circle(coil_radius)

# Initialize an empty Workplane to build the spring
spring = cq.Workplane("XY")

# Add each coil to the spring
for i in range(int(num_coils)):
    # Calculate the angle for rotation
    angle = (360 * i) / num_coils
    
    # Create a single coil and translate it along the Z-axis
    single_coil = coil_profile.workplane(offset=0).circle(coil_radius).extrude(pitch)
    
    # Rotate the coil around the Z-axis and translate it along the Z-axis
    rotated_coil = single_coil.rotate((0, 0, 0), (0, 0, 1), angle).translate((0, 0, i * pitch))
    
    # Add the rotated coil to the spring
    spring = spring.union(rotated_coil)

# Assign the final object to the variable 'result'
result = spring

# The export will be handled externally via: 

cq.exporters.export(result, OUTPUT_STL)
