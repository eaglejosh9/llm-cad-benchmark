OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_018.stl"

import cadquery as cq

# Dimensions for the larger rectangular prism
length_large = 100
width_large = 50
height_large = 30

# Dimensions for the smaller rectangular prism
length_small = 20
width_small = 10
height_small = 5

# Create the larger rectangular prism
large_prism = cq.Workplane("XY").box(length_large, width_large, height_large)

# Calculate the position to place the smaller prism in the middle of the right side
x_position = length_large - (length_small / 2)
y_position = width_large / 2
z_position = height_large / 2

# Create the smaller rectangular prism and move it to the calculated position
small_prism = cq.Workplane("XY").box(length_small, width_small, height_small).translate((x_position, y_position, z_position))

# Combine the two prisms by cutting out the small one from the large one
result = large_prism.cut(small_prism)

# The result is now ready to be exported as an STL file using 

cq.exporters.export(result, OUTPUT_STL)
