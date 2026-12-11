let snowflake : Sprite = null
game.onUpdateInterval(300, function on_update_interval() {
    
    snowflake = sprites.createProjectileFromSide(simplified.chooseRandomImage(assets.image`
                snowflake2
                `, assets.image`
                snowflake1
                `), randint(-125, 125), 0)
    snowflake.y = randint(30, 80)
})
