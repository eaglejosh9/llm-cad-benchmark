OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_046.stl"

import cadquery as cq

# Define parameters for the wrench
wrench_diameter = 20
wrench_width = 5
wrench_handle_length = 10
wrench_handle_thickness = 3
wrench_screw_head_radius = 4
wrench_screw_head_height = 2

# Create the main wrench body
main_wrench_body = (
    cq.Workplane("XY")
    .circle(wrench_diameter / 2)
    .extrude(wrench_width)
)

# Create the handle of the main wrench
main_wrench_handle = (
    cq.Workplane("YZ", origin=(0, -wrench_diameter / 2, 0))
    .rect(wrench_handle_length, wrench_handle_thickness)
    .extrude(-wrench_width / 2)
)

# Combine the body and handle of the main wrench
main_wrench = main_wrench_body.union(main_wrench_handle)

# Create the screw head for the main wrench
main_wrench_screw_head = (
    cq.Workplane("XY")
    .circle(wrench_screw_head_radius)
    .extrude(wrench_screw_head_height)
    .translate((0, 0, -wrench_width / 2))
)

# Combine the main wrench with the screw head
main_wrench = main_wrench.union(main_wrench_screw_head)

# Create a smaller wrench to place on top of the main wrench
smaller_wrench_diameter = 15
smaller_wrench_width = 4
smaller_wrench_handle_length = 8
smaller_wrench_handle_thickness = 2
smaller_wrench_screw_head_radius = 3
smaller_wrench_screw_head_height = 1.5

# Create the body of the smaller wrench
smaller_wrench_body = (
    cq.Workplane("XY")
    .circle(smaller_wrench_diameter / 2)
    .extrude(smaller_wrench_width)
)

# Create the handle of the smaller wrench
smaller_wrench_handle = (
    cq.Workplane("YZ", origin=(0, -smaller_wrench_diameter / 2, 0))
    .rect(smaller_wrench_handle_length, smaller_wrench_handle_thickness)
    .extrude(-smaller_wrench_width / 2)
)

# Combine the body and handle of the smaller wrench
smaller_wrench = smaller_wrench_body.union(smaller_wrench_handle)

# Create the screw head for the smaller wrench
smaller_wrench_screw_head = (
    cq.Workplane("XY")
    .circle(smaller_wrench_screw_head_radius)
    .extrude(smaller_wrench_screw_head_height)
    .translate((0, 0, -smaller_wrench_width / 2))
)

# Combine the smaller wrench with the screw head
smaller_wrench = smaller_wrench.union(smaller_wrench_screw_head)

# Position the smaller wrench on top of the main wrench
smaller_wrench_positioned = (
    smaller_wrench
    .translate((0, 0, wrench_width + smaller_wrench_width / 2))
)

# Combine both wrenches to form the final object
result = main_wrench.union(smaller_wrench_positioned)

cq.exporters.export(result, OUTPUT_STL)
