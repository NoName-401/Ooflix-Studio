"""Ooflix Studio: create a portrait orbit around the active mesh."""
import math
import bpy
from mathutils import Vector

SECONDS = 5
FPS = 30
ARC = 90


def orbit(context):
    obj = context.active_object
    if obj is None or obj.type != "MESH":
        raise ValueError("Select a mesh in Object Mode first.")
    scene = context.scene
    mesh = obj.evaluated_get(context.evaluated_depsgraph_get())
    corners = [mesh.matrix_world @ Vector(p) for p in mesh.bound_box]
    center = sum(corners, Vector()) / 8
    radius = max((p - center).length for p in corners)
    if radius < 0.0001:
        raise ValueError("Select a larger mesh.")
    render = scene.render
    render.resolution_x, render.resolution_y = 1080, 1920
    render.resolution_percentage = 100
    render.pixel_aspect_x = render.pixel_aspect_y = 1
    render.fps, render.fps_base = FPS, 1
    scene.frame_start, scene.frame_end = 1, SECONDS * FPS
    pivot = bpy.data.objects.new("Ooflix Orbit", None)
    scene.collection.objects.link(pivot)
    pivot.location = center
    data = bpy.data.cameras.new("Ooflix Portrait")
    data.sensor_fit = "HORIZONTAL"
    distance = 1.15 * radius / math.sin(data.angle_x / 2)
    data.clip_start, data.clip_end = distance / 100, distance * 4
    camera = bpy.data.objects.new(data.name, data)
    scene.collection.objects.link(camera)
    camera.parent = pivot
    camera.location = (0, -distance, distance * 0.2)
    camera.rotation_euler = (-camera.location).to_track_quat("-Z", "Y").to_euler()
    for frame, angle in [(1, -ARC / 2), (scene.frame_end, ARC / 2)]:
        pivot.rotation_euler.z = math.radians(angle)
        pivot.keyframe_insert(data_path="rotation_euler", index=2, frame=frame)
    scene.camera = camera
    scene.frame_set(1)
    return camera


if __name__ == "__main__":
    orbit(bpy.context)
