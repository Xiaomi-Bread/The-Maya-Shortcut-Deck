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


def center_pivot_tool():
    meshes = selected_meshes()

    if not meshes: 
        cmds.warning("Center Pivot: Please select a polygon.")
        return
    
    for mesh in meshes: 
        cmds.xform(mesh,centerPivots=True)


def combine_tool():
    meshes = selected_meshes()

    if len(meshes) < 2: 
        cmds.warning("Combine: You only selected one, please select at least two polygons.")
        return

    combined_poly = cmds.polyUnite(
        *meshes, 
        constructionHistory=True, 
        name="combineMesh")

    print("Combined Meshes:", combined_poly)


def freeze_trasformations_tool():
    meshes = selected_meshes()

    if not meshes: 
        cmds.warnining(
            "Freeze Transform: Please select a polygon/edge"
        )
        return
    
    cmds.makeIdentity(
        meshes,
        apply=True,
        translate=True,
        rotate=True,
        scale=True
    )

def insert_edge_loop_tool():
    meshes = selected_meshes()

    if not meshes:
        cmds.warning("Insert Edge Loop: Please select polygon to activate")
        return

    context_name = "MayaShortCut_InsertEdgeLoop"
    if not cmds.polySelectEditCtx(context_name, exists=True):
        cmds.polySelectEditCtx(
            context_name,
            mode=1,
            splitType=1,
            autoComplete=True
        )

    cmds.setToolTo(context_name)


def run_tool(tool_name):

    tool_functions = {

        "Append to Polygon": append_to_polygon_tool,
        "Bevel": bevel_tool,
        "Center Pivot": center_pivot_tool,
        "Combine": combine_tool,
        "Freeze Transformations": freeze_trasformations_tool,
        "Insert Edge Loop": insert_edge_loop_tool,                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          
    }

    if tool_name in tool_functions:
        tool_functions[tool_name]()
    else:
        cmds.warning(tool_name + " is not connected yet.")