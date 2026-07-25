OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_029/output.stl"

import cadquery as cq

# Define dimensions
frame_width = 10
frame_height = 10
frame_thickness = 2
step_height = 2
num_steps = 5
round_radius = 0.5

# Create the square frame
frame = (
    cq.Workplane("XY")
    .box(frame_width, frame_height, frame_thickness)
)

# Create the stair-step object
stair_step = (
    cq.Workplane("XY", origin=(frame_width / 2, frame_height / 2, frame_thickness))
    .rect(frame_width - 2 * round_radius, step_height)
    .extrude(round_radius)
    .edges("|Z")
    .fillet(round_radius)
)

for i in range(1, num_steps):
    stair_step = (
        stair_step
        .workplane(offset=step_height * i + round_radius)
        .rect(frame_width - 2 * round_radius - step_height * i, step_height)
        .extrude(round_radius)
        .edges("|Z")
        .fillet(round_radius)
    )

# Combine the frame and stair-step object
result = frame.union(stair_step)

cq.exporters.export(result, OUTPUT_STL)
