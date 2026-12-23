# Fireplace Visualizer Development Guide

## Project Overview

This is a Kodi add-on (screensaver/visualizer) that displays a looping fireplace video while music plays. The add-on is designed to provide a cozy visual experience for music playback.

## Project Structure

```
firemusic/
├── fireplace_visualizer/          # Main add-on folder
│   ├── addon.xml                  # Add-on metadata and manifest
│   ├── default.py                 # Main Python entry point
│   ├── resources/
│   │   ├── settings.xml           # User-configurable settings
│   │   └── skins/                 # UI resources (future)
│   └── CHANGELOG.md               # Version history
├── README.md                       # Installation and usage guide
└── CLAUDE.md                       # This file
```

## Kodi Add-on Architecture

### Key Files

1. **addon.xml**: Kodi's manifest file that declares the add-on
   - Defines add-on metadata (ID, name, version, author)
   - Declares extension points (screensaver plugin)
   - Lists dependencies

2. **default.py**: Main Python script
   - Entry point for the add-on
   - Handles video playback
   - Manages settings and configuration
   - Monitors playback events

3. **resources/settings.xml**: Settings UI
   - Defines user-configurable options
   - Declares setting types (file picker, sliders, toggles)
   - Sets default values

## Development Guidelines

### Adding New Features

1. **New Settings**: Add entries to `resources/settings.xml`
2. **New Logic**: Add methods to the `FireplaceVisualizer` class in `default.py`
3. **Event Handling**: Override `onPlayBackStarted()`, `onPlayBackStopped()`, etc.

### Code Style

- Use Python 3 features (f-strings, type hints where applicable)
- Keep methods focused and well-named
- Add logging for debugging: `xbmc.log(message, xbmc.LOGINFO)`
- Handle exceptions gracefully and log them

### Testing

1. Copy `fireplace_visualizer/` to Kodi's add-ons directory
2. Enable debug logging in Kodi
3. Test by:
   - Playing music and checking if the video plays
   - Adjusting settings and verifying changes apply
   - Checking Kodi's log file for errors

### Key Kodi APIs Used

- `xbmc.Player()`: Control video playback
- `xbmcvfs`: File system operations
- `xbmcaddon.Addon()`: Access add-on settings
- `xbmc.Monitor()`: Monitor system events
- `xbmc.getCondVisibility()`: Check Kodi conditions
- `xbmc.log()`: Debug logging

## Future Enhancement Ideas

1. **Built-in Video**: Include a default fireplace video with the add-on
2. **Multiple Videos**: Support cycling through different fireplace videos
3. **Advanced Audio Visualization**: Implement beat detection and dynamic effects
4. **Effects**: Add overlay effects (flickering, particles, lens flare)
5. **Color Controls**: Allow color adjustments (warmth, saturation)
6. **Presets**: Save/load visualization configurations

## Known Limitations

1. Audio reactive mode currently only tracks volume (not beat detection)
2. No built-in fireplace video (user must provide)
3. No multi-video rotation support yet
4. Limited to video-based visualization (no procedural effects)

## Debugging Tips

- Always enable Kodi's debug logging when testing
- Check the Kodi log file location:
  - Windows: `%APPDATA%\Kodi\logs\kodi.log`
  - Linux: `~/.kodi/temp/kodi.log`
- Test with different video formats to identify compatibility issues
- Monitor CPU/GPU usage during playback

## Resources

- [Kodi Add-on Development](https://kodi.wiki/view/Add-on_development)
- [Kodi Python API](https://kodi.wiki/view/Python_API)
- [Screensaver/Visualizer Documentation](https://kodi.wiki/view/Python_Screensavers_and_Visualisations)

## Version History

See [CHANGELOG.md](fireplace_visualizer/CHANGELOG.md) for detailed version history.
