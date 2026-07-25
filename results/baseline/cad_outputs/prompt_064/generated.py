OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_064/output.stl"

import cadquery as cq

# Define the dimensions of the big box
big_box_length = 100.0
big_box_width = 80.0
big_box_height = 60.0

# Calculate the dimensions of the small box that perfectly fits inside the big box
small_box_length = big_box_length - 20.0
small_box_width = big_box_width - 10.0
small_box_height = big_box_height - 5.0

# Create the small box
result = cq.Workplane("front").box(small_box_length, small_box_width, small_box_height)

cq.exporters.export(result, OUTPUT_STL)
