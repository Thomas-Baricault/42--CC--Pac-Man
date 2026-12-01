from argparse import ArgumentParser
from contextlib import redirect_stdout
from pydantic import ValidationError
from sys import exit, stderr

with redirect_stdout(None):
    from src.assets import Font, Sprite, SpriteSheet
    from src.models import Config, Highscores
    from src.ui import Window
    from src.game import Cheat


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("config_file")
    parser.add_argument("--cheat", action="store_true")
    args = parser.parse_args()
    try:
        Config.from_file(args.config_file)
        Cheat.init(args.cheat)
        Highscores.from_file(Config.get().highscores_file_path)
        window = Window()
        Font.register("small_font", Font("assets/small_font.png", (5, 7)))
        Font.register("retro_font", Font("assets/retro_font.png", (7, 8)))
        Font.register("pacman_font", Font("assets/pacman_font.png", (20, 20)))
        Sprite.register("42", Sprite("assets/42.png"))
        Sprite.register("icon", Sprite("assets/icon.png"))
        Sprite.register("logo", Sprite("assets/logo.png"))
        SpriteSheet.register("characters",
                             SpriteSheet("assets/characters.png", (16, 16)))
        SpriteSheet.register("environment",
                             SpriteSheet("assets/environment.png", (16, 16)))
        SpriteSheet.register("box", SpriteSheet("assets/box.png", (12, 12)))
        window.run()
    except KeyboardInterrupt:
        print("Interrupted", file=stderr)
        exit(1)
    except ValidationError as e:
        for field in e.errors():
            loc = field["loc"][0]
            msg = field["msg"]
            print(f"Error: in {e.title}: '{loc}', {msg}",
                  file=stderr)
        exit(1)
    except Exception as e:
        print(f"Error: {e}", file=stderr)
        exit(1)
