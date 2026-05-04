
from gamelib import *


#backend
game = Game(1000, 600, "Sonic the Hedgehog")
bk = Image("./images/bk.jpg", game)
bk.resizeTo(game.width, game.height)
game.setBackground(bk)

start = Image("./images/title.png", game)
Sonic = Image("./images/Isthissonic.png", game)

bk2 = Image("./images/bk2.png", game)
bk2.resizeTo(game.width, game.height)

hill = Image("./images/hill.jpg", game)
hill.resizeTo(game.width, game.height)

Pixel = Image("./images/PixelFaceless1.png", game)


blood = Image("./images/BloodHill2.png", game)
blood.resizeTo(game.width, game.height)
easter = Image("./images/BloodEasterEgg.png", game)
easter.resizeTo(game.width, game.height)

animal2 = Image("./images/animal2.png", game)
animal2.setSpeed(4, -90)


death = 0

    






gaps = []
for i in range(30):
    g = Image("./images/gap1.png", game)
    if randint(0, 10) < 2:
        g = Image("./images/gap1.png", game)
        g.okay = True
        g.deadly = False
    else:
        g = Image("./images/gap2.png", game)
        g.okay = False
        g.deadly = True
    g.moveTo(randint(500, 5000), 450)
    g.resizeBy(-80)
        
        
    gaps.append(g)




tails = Animation("./images/tails_walking.png", 12, game, 427/12, 37, use_alpha = False)
tails_walking = Animation("./images/tails_walking.png", 12, game, 427/12, 37, use_alpha = False)

knuckles = Animation("./images/KnucklesStand.png", 4, game, 161/4, 50, use_alpha = False)
knuckles_walking = Animation("./images/KnucklesWalk.png", 13, game, 565/13, 49/1, use_alpha = False)


floor = Animation("images\\bar.png",3,game,700,110,frate=3)
floor.resizeTo(game.width,floor.height)
floor.moveTo(game.width/2,game.height-50)

its_me = Image("./images/sonic.png", game, use_alpha = False)

soul = Image("./images/soul.gif", game)


jumping = False
landed = False
factor = 1
f = Font(black, 40, white, "Times New Roman")
















#frontend

#Main Menu
while not game.over:
    game.processInput()
    bk.draw()
    start.draw()

    game.drawText("Press [SPACE] to play", 350, 550, f)

    if keys.Pressed[K_SPACE]:
        game.over = True
    
    


    game.update(30)
game.over = False
t = 0
#INTR0
pygame.display.set_caption("I'm not Sonic")
while not game.over:
    game.processInput()
    bk2.draw()
    Sonic.draw()

    t+=1
    if t < 60:

        game.drawText("so many souls to play with, so little time", 50, 100, f)
    elif t < 90:
        game.drawText("don't you agree, old friend?", 50, 100, f)

    elif t < 180:
        Sonic.visible = False
        pygame.display.set_caption("I see you")
        

    elif t < 210:
        game.over = True
        
        
    
    game.update(30)

game.over = False

#Hill
t = 0
game.setBackground(hill)
tails.moveTo(300, 450)
jumping = False
floor.height = 1
floor.y = game.height - 67
its_me.draw()
its_me.visible = False
pygame.display.set_caption("hill")
animal2.moveTo(250, floor.top)
while not game.over:
    game.processInput()

    t+=1
    

    game.scrollBackground("still")
    if keys.Pressed[K_LEFT]:
        game.scrollBackground("right",4)

    if keys.Pressed[K_RIGHT]:
        game.scrollBackground("left",4)

    #hill.draw()
    tails.draw()
    floor.draw()
    animal2.draw()
    animal2.move()


    
    for i in range(30):
        gaps[i].draw()

    
    
    

    

    if keys.Pressed[K_RIGHT]:
        tails.images = tails_walking.images
        #tails.x += 2
        #tails.offsetX = -25
        tails.flipV = False
        
        for i in range(30):
            gaps[i].x -= 2
        animal2.x -= 6
        
            
        
    elif keys.Pressed[K_LEFT]:
        tails.flipV = True
        tails.images = tails_walking.images
        #tails.x -= 2
        #tails.offsetX = -75
        animal2.x += 2

   
    if jumping:
        jumping = True
        landed = False
        tails.y -= 12 * factor
        factor *= .96
        if factor < 0.05:
            jumping = False
            factor = 1

    if keys.Pressed[K_SPACE] and landed and not jumping:
        jumping = True
            
    if not tails.collidedWith(floor,"rectangle"):
        tails.y += 2
    if tails.collidedWith(floor,"rectangle"):
        landed = True


    for i in range(len(gaps)):
                   
       if tails.collidedWith(gaps[i]) and gaps[i].okay:
            game.over = True
            game.score = 1
            
       if tails.collidedWith(gaps[i]) and gaps[i].deadly:
            game.over = True
            death = 1
            tails.health = 0



    if animal2.collidedWith(tails):
        game.over = True
        death = 1
        tails.health = 0
        



        








    

        
    game.update(30)

