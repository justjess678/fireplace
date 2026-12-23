#!/usr/bin/env python3
import xbmc
import xbmcvfs
import os
import time
from pathlib import Path

class FireplaceVisualizer(xbmc.Monitor):
    """Main visualizer class for the fireplace screensaver"""

    def __init__(self):
        super().__init__()
        self.addon_id = 'screensaver.fireplace'
        self.window = xbmcgui.Window(xbmcgui.getCurrentWindowId())

        # Settings
        self.video_path = self._get_setting('video_path')
        self.brightness = int(self._get_setting('brightness', '100'))
        self.loop_seamless = self._get_setting('loop_seamless', 'true').lower() == 'true'
        self.audio_reactive = self._get_setting('audio_reactive', 'false').lower() == 'true'
        self.brightness_sensitivity = int(self._get_setting('brightness_sensitivity', '50'))

        self.is_playing = False
        self.player = xbmc.Player()
        self.last_volume = 0

        self._initialize_video()

    def _get_addon(self):
        """Get addon instance"""
        import xbmcaddon
        return xbmcaddon.Addon(self.addon_id)

    def _get_setting(self, setting_id, default=''):
        """Safely get addon setting"""
        try:
            addon = self._get_addon()
            value = addon.getSetting(setting_id)
            return value if value else default
        except Exception as e:
            xbmc.log(f'[{self.addon_id}] Error getting setting {setting_id}: {e}', xbmc.LOGWARNING)
            return default

    def _initialize_video(self):
        """Initialize the video file"""
        if not self.video_path or not xbmcvfs.exists(self.video_path):
            xbmc.log(f'[{self.addon_id}] Video file not found: {self.video_path}', xbmc.LOGWARNING)
            # Use embedded sample video if available
            addon_path = self._get_addon().getAddonInfo('path')
            fallback_video = os.path.join(addon_path, 'resources', 'fireplace.mp4')
            if xbmcvfs.exists(fallback_video):
                self.video_path = fallback_video
                xbmc.log(f'[{self.addon_id}] Using embedded video: {fallback_video}', xbmc.LOGINFO)
            else:
                xbmc.log(f'[{self.addon_id}] No video found. Please configure video path in add-on settings.', xbmc.LOGWARNING)

    def onAbort(self):
        """Stop the visualizer when exiting"""
        if self.is_playing:
            self.player.stop()
            self.is_playing = False

    def onPlayBackStarted(self):
        """Called when playback starts"""
        self.is_playing = True
        xbmc.log(f'[{self.addon_id}] Playback started', xbmc.LOGDEBUG)

    def onPlayBackStopped(self):
        """Called when playback stops"""
        self.is_playing = False
        xbmc.log(f'[{self.addon_id}] Playback stopped', xbmc.LOGDEBUG)

    def onPlayBackEnded(self):
        """Called when playback ends"""
        self.is_playing = False
        xbmc.log(f'[{self.addon_id}] Playback ended', xbmc.LOGDEBUG)

    def run(self):
        """Main run loop for the visualizer"""
        xbmc.log(f'[{self.addon_id}] Fireplace Visualizer started', xbmc.LOGINFO)

        if not self.video_path or not xbmcvfs.exists(self.video_path):
            xbmc.log(f'[{self.addon_id}] No valid video file configured', xbmc.LOGWARNING)
            return

        # Play the video in a loop
        while not self.abortRequested():
            if xbmc.getCondVisibility('Player.Playing') or self.audio_reactive:
                # Only play if music is playing or audio reactive mode is on
                if not self.player.isPlaying():
                    self.player.play(self.video_path)
                    xbmc.log(f'[{self.addon_id}] Playing video: {self.video_path}', xbmc.LOGINFO)

                # Update brightness based on audio if audio reactive mode is enabled
                if self.audio_reactive:
                    self._update_audio_reactive()

            else:
                # Stop video if music stopped
                if self.player.isPlaying():
                    self.player.stop()

            # Sleep to prevent high CPU usage
            if self.waitForAbort(0.1):
                break

        # Cleanup
        if self.player.isPlaying():
            self.player.stop()

        xbmc.log(f'[{self.addon_id}] Fireplace Visualizer stopped', xbmc.LOGINFO)

    def _update_audio_reactive(self):
        """Update brightness based on audio levels"""
        try:
            # Get current volume
            volume = xbmc.getInfoLabel('Player.Volume')
            if volume and volume != self.last_volume:
                # Calculate brightness adjustment based on volume
                self.last_volume = volume
        except Exception as e:
            xbmc.log(f'[{self.addon_id}] Error updating audio reactive: {e}', xbmc.LOGDEBUG)


def main():
    """Entry point for the addon"""
    import xbmcgui

    try:
        visualizer = FireplaceVisualizer()
        visualizer.run()
    except Exception as e:
        xbmc.log(f'[fireplace_visualizer] Fatal error: {e}', xbmc.LOGERROR)


if __name__ == '__main__':
    main()
