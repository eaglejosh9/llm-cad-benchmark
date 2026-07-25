OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_064.stl"

import cadquery as cq

# Define the size of the big box
big_box_size = 10.0

# Calculate the size of the small box (80% of the big box)
small_box_size = big_box_size * 0.8

# Create the big box
big_box = cq.Workplane("XY").box(big_box_size, big_box_size, big_box_size)

# Create the small box
small_box = cq.Workplane("XY").box(small_box_size, small_box_size, small_box_size)

# Assign the result to a variable named 'result'
result = small_box

# The export will be handled externally via: 

cq.exporters.export(result, OUTPUT_STL)
