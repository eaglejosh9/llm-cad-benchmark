OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_032.stl"

import cadquery as cq

# Define dimensions
outer_frame_thickness = 10
inner_structure_thickness = 5
frame_size = 100
structure_height = 80

# Create the outer frame
outer_frame = (
    cq.Workplane("XY")
    .rect(frame_size, frame_size)
    .extrude(outer_frame_thickness)
)

# Create the inner hollow structure
inner_structure = (
    cq.Workplane("XY")
    .rect(frame_size - 2 * outer_frame_thickness, frame_size - 2 * outer_frame_thickness)
    .extrude(structure_height)
    .faces(">Z")
    .shell(inner_structure_thickness)
)

# Combine the outer frame and inner structure
result = outer_frame.union(inner_structure)

# The result is now ready to be exported as an STL file using 

cq.exporters.export(result, OUTPUT_STL)