game.over = False


#falsehill
t = 0
game.setBackground(hill)
tails.moveTo(300, 450)
jumping = False
floor.height = 1
floor.y = game.height - 67
its_me.draw()
its_me.visible = False
pygame.display.set_caption("vareso phiravel ande miri thuli - S")
while not game.over and tails.health == 100:
    game.processInput()

    t+=1

    game.scrollBackground("still")
    if keys.Pressed[K_LEFT]:
        game.scrollBackground("right",4)
    if keys.Pressed[K_RIGHT]:
        game.scrollBackground("left",4)

    #hill.draw()
    tails.draw()
    floor.draw()
    Pixel.draw()
    Pixel.visible = False

    
    if keys.Pressed[K_RIGHT]:
        tails.images = tails_walking.images
        #tails.x += 2
        #tails.offsetX = -25
        tails.flipV = False
        Pixel.x -= 2
        
    elif keys.Pressed[K_LEFT]:
        tails.flipV = True
        tails.images = tails_walking.images
        #tails.x -= 2
        #tails.offsetX = -75
       

    if t < 60:
        Pixel.visible = True

    elif tails.collidedWith(Pixel):
        game.over = True

    if t < 300:
        game.over = True


        
        
    
    game.update(30)
game.over = False

#intermission
t = 0
game.setBackground(bk2)
pygame.display.set_caption("...")
while not game.over and tails.health > 0:
    game.processInput()

    bk2.draw()

    t+=1

    if t < 60:
        game.drawText("there", 50, 100, f)
    elif t < 90:
        game.drawText("will", 50, 100, f)
    elif t < 180:
        game.drawText("be", 50, 100, f)
    elif t < 300:
        game.over = True
      
        
        
        

        
    




    game.update(30)
game.over = False

#blood
t = 0
jumping = False
landed = False
floor.height = 1
floor.y = game.height - 67
game.setBackground(blood)
pygame.display.set_caption("BL00D")
knuckles.moveTo(300, 450)
knuckles.moveTo(50, 100)


while not game.over and tails.health > 0:
    game.processInput()


    

    game.scrollBackground("still")
    if keys.Pressed[K_LEFT]:
        game.scrollBackground("right",4)

    if keys.Pressed[K_RIGHT]:
        game.scrollBackground("left",4)
    blood.draw()
    knuckles.draw()
   
    floor.draw()
    animal2.draw()
    animal2.move()

    for i in range(30):
        gaps[i].draw()

        
    if keys.Pressed[K_RIGHT]:
        knuckles.images = knuckles_walking.images
        #knuckles.x += 2
        #tails.offsetX = -25


        knuckles.flipV = False
        for i in range(30):
            gaps[i].x -= 2
        animal2.x -= 6
  
            
        
    elif keys.Pressed[K_LEFT]:
        knuckles.flipV = True
        knuckles.images = knuckles_walking.images
        #knuckles.x -= 2
        #tails.offsetX = -75

    if jumping:
        jumping = True
        landed = False
        knuckles.y -= 12 * factor
        factor *= .96
        if factor < 0.05:
            jumping = False
            factor = 1

    if keys.Pressed[K_SPACE] and landed and not jumping:
        jumping = True
            
    if not knuckles.collidedWith(floor,"rectangle"):
        knuckles.y += 2
    if knuckles.collidedWith(floor,"rectangle"):
        landed = True

        

    for i in range(len(gaps)):
                   
       if knuckles.collidedWith(gaps[i]) and gaps[i].okay:
            game.over = True
            game.score +=1
    if knuckles.collidedWith(gaps[i]) and gaps[i].deadly:
        death = 1
        knuckles.health = 0
        game.over = True
    if animal2.collidedWith(knuckles):
        game.over = True
        death = 1
        tails.health = 0
        
        
        
    

    

    game.update(30)
game.over = False
t = 0
game.setBackground(bk2)
pygame.display.set_caption("so gullible")
while not game.over and tails.health == 100 and knuckles.health == 100:
    game.processInput()

    t+=1

    bk2.draw()

    soul.draw()
    if t <= 30:
        game.drawText("nobody came for me. YOU WIN!!!!!! Press Space to Leave", 50, 100, f)

    if keys.Pressed[K_SPACE]:
        game.over = True


    


    

    

    game.update(30)
game.over = False

game.setBackground(bk2)
while not game.over and tails.health <= 0 or knuckles.health <= 0:
    game.processInput()

    bk2.draw()

    

    game.drawText("GAME OVER!!!!!!!!!!!!!!!!!! [PRESS SPACE TO QUIT]", 50, 100, f)

    if keys.Pressed[K_SPACE]:
        game.over = True

    



    game.update(30)
game.quit()



    



    

    
