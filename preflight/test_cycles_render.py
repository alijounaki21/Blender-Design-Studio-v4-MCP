#!/usr/bin/env python3
"""
Preflight test: Verify Cycles CPU rendering works correctly.
"""

import bpy
import os
import sys
import json
import time
from pathlib import Path

# Parse arguments
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
output_dir = None
for i, arg in enumerate(args):
    if arg == '--output-dir' and i + 1 < len(args):
        output_dir = Path(args[i + 1])
        break

if not output_dir:
    output_dir = Path.cwd() / 'preflight'
output_dir.mkdir(parents=True, exist_ok=True)

# Timing tracking
timing = {'start': time.time(), 'phases': {}}

# Reset scene
bpy.ops.wm.read_factory_settings(use_empty=True)

# Log results
results = {'success': False, 'errors': [], 'objects': 0}

try:
    # Create a simple test object with proper mesh
    bpy.ops.mesh.primitive_cube_add(size=2.0, location=(0, 0, 1))
    cube = bpy.context.active_object
    cube.name = "TestCube"
    
    # Create a UV sphere for variety
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, location=(-3, 0, 1))
    sphere = bpy.context.active_object
    sphere.name = "TestSphere"
    
    results['objects'] = 2
    timing['geometry'] = time.time() - timing['start']
    
    # Set up Cycles render engine
    bpy.context.scene.render.engine = 'CYCLES'
    bpy.context.scene.cycles.device = 'CPU'
    
    # Configure Cycles for low-cost preview
    bpy.context.scene.cycles.samples = 8
    bpy.context.scene.cycles.max_bounces = 4
    bpy.context.scene.cycles.use_denoising = True
    
    # Set render resolution (low cost)
    bpy.context.scene.render.resolution_x = 640
    bpy.context.scene.render.resolution_y = 360
    bpy.context.scene.render.resolution_percentage = 100
    
    # Create basic world lighting
    world = bpy.data.worlds.get('World')
    if not world:
        world = bpy.data.worlds.new('World')
    bpy.context.scene.world = world
    
    # Enable nodes - different method in Blender 5.3
    if not world.node_tree:
        world.node_tree = bpy.data.node_groups.new('WorldTree', 'ShaderNodeTree')
    
    nodes = world.node_tree.nodes
    links = world.node_tree.links
    
    # Clear default nodes
    for node in nodes:
        nodes.remove(node)
    
    # Add Background node
    bg_node = nodes.new(type='ShaderNodeBackground')
    bg_node.location = (0, 0)
    bg_node.inputs['Color'].default_value = (0.05, 0.05, 0.05, 1.0)
    
    # Add Output node
    output_node = nodes.new(type='ShaderNodeOutputWorld')
    output_node.location = (200, 0)
    
    # Link them
    links.new(bg_node.outputs['Background'], output_node.inputs['Surface'])
    
    # Create area light
    bpy.ops.object.light_add(type='AREA', location=(0, 0, 5))
    light = bpy.context.active_object
    light.data.energy = 1000
    light.data.size = 3
    
    # Set camera
    cam_data = bpy.data.cameras.new('TestCamera')
    cam_obj = bpy.data.objects.new('TestCamera', cam_data)
    bpy.context.collection.objects.link(cam_obj)
    cam_obj.location = (0, -6, 3)
    cam_obj.rotation_euler = (1.2, 0, 0)
    bpy.context.scene.camera = cam_obj
    
    timing['setup'] = time.time() - timing['start']
    
    # Set output path
    output_path = output_dir / 'test_render.png'
    bpy.context.scene.render.filepath = str(output_path)
    
    # Perform render
    bpy.ops.render.render(write_still=True)
    
    timing['render'] = time.time() - timing['start'] - timing['geometry'] - timing['setup']
    
    # Check if render succeeded
    if output_path.exists() and output_path.stat().st_size > 0:
        results['success'] = True
        results['render_file'] = str(output_path)
        results['render_size'] = output_path.stat().st_size
    else:
        results['errors'].append('Render output file not found or empty')
    
    # Save the .blend file
    blend_path = output_dir / 'preflight_test.blend'
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))
    results['blend_file'] = str(blend_path)
    
except Exception as e:
    results['errors'].append(str(e))
    import traceback
    results['traceback'] = traceback.format_exc()

finally:
    timing['end'] = time.time()
    timing['total'] = timing['end'] - timing['start']
    
    # Save results
    results['timing'] = timing
    results_path = output_dir / 'preflight_results.json'
    with open(results_path, 'w') as f:
        json.dump(results, f, indent=2)
    
    # Print summary
    print(json.dumps(results, indent=2))