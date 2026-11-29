bl_info = {
    "name": "Swift Loop",
    "author": "hanumako",
    "version": (1, 6, 0),
    "blender": (4, 2, 0),
    "location": "3D Viewport > Edit Mode > Toolbar (bottom, standalone tool)",
    "description": "Adds a standalone Swift Loop tool to the toolbar",
    "category": "Mesh",
}

import bpy


class SwiftLoopTool(bpy.types.WorkSpaceTool):
    bl_space_type = 'VIEW_3D'
    bl_context_mode = 'EDIT_MESH'

    bl_idname = "swift_loop.tool"
    bl_label = "Swift Loop"
    bl_description = ""
    bl_icon = "ops.mesh.loopcut_slide"
    bl_widget = None
    bl_keymap = (
        (
            "mesh.loopcut_slide",
            {"type": 'MOUSEMOVE', "value": 'ANY'},
            # Do not confirm on the first click; slide to position, then click again to confirm
            {"properties": [("TRANSFORM_OT_edge_slide", [("release_confirm", False)])]},
        ),
    )

    def draw_settings(context, layout, tool):
        props = tool.operator_properties("mesh.loopcut_slide")
        layout.prop(props.MESH_OT_loopcut, "number_cuts")
        layout.prop(props.TRANSFORM_OT_edge_slide, "correct_uv")


def register():
    # Unregister first if already registered (avoids "already exists" error)
    try:
        bpy.utils.unregister_tool(SwiftLoopTool)
    except Exception:
        pass
    # Register as a standalone tool at the bottom of the toolbar (no after/group)
    bpy.utils.register_tool(SwiftLoopTool)
    for win in bpy.context.window_manager.windows:
        for area in win.screen.areas:
            area.tag_redraw()


def unregister():
    try:
        bpy.utils.unregister_tool(SwiftLoopTool)
    except Exception:
        pass


if __name__ == "__main__":
    register()
