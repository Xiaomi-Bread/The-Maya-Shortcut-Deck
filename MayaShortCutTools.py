import maya.cmds as cmds
import maya.mel as mel


def selected_meshes():

    selection = cmds.ls(
        selection=True,
        objectsOnly=True,
        long=True
    ) or []

    mesh_objects = []

    for obj in selection:
        if cmds.nodeType(obj) == "mesh":
            parents = cmds.listRelatives(
                obj,
                parent=True,
                fullPath=True
            ) or []

            if parents:
                obj = parents[0]

        if cmds.nodeType(obj) != "transform":
            continue
        
        shapes = cmds.listRelatives(
            obj,
            shapes=True,
            noIntermediate=True,
            fullPath=True
        ) or []

        for shape in shapes:

            if cmds.nodeType(shape) == "mesh":

                if obj not in mesh_objects:
                    mesh_objects.append(obj)

                break

    return mesh_objects    


def append_to_polygon_tool():
    meshes = selected_meshes()

    if len(meshes) !=1: 
        cmds.warning("Append to Polygon: Select a polygon to Append")
        return

    context_name = "MayaShortCut_AppendPolygon"
    if not cmds.polyAppendFacetCtx(context_name, exists=True):
        cmds.polyAppendFacetCtx(context_name)

    cmds.setToolTo(context_name)


def bevel_tool():

    edges = cmds.filterExpand(selectionMask=32, expand=True) or []
    if not edges:
        cmds.warning("Bevel: Please select an edge")    
        return

    bevel_node = cmds.polyBevel3(offset=0.5, offsetAsFraction=True, segments=1, constructionHistory=True)
    
    cmds.select(bevel_node, replace=True)
    cmds.setToolTo("ShowManips")
    print("Created Bevel Node:", bevel_node)


def freeze_trasformations_tools():
    meshes = selected_meshes()

    if not meshes: 
        cmds.warnining(
            "Freeze Transform: Please select a polygon mesh to perform"
        )
        return
    
    cmds.makeIdentity(
        meshes,
        apply=True,
        translate=True,
        rotate=True,
        scale=True
    )
    print("Transformation Freezed Successfully")


def run_tool(tool_name):

    tool_functions = {

        "Bevel": bevel_tool,
        "Freeze Transformations": freeze_trasformations_tools,
        "Append to Polygon": append_to_polygon_tool
    }

    if tool_name in tool_functions:
        tool_functions[tool_name]()
    else:
        cmds.warning(tool_name + " is not connected yet.")