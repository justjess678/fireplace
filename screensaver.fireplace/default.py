import xbmc
import xbmcaddon
import xbmcgui

CLOSE_ACTIONS = (
    xbmcgui.ACTION_NAV_BACK,
    xbmcgui.ACTION_PREVIOUS_MENU,
    xbmcgui.ACTION_SELECT_ITEM,
)


class ScreensaverMonitor(xbmc.Monitor):
    def __init__(self, on_deactivated):
        super().__init__()
        self.on_deactivated = on_deactivated

    def onScreensaverDeactivated(self):
        self.on_deactivated()


class FireplaceWindow(xbmcgui.WindowXMLDialog):
    def onInit(self):
        self.monitor = ScreensaverMonitor(self.close)

    def onAction(self, action):
        if action.getId() in CLOSE_ACTIONS:
            self.close()


def main():
    launched_manually = not xbmc.getCondVisibility('System.ScreenSaverActive')
    # Otherwise the user's screensaver would cover the fire after a few idle minutes.
    if launched_manually:
        xbmc.executebuiltin('InhibitScreensaver(true)')
    try:
        path = xbmcaddon.Addon().getAddonInfo('path')
        window = FireplaceWindow('fireplace.xml', path, 'Default', '1080i')
        window.doModal()
        del window
    finally:
        if launched_manually:
            xbmc.executebuiltin('InhibitScreensaver(false)')


if __name__ == '__main__':
    main()
