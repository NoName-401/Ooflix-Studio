# Ooflix Studio

Create a five-second vertical camera orbit around a stationary mesh in Blender. Tested with Blender 5.3.1. No add-ons required.

## Try it

1. Start with the default cube or select a mesh in Object Mode in a copy of your scene.
2. In the Scripting workspace, open ooflix.py in the Text Editor and click Run Script.
3. Return to Layout. Use View > Cameras > Active Camera and press Space to preview.
4. For a video, choose an output folder and video format in Output Properties before using Render > Render Animation.

Each run adds a camera and pivot, switches the active camera and sets the timeline to frames 1-150 at 30 fps with 1080 x 1920 output. Existing objects remain. Framing uses the mesh bounds at the current frame. Moving subjects and other objects can leave or obstruct the shot.

Change SECONDS and FPS to positive integers or adjust ARC in degrees near the top of the script.

## Test

From this folder with Blender on PATH, run:

    blender -b --factory-startup --python-exit-code 1 -P test_orbit.py

The test checks portrait resolution, camera movement and framing of an offset cube across all 150 frames using the default settings.

MIT license. See LICENSE in the repository.
