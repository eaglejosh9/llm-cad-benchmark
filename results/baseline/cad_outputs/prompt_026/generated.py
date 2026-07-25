OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_026/output.stl"

import cadquery as cq

# Create the square base with a central cutout and four corner holes
base_size = 50
cutout_size = 10
hole_radius = 3
corner_hole_distance = 10

base = (
    cq.Workplane("XY")
    .box(base_size, base_size, 5)
    .faces(">Z")
    .circle(cutout_size / 2)
    .cutBlind(-5)
    .faces("<Z")
    .workplane(centerOption="CenterOfMass", offset=0)
    .rarray(corner_hole_distance * 2, corner_hole_distance * 2, 2, 2)
    .hole(hole_radius * 2)
)

# Create the rectangular prism with V-shaped sides and square top cutouts
prism_length = 100
prism_width = 50
prism_height = 30
v_shape_angle = 45

prism = (
    cq.Workplane("XY")
    .box(prism_length, prism_width, prism_height)
    .faces(">Z")
    .workplane(centerOption="CenterOfMass", offset=0)
    .rarray(2 * (prism_width / 3), 1, 2, 1)
    .rect(15, 15)
    .cutBlind(-prism_height)
)

# Connect the base to the prism
result = (
    base.union(prism)
    .translate((0, 0, -prism_height / 2))
    .faces(">Z")
    .workplane(centerOption="CenterOfMass", offset=0)
    .rarray(2 * (prism_width / 3), 1, 2, 1)
    .rect(15, 15)
    .cutBlind(-prism_height)
)

# Add V-shaped sides to the prism
v_shape = (
    cq.Workplane("XY")
    .rect(prism_length, prism_width)
    .vertices()
    .fillet(2)
    .workplane(centerOption="CenterOfMass", offset=0)
    .rarray(2 * (prism_width / 3), 1, 2, 1)
    .rect(15, 15)
    .cutBlind(-prism_height)
)

result = result.union(v_shape)

cq.exporters.export(result, OUTPUT_STL)
