import bpy
import runpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

orbit = runpy.run_path("ooflix.py")["orbit"]
s = bpy.context.scene
obj = bpy.context.active_object
obj.location = (2, 3, 1)
bpy.context.view_layer.update()
cam = orbit(bpy.context)
assert (s.render.resolution_x, s.render.resolution_y, s.frame_end) == (1080,1920,150)
positions = []
for frame in range(1,151):
    s.frame_set(frame)
    positions.append(cam.matrix_world.translation.copy())
    for corner in obj.bound_box:
        x,y,z = world_to_camera_view(s,cam,obj.matrix_world @ Vector(corner))
        assert 0 < x < 1 and 0 < y < 1 and z > 0
assert (positions[0]-positions[-1]).length > 1
print("PASS: 150 frames")
