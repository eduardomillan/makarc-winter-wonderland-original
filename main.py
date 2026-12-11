snowflake: Sprite = None

def on_update_interval():
    global snowflake
    snowflake = sprites.create_projectile_from_side(simplified.choose_random_image(assets.image("""
                snowflake2
                """),
            assets.image("""
                snowflake1
                """)),
        randint(-125, 125),
        0)
    snowflake.y = randint(30, 80)
game.on_update_interval(300, on_update_interval)
