import xbmc
import xbmcgui
import xbmcaddon
import xbmcvfs
import os

addon = xbmcaddon.Addon()
addon_path = addon.getAddonInfo('path')
addon_id = addon.getAddonInfo('id')


class FireplaceScreensaver(xbmcgui.WindowXML):
    def __init__(self, *args, **kwargs):
        xbmcgui.WindowXML.__init__(self, *args, **kwargs)
        self.player = xbmc.Player()
        self.monitor = xbmc.Monitor()
        self.video_path = None
        self._setup_video()

    def _setup_video(self):
        video_path = addon.getSetting('video_path')
        if video_path and xbmcvfs.exists(video_path):
            self.video_path = video_path
        else:
            fallback = os.path.join(addon_path, 'resources', 'fireplace.mp4')
            if xbmcvfs.exists(fallback):
                self.video_path = fallback
                xbmc.log(f'[{addon_id}] Using bundled fireplace video', xbmc.LOGINFO)
            else:
                xbmc.log(f'[{addon_id}] No video found', xbmc.LOGWARNING)

    def onInit(self):
        if self.video_path:
            self.player.play(self.video_path)
            xbmc.log(f'[{addon_id}] Starting fireplace video', xbmc.LOGINFO)

    def onAction(self, action):
        if action in (xbmcgui.ACTION_NAV_BACK, xbmcgui.ACTION_PREVIOUS_MENU):
            self.close()

    def onFocus(self, control_id):
        pass

    def doModal(self):
        try:
            xbmcgui.WindowXML.doModal(self)
        finally:
            if self.player.isPlaying():
                self.player.stop()


def run_screensaver():
    screensaver = FireplaceScreensaver('screensaver.xml', addon_path, 'Default', '1080i')
    screensaver.doModal()
    del screensaver


if __name__ == '__main__':
    run_screensaver()
