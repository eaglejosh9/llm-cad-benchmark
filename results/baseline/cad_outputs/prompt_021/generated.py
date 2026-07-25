OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_021/output.stl"

import cadquery as cq

# Define dimensions
channel_width = 20
channel_height = 10
channel_length = 50
wall_thickness = 2
plate_thickness = 3

# Create the first U-channel
u_channel_1 = (
    cq.Workplane("XY")
    .box(channel_length, channel_width, channel_height)
    .faces(">Z")
    .workplane()
    .rect(channel_width - wall_thickness * 2, channel_height - wall_thickness * 2)
    .cutThruAll()
)

# Create the second U-channel
u_channel_2 = (
    cq.Workplane("XY", origin=(channel_length / 2, channel_width / 2, 0))
    .rotate((0, 0, 0), (0, 1, 0), 90)
    .box(channel_length, channel_width, channel_height)
    .faces(">Z")
    .workplane()
    .rect(channel_width - wall_thickness * 2, channel_height - wall_thickness * 2)
    .cutThruAll()
)

# Create the intersection plates
intersection_plate_1 = (
    cq.Workplane("XY", origin=(channel_length / 2, channel_width / 2, channel_height))
    .box(channel_width + wall_thickness * 2, channel_length + wall_thickness * 2, plate_thickness)
)

intersection_plate_2 = (
    cq.Workplane("XY", origin=(channel_length / 2, channel_width / 2, channel_height))
    .rotate((0, 0, 0), (1, 0, 0), 90)
    .box(channel_width + wall_thickness * 2, channel_length + wall_thickness * 2, plate_thickness)
)

# Combine all parts
result = (
    u_channel_1
    .union(u_channel_2)
    .union(intersection_plate_1)
    .union(intersection_plate_2)
)

cq.exporters.export(result, OUTPUT_STL)
