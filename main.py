import pgzrun
import random
WIDTH=1000
HEIGHT=700
levels=7
currentlevel=1
gameover=False
gamecomplete=False
Actors=[]
TITLE="PAQUETA CRISPS"

trash=["batteryimg","bag","bottleimg","chipsimg"]





def draw():
    screen.clear()
    screen.blit("background",(0,0))
    for Actor in Actors:
        Actor.draw()







def createactors()  :
    images=["paperimg"]
    for i in range(currentlevel):
        item =random.choice(trash)
        images.append(item)
    for image in images:
        actor=Actor(image)
        Actors.append(actor)












def update():
    pass


createactors()






































































pgzrun.go()