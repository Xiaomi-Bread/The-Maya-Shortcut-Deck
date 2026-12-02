import maya.cmds as cmds


def bevel_tool():

    selection = cmds.ls(selection=True)
    if not selection: 
        cmds.warning("Bevel: Please select an edge")
        return

    bevel_node = cmds.polyBevel3(offset=0.5, offsetAsFraction=True, segments=1, constructionHistory=True)
    
    cmds.select(bevel_node, replace=True)
    cmds.setToolTo("ShowManips")
    print("Created Bevel Node:", bevel_node)



def run_tool(tool_name):

    tool_functions = {

        "Bevel": bevel_tool
    }

    if tool_name in tool_functions:
        tool_functions[tool_name]()
    else:
        cmds.warning(tool_name + "is not connected yet.")