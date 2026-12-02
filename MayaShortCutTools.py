import maya.cmds as cmds


def bevel_tool():

    cmds.polyBevel(
        offset=0.2, segments=1, constructionHistory=True
    )


def run_tool(tool_name):

    tool_functions = {

        "Bevel": bevel_tool
    }

    if tool_name in tool_functions:
        tool_functions[tool_name]()
    else:
        cmds.warning(tool_name + "is not connected yet.")