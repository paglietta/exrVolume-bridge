import hou
import json
import os

node = hou.selectedNodes()[0]
slices = node.evalParm("slices")
slice_res = node.evalParm("frameresolution")
output_path = node.evalParm("output_picture")

data = {
    "asset_name" : node.name(),
    "slices" : slices,
    "resolution" : slice_res,
    "output_path" : output_path
}

export_folder = os.path.dirname(output_path)
json_path = os.path.join(export_folder, "metadata.json")

with open(json_path, "w") as file:
    json.dump(data, file, indent=4)

print("saved in:", json_path)