import unreal

asset_name = "Fireball"
exr_path = r"C:\Users\flams\Documents\Unreal Projects\FireSim\Content\Movies\FireSequence2\volume_texture1.00001.exr"
folder_path = "/Game/PythonScript"

img_source_name = f"imgSource_{asset_name}"
media_player_name = f"mediaPlayer_{asset_name}"
media_texture_name = f"mediaTexture_{asset_name}"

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

unreal.EditorAssetLibrary.save_loaded_asset(imgAsset, True)
unreal.EditorAssetLibrary.save_loaded_asset(media_playerAsset, True)
unreal.EditorAssetLibrary.save_loaded_asset(media_textureAsset, True)

#imgAsset = asset_tools.create_asset(img_source_name, folder_path, unreal.ImgMediaSource, unreal.ImgMediaSourceFactoryNew()) 
#basically it cretes the asset, it needs a name, where to store it, his class and the factory
#keep in mind that the factory needs brackets cause its an instance, while the class doesnt.


#this is the method that takes the path that we need in Img Media Source. basically the path that points at the exr folder.

#media_playerAsset = asset_tools.create_asset(media_player_name, folder_path, unreal.MediaPlayer, unreal.MediaPlayerFactoryNew())
#playerAsset.loop(true)


#media_textureAsset = asset_tools.create_asset(media_texture_name, folder_path, unreal.MediaTexture, unreal.MediaTextureFactoryNew())




"""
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