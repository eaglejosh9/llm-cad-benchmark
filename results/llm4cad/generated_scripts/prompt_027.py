OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_027.stl"

import cadquery as cq

# Define dimensions
plate_width = 100
plate_height = 20
disc_radius = 30
disc_thickness = 5
hole_diameter = 8
hole_distance_from_edge = 10

# Create the bowtie-shaped plate
bowtie_plate = (
    cq.Workplane("XY")
    .rect(plate_width, plate_height)
    .extrude(disc_thickness)
)

# Create a single disc with holes
def create_disc_with_holes(radius, thickness):
    disc = (
        cq.Workplane("XY")
        .circle(radius)
        .extrude(thickness)
    )
    
    # Add holes on each side of the disc
    hole_positions = [hole_distance_from_edge, radius - hole_distance_from_edge]
    for pos in hole_positions:
        disc = disc.faces(">Z").workplane().moveTo(pos, 0).circle(hole_diameter / 2).cutThruAll()
    
    return disc

# Create two discs and position them on the plate
disc1 = create_disc_with_holes(disc_radius, disc_thickness)
disc2 = create_disc_with_holes(disc_radius, disc_thickness)

# Position the discs on the bowtie plate
result = (
    bowtie_plate
    .union(disc1.translate((0, -plate_height / 2 + disc_radius, disc_thickness / 2)))
    .union(disc2.translate((0, plate_height / 2 - disc_radius, disc_thickness / 2)))
)

# The final object is assigned to 'result'

cq.exporters.export(result, OUTPUT_STL)
