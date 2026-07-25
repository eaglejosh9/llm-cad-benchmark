OUTPUT_STL = r"/home/aipexws2/joshua/Open-Source-LLM-Benchmark/_tmp_cad/prompt_066.stl"

import cadquery as cq
import math

# Define gear parameters
module = 2.0  # Module of the gears
num_teeth1 = 20  # Number of teeth for the first gear
num_teeth2 = 40  # Number of teeth for the second gear
num_teeth3 = 60  # Number of teeth for the third gear
pressure_angle = 20  # Pressure angle in degrees

# Function to create a single gear
def make_gear(num_teeth, module, pressure_angle):
    pitch_diameter = num_teeth * module
    base_diameter = pitch_diameter * math.cos(math.radians(pressure_angle))
    addendum = 1.0 * module
    dedendum = 1.25 * module
    outer_radius = (pitch_diameter + 2 * addendum) / 2
    root_radius = (base_diameter - 2 * dedendum) / 2
    
    # Create the gear using involute curves and tooth profiles
    def involute_curve(radius, angle):
        return radius * (math.cos(angle) + angle * math.sin(angle)), \
               radius * (math.sin(angle) - angle * math.cos(angle))
    
    def tooth_profile(pitch_diameter, module, pressure_angle, tooth_number):
        t = cq.Workplane("XY")
        for i in range(tooth_number):
            angle = 2 * math.pi / num_teeth * i
            start_angle = angle + math.radians(pressure_angle)
            end_angle = start_angle + math.pi - 2 * math.radians(pressure_angle)
            
            # Involute curve from root to tip
            t = t.moveTo(*involute_curve(root_radius, start_angle))
            t = t.lineTo(*involute_curve(outer_radius, end_angle))
            
            # Arc at the top of the tooth
            arc_center_x = outer_radius * math.cos(start_angle + math.radians(pressure_angle))
            arc_center_y = outer_radius * math.sin(start_angle + math.radians(pressure_angle))
            t = t.lineTo(arc_center_x + outer_radius * math.cos(end_angle), 
                         arc_center_y + outer_radius * math.sin(end_angle))
            
            # Involute curve from tip to root
            t = t.lineTo(*involute_curve(root_radius, start_angle + math.pi))
        
        return t.close()
    
    gear = cq.Workplane("XY").circle(outer_radius).extrude(module)
    tooth_profile_shape = tooth_profile(pitch_diameter, module, pressure_angle, num_teeth)
    gear = gear.cut(tooth_profile_shape.extrude(-module * 2))
    
    return gear

# Create each gear
gear1 = make_gear(num_teeth1, module, pressure_angle)
gear2 = make_gear(num_teeth2, module, pressure_angle)
gear3 = make_gear(num_teeth3, module, pressure_angle)

# Position the gears to mesh together
# Assuming a simple arrangement where gears are placed in a line with some spacing
spacing = 10.0 * module  # Spacing between gears

# Combine all gears into one assembly
result = (
    gear1.translate((0, 0, 0))
    .union(gear2.translate((num_teeth1 * module + spacing, 0, 0)))
    .union(gear3.translate((num_teeth1 * module + num_teeth2 * module + 2 * spacing, 0, 0)))
)

# The final result is assigned to the variable 'result'

cq.exporters.export(result, OUTPUT_STL)
