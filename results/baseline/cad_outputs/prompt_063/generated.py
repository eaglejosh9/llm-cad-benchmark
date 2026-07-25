OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_063/output.stl"

import cadquery as cq

# Define dimensions for the small and big boxes
small_box_size = 10
big_box_size = 20

# Create the small box
small_box = cq.Workplane("XY").box(small_box_size, small_box_size, small_box_size)

# Create the big box
big_box = cq.Workplane("XY").box(big_box_size, big_box_size, big_box_size)

# Position the small box inside the big box
result = big_box.cut(small_box)

cq.exporters.export(result, OUTPUT_STL)
