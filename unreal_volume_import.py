import unreal
import json
import os

def import_volume(json_path):
  if not os.path.isfile(json_path):
    print("File not found.")
    return 

  with open(json_path, "r") as file:
    data = json.load(file)

  asset_name = data["asset_name"]
  exr_path = data["output_path"]
  folder_path = "/Game/PythonScript"

  img_source_name = f"imgSource_{asset_name}"
  media_player_name = f"mediaPlayer_{asset_name}"
  media_texture_name = f"mediaTexture_{asset_name}"
  mat_instance_name = f"MI_{asset_name}"

  asset_tools = unreal.AssetToolsHelpers.get_asset_tools() #we need the manager in order to create the asset we need

  def get_or_create_asset(asset_name, folder_path, asset_class, factory):
      full_path = f"{folder_path}/{asset_name}"
      if unreal.EditorAssetLibrary.does_asset_exist(full_path):
          return unreal.EditorAssetLibrary.load_asset(full_path)
      else:
          return asset_tools.create_asset(asset_name, folder_path, asset_class, factory)

  imgAsset = get_or_create_asset(img_source_name, folder_path, unreal.ImgMediaSource, unreal.ImgMediaSourceFactoryNew())
  media_playerAsset = get_or_create_asset(media_player_name, folder_path, unreal.MediaPlayer, unreal.MediaPlayerFactoryNew())
  media_textureAsset = get_or_create_asset(media_texture_name, folder_path, unreal.MediaTexture, unreal.MediaTextureFactoryNew())

  imgAsset.set_sequence_path(exr_path) 
  media_playerAsset.set_looping(True)
  media_playerAsset.open_source(imgAsset)
  media_textureAsset.set_media_player(media_playerAsset)

  unreal.EditorAssetLibrary.save_loaded_asset(imgAsset, True) #difference between save_loaded_asset and save_asset: first one allows you to save by the object in ram, the other by path
  unreal.EditorAssetLibrary.save_loaded_asset(media_playerAsset, True)
  unreal.EditorAssetLibrary.save_loaded_asset(media_textureAsset, True)

  master_mat = unreal.EditorAssetLibrary.load_asset("/Game/PythonScript/M_TestPython") #loading the master material on a variable
  #(unreal.MaterialEditingLibrary.get_scalar_parameter_names(master_mat))
  #creaate mat instance
  mat_instance = get_or_create_asset(mat_instance_name, folder_path, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
  #link master to instance
  unreal.MaterialEditingLibrary.set_material_instance_parent(mat_instance, master_mat)
  #add the media tex to the instance mat
  unreal.MaterialEditingLibrary.set_material_instance_texture_parameter_value(mat_instance, "RT", media_textureAsset)
  #setting XYFrame that are corresponding to the tiles in houdini, so that the shape of the grid is correct
  unreal.MaterialEditingLibrary.set_material_instance_vector_parameter_value(mat_instance, "XYFrames", unreal.LinearColor(data["xy_frames"], data["xy_frames"], 0.0, 0.0))
  #save instance
  unreal.EditorAssetLibrary.save_loaded_asset(mat_instance, True)

#imgAsset = asset_tools.create_asset(img_source_name, folder_path, unreal.ImgMediaSource, unreal.ImgMediaSourceFactoryNew()) 
#basically it cretes the asset, it needs a name, where to store it, his class and the factory
#keep in mind that the factory needs brackets cause its an instance, while the class doesnt.

#this is the method that takes the path that we need in Img Media Source. basically the path that points at the exr folder.

#media_playerAsset = asset_tools.create_asset(media_player_name, folder_path, unreal.MediaPlayer, unreal.MediaPlayerFactoryNew())
#playerAsset.loop(true)

#media_textureAsset = asset_tools.create_asset(media_texture_name, folder_path, unreal.MediaTexture, unreal.MediaTextureFactoryNew())

"""

 |  set_material_instance_vector_parameter_value(...) from builtins.type
 |      X.set_material_instance_vector_parameter_value(instance, parameter_name, value, association=MaterialParameterAssociation.GLOBAL_PARAMETER) -> bool
 |      Set the vector parameter value for a Material Instance
 |      
 |      Args:
 |          instance (MaterialInstanceConstant): 
 |          parameter_name (Name): 
 |          value (LinearColor): 
 |          association (MaterialParameterAssociation): 
 |      
 |      Returns:
 |          bool:

with open (path, "r) as file:
  data = json.load(file) 

  set_material_instance_texture_parameter_value(...) from builtins.type
 |      X.set_material_instance_texture_parameter_value(instance, parameter_name, value, association=MaterialParameterAssociation.GLOBAL_PARAMETER) -> bool
 |      Set the texture parameter value for a Material Instance
 |      
 |      Args:
 |          instance (MaterialInstanceConstant): 
 |          parameter_name (Name): 
 |          value (Texture): 
 |          association (MaterialParameterAssociation): 
 |      
 |      Returns:
 |          bool:

  
 |  set_material_instance_parent(...) from builtins.type
 |      X.set_material_instance_parent(instance, new_parent) -> None
 |      Set the parent Material or Material Instance to use for this Material Instance
 |      
 |      Args:
 |          instance (MaterialInstanceConstant): 
 |          new_parent (MaterialInterface):
 |  


 |  loop
 |      (bool):  [Read-Only] Whether the player should loop when media playback reaches the end.
 |      
 |      Use the SetLooping function to change this value at runtime.
 |      see: IsLooping, SetLooping

  |  set_looping(...)
 |      x.set_looping(looping) -> bool
 |      Enables or disables playback looping.
 |      see: IsLooping
 |      
 |      Args:
 |          looping (bool): Whether playback should be looped.
 |      
 |      Returns:
 |          bool: true on success, false otherwise.

   open_source(...)
 |      x.open_source(media_source) -> bool


 |  set_media_player(...)
 |      x.set_media_player(new_media_player) -> None
 |      Set the media player that provides the video samples.
 |      see: GetMediaPlayer
 |      
 |      Args:
 |          new_media_player (MediaPlayer): The player to set.
 
 
   save_asset(...) from builtins.type
 |      X.save_asset(asset_to_save, only_if_is_dirty=True) -> bool
 |      Save the packages the assets live in. All objects that live in the package will be saved.
 |      Will try to checkout the file first. The Asset will be loaded before being saved.
 |      
 |      Args:
 |          asset_to_save (str): 
 |          only_if_is_dirty (bool): Only checkout/save the asset if it's dirty.
 |      
 |      Returns:
 |          bool: True if the operation succeeds.
 
  |  load_asset(...) from builtins.type
 |      X.load_asset(asset_path) -> Object
 |      Load an asset from the Content Browser. It will verify if the object is already loaded and only load it if it's necessary.
 |      
 |      Args:
 |          asset_path (str): Asset Path of the asset (that is not a level).
 |      
 |      Returns:
 |          Object: Found or loaded asset.
 
  |  does_asset_exist(...) from builtins.type
 |      X.does_asset_exist(asset_path) -> bool
 |      Check if the asset exists in the Content Browser.
 |      
 |      Args:
 |          asset_path (str): Asset Path of the asset (that is not a level).
 |      
 |      Returns:
 |          bool: True if it does exist and it is valid.
 """