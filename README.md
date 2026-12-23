# Fireplace Visualizer for Kodi

A cozy screensaver and music visualizer add-on for Kodi that displays a looping fireplace video while your music plays.

## Features

- **Fireplace Video Playback**: Displays a soothing fireplace video as your music visualizer
- **Configurable Video Source**: Select any fireplace video file from your system
- **Brightness Control**: Adjust the brightness of the fireplace video (0-200%)
- **Smooth Looping**: Optional fade transitions between video loops
- **Audio Reactive Mode** (optional): Make the fireplace brightness react to music beat and volume
- **Low CPU Usage**: Efficient playback that won't hog system resources

## Installation

### Method 1: Manual Installation
1. Clone this repository or download the `fireplace_visualizer` folder
2. Copy the `fireplace_visualizer` folder to your Kodi add-ons directory:
   - **Windows**: `%APPDATA%\Kodi\addons\`
   - **Linux**: `~/.kodi/addons/` or `/usr/share/kodi/addons/`
   - **macOS**: `~/Library/Application Support/Kodi/addons/`
3. Restart Kodi
4. Navigate to **Settings > Screensaver** and select "Fireplace Visualizer"

### Method 2: From Repository (Future)
Add this repository to your Kodi and install directly from the repository.

## Configuration

1. Go to **Settings > Add-ons > Screensaver > Fireplace Visualizer > Configure**
2. Set your preferred fireplace video file
3. Adjust brightness and other settings as desired

### Settings

- **Video Path**: Select the fireplace video file to use
- **Brightness**: Adjust the display brightness (0-200%)
- **Smooth Looping**: Enable fade transitions between video loops
- **Audio Reactive Mode**: Make the fireplace react to music
- **Audio Sensitivity**: Control how sensitive the visualization is to music

## Usage

### As a Screensaver
1. Configure the add-on with your fireplace video
2. Go to **Settings > Screensaver**
3. Select "Fireplace Visualizer" as your screensaver
4. Set the timeout for when the screensaver should activate

### As a Music Visualizer
The add-on will automatically display the fireplace video when music is playing in Kodi.

## Finding/Creating Fireplace Videos

You can use any video file as your fireplace source:

- **Free sources**: Search YouTube for "fireplace video loop" or "fireplace screensaver"
- **Download tools**: Use tools like `youtube-dl` or `yt-dlp` to download videos
- **Create your own**: Record a fireplace video or use video editing software to create loops

### Recommended Formats
- MP4 (H.264 video codec, AAC audio)
- 1080p resolution recommended
- 30 minutes or longer for seamless looping

## Project Structure

```
fireplace_visualizer/
├── addon.xml              # Add-on metadata
├── default.py             # Main Python script
└── resources/
    ├── settings.xml       # Add-on settings definition
    └── skins/             # UI resources (future expansion)
```

## Development

### Requirements
- Kodi development environment (optional, for testing)
- Python 3.5+ (Kodi uses Python 3.x)
- Video file for testing

### Testing Locally
1. Place the `fireplace_visualizer` folder in your Kodi add-ons directory
2. Enable debug logging in Kodi: **Settings > System > Logging > Debug logging**
3. Activate the screensaver to test
4. Check the Kodi log file for debug messages

### Logging
The add-on logs to Kodi's log file. Look for messages starting with `[screensaver.fireplace]`.

## Troubleshooting

### No video appears
- Check that the video file path is correctly configured
- Ensure the video file is in a supported format
- Check Kodi's log file for error messages

### Add-on doesn't activate
- Verify the add-on is installed in the correct directory
- Restart Kodi after installation
- Check that you've properly configured the video path in settings

### Video stutters or lags
- Try a lower resolution video
- Ensure your system meets Kodi's requirements
- Check for other CPU-intensive tasks running

## Future Enhancements

- [ ] Built-in fireplace video included with add-on
- [ ] Multiple fireplace video presets
- [ ] Dynamic audio visualization with beat detection
- [ ] Color adjustment controls
- [ ] Particle effects overlay
- [ ] Multiple video rotation (cycle through different videos)

## License

GPL-2.0-only

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## Support

For bugs, feature requests, or general support, please create an issue on the project repository.
