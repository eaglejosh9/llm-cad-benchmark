OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_021.stl"

import cadquery as cq

# Define dimensions
channel_width = 10
channel_height = 20
channel_depth = 5
plate_thickness = 3
intersection_length = 8

# Create the first U-channel
u_channel_1 = (
    cq.Workplane("XY")
    .box(channel_width, channel_height, channel_depth)
    .faces(">Z")
    .workplane()
    .rect(channel_width - plate_thickness, intersection_length)
    .cutBlind(-channel_depth + plate_thickness)
)

# Create the second U-channel
u_channel_2 = (
    cq.Workplane("XY", origin=(0, 0, channel_depth))
    .box(channel_width, channel_height, channel_depth)
    .faces(">Z")
    .workplane()
    .rect(intersection_length, channel_height - plate_thickness)
    .cutBlind(-channel_depth + plate_thickness)
)

# Create the intersection cover plates
plate_1 = (
    cq.Workplane("XY", origin=(0, 0, channel_depth))
    .box(channel_width, intersection_length, plate_thickness)
)

plate_2 = (
    cq.Workplane("XY")
    .box(intersection_length, channel_height, plate_thickness)
)

# Combine all parts
result = u_channel_1.union(u_channel_2).union(plate_1).union(plate_2)

# The result is now ready to be exported as an STL file using the external export function

cq.exporters.export(result, OUTPUT_STL)
