"""OPERATION: PHANTOM — entry point.

Run from the project folder:

    python main.py

Optional flags (for testing and marking):
    --windowed      force a window even if Settings say fullscreen
    --size WxH      window size, e.g. --size 1600x900
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from ursina import Ursina, application, window, color  # noqa: E402

from game import config  # noqa: E402


def parse_size(argv):
    # Grab the optional "--size WxH" flag if passed, otherwise fall back to 1600x900
    if "--size" in argv:
        try:
            w, h = argv[argv.index("--size") + 1].lower().split("x")
            return int(w), int(h)
        except (IndexError, ValueError):
            pass
    return 1600, 900


def main():
    size = parse_size(sys.argv)
    # Boot the Ursina window in clean player mode (no dev overlay or default exit button)
    app = Ursina(title=config.GAME_TITLE, size=size, development_mode=False, borderless=False,
                 vsync=True, fullscreen=False)
    application.asset_folder = ROOT          # asset paths resolve from the project root
    window.color = color.rgb(0.02, 0.03, 0.05)
    window.exit_button.visible = False
    window.fps_counter.enabled = "--fps" in sys.argv
    if hasattr(window, "cog_button"):
        window.cog_button.enabled = False

    # Spin up the game manager, which loads settings/saves and opens the main menu
    from game.manager import GameManager
    manager = GameManager()
    # Let the --windowed flag override a saved fullscreen preference for quick testing
    if "--windowed" in sys.argv:
        manager.settings.fullscreen = False
        window.fullscreen = False
    app.run()


if __name__ == "__main__":
    main()
