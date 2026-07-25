OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_029.stl"

import cadquery as cq

# Define dimensions
frame_thickness = 5
step_height = 10
step_width = 20
num_steps = 4
total_height = step_height * num_steps
total_width = step_width * num_steps
corner_radius = 3

# Create the square frame
frame = (
    cq.Workplane("XY")
    .box(total_width + 2 * frame_thickness, total_height + 2 * frame_thickness, frame_thickness)
)

# Create the stair-step object with rounded edges
stair_step = cq.Workplane("XY").moveTo(0, 0)
for i in range(num_steps):
    step = (
        cq.Workplane("XY")
        .rect(step_width, step_height, centered=False)
        .extrude(frame_thickness)  # Extrude to make it a solid
    )
    
    if i > 0:
        # Fillet the top edges of the current step and bottom edges of the previous step
        step = (
            step
            .edges("|Z")
            .fillet(corner_radius)
        )
    
    stair_step = stair_step.union(step.translate((i * step_width, i * step_height)))

# Combine the frame and the stair-step object
result = frame.union(stair_step)

# The result is ready to be exported as an STL file using 

cq.exporters.export(result, OUTPUT_STL)
