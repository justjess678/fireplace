# Fireplace Kodi add-on

- `screensaver.fireplace/`: the add-on. The folder name must equal the `id` in `addon.xml`.
- `source/fireplace.mp4`: full-length source video, not shipped and not tracked by git. Download the 4K size from https://www.pexels.com/video/a-fire-is-burning-in-a-fireplace-with-a-black-background-26583810/ (by IslandHopper X, Pexels licence).
- `build.sh [start-second]`: regenerates the still, GIF loops, icon and fanart, then builds `screensaver.fireplace-<version>.zip`.

## Constraints

- Never play the video with `xbmc.Player()`: Kodi has one player, so it would stop the music. The fire is a 1080p still with animated GIFs over the flames and embers, in image controls. Their positions are set in both `build.sh` and `fireplace.xml`.
- Kodi truncates animations at about 91 MB decoded (width x height x 4 x frames, per file).
- The screensaver extension point is `xbmc.ui.screensaver`. Unknown extension points make Kodi reject the zip as having an invalid structure.
- Real music visualisations (`xbmc.player.musicviz`) must be compiled C++, built per platform.
- Bump `version` in `addon.xml` for each release.
