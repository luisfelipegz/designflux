import cadquery as cq
import math

# Dimensions in millimeters
length = 100.0
width = 60.0
height = 40.0

# Construct the solid
model = (cq.Workplane("XY").rect(length, width).extrude(height))

# CAD-computed volume
cad_volume = model.val().Volume()

# Independent analytical calculation
expected_volume = length * width * height

print(f"CAD volume: {cad_volume:.2f} mm^3")
print(f"Expected volume: {expected_volume:.2f} mm^3")

# Independently verify the computed volume
assert math.isclose(cad_volume, expected_volume, rel_tol=1e-9, abs_tol=1e-9), "CAD volume does not match analytical volume"
print("Volume validation passed!")