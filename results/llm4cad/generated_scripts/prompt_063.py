OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_063.stl"

import cadquery as cq

# Define dimensions for the boxes
big_box_size = 10.0  # Length, Width, Height of the big box
small_box_size = 5.0  # Length, Width, Height of the small box

# Create the big box
big_box = cq.Workplane("XY").box(big_box_size, big_box_size, big_box_size)

# Create the small box and position it inside the big box
small_box = cq.Workplane("XY").box(small_box_size, small_box_size, small_box_size)
small_box = small_box.translate((big_box_size/2 - small_box_size/2, 
                                 big_box_size/2 - small_box_size/2, 
                                 big_box_size/2 - small_box_size/2))

# Combine the boxes by cutting out the small box from the big box
result = big_box.cut(small_box)

cq.exporters.export(result, OUTPUT_STL)
