# Fireplace Kodi add-on

- `screensaver.fireplace/`: the add-on. The folder name must equal the `id` in `addon.xml`.
- `source/fireplace.mp4`: full-length source video, not shipped and not tracked by git.
- `build.sh [start-second]`: regenerates the GIF loop, icon and fanart, then builds `screensaver.fireplace-<version>.zip`.

## Constraints

- Never play the video with `xbmc.Player()`: Kodi has one player, so it would stop the music. The fire is an animated GIF in an image control.
- Kodi truncates animations at about 91 MB decoded (width x height x 4 x frames).
- The screensaver extension point is `xbmc.ui.screensaver`. Unknown extension points make Kodi reject the zip as having an invalid structure.
- Real music visualisations (`xbmc.player.musicviz`) must be compiled C++, built per platform.
- Bump `version` in `addon.xml` for each release.
