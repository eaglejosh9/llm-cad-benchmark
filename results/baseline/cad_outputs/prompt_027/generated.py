OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/cad_outputs/prompt_027/output.stl"

import cadquery as cq

# Define dimensions
plate_width = 100
plate_height = 20
disc_radius = 30
disc_thickness = 5
hole_diameter = 8

# Create the bowtie-shaped plate
bowtie_plate = (
    cq.Workplane("XY")
    .rect(plate_width, plate_height)
    .extrude(disc_thickness)
)

# Create a cylindrical disc with holes
def create_disc_with_holes(radius, thickness, hole_diameter):
    disc = (
        cq.Workplane("XY")
        .circle(radius)
        .extrude(thickness)
    )
    hole = (
        cq.Workplane("XY")
        .circle(hole_diameter / 2)
        .cutThruAll()
    )
    return disc.cut(hole)

# Create two discs with holes
disc1 = create_disc_with_holes(disc_radius, disc_thickness, hole_diameter).translate((0, plate_height / 2 + disc_radius, 0))
disc2 = create_disc_with_holes(disc_radius, disc_thickness, hole_diameter).translate((0, -(plate_height / 2 + disc_radius), 0))

# Combine the bowtie plate and the discs
result = bowtie_plate.union(disc1).union(disc2)

cq.exporters.export(result, OUTPUT_STL)
