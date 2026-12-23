# Fireplace for Kodi

A full-screen looping fireplace that runs while your music keeps playing. Requires Kodi 19 (Matrix) or later.

## Install

1. Run `./build.sh` (needs `ffmpeg` and `zip`) and copy `screensaver.fireplace-<version>.zip` to a drive Kodi can read.
2. In Kodi, enable **Settings > System > Add-ons > Unknown sources**.
3. Go to **Settings > Add-ons > Install from zip file** and pick the zip.

## Use

- **Directly:** start your music, then open **Fireplace** from Music add-ons or Program add-ons. Back or OK closes it.
- **Automatically:** choose Fireplace under **Settings > Interface > Screensaver**, and turn off **Use visualisation if playing audio** there.

It does not appear in Kodi's music visualisation list: those add-ons must be compiled C++, and this one is Python.

## Change the video

The source video is not stored in git. Put yours at `source/fireplace.mp4` and run `./build.sh [start-second]`. The loop is 6 seconds long.
