import pgzrun
import random
WIDTH=1000
HEIGHT=700
levels=7
currentlevel=1
msg=""
gameover=False
gamecomplete=False
Actors=[]
TITLE="PAQUETA CRISPS"

trash=["batteryimg","bag","bottleimg","chipsimg"]





def draw():
    screen.clear()
    
    if gameover==True:
        screen.fill("black")
        screen.draw.text("GAMEOVER\n BYE BYE",center=(300,250),fontsize=50, color="red")
    elif currentlevel>levels:
        global gamecomplete
        gamecomplete=True
        screen.fill("white")
        screen.draw.text("WELL DONE", center=(300,250),fontsize=50, color="green")
    else:
        screen.blit("background",(0,0))
        screen.draw.text("your current level is"+ str (currentlevel) + "There are" + str (levels - currentlevel) + " levels left", center=(300,250),fontsize=30, color="purple" )
        for actor in Actors:
         actor.draw()






def stopanimations():
    for animation in Animations:
        if animation.running:
            animation.stop()

        
   







def createactors()  :
    images=["paperimg"]
    for i in range(currentlevel):
        item =random.choice(trash)
        images.append(item)
    for image in images:
        actor=Actor(image)
        Actors.append(actor)
    numberofgaps=currentlevel+2
    gapsize=WIDTH//numberofgaps
    number=1
    random.shuffle(Actors)
    for actor in Actors:
        actor.pos=number*gapsize,0
        number=number+1
    for actor in Actors:
        animation=animate(actor,y=HEIGHT, duration=10, on_finished=game_over)
        Animations.append(animation)

def game_over():
    global gameover
    gameover=True
def on_mouse_down(pos):
    for actor in Actors:
        if actor.collidepoint(pos):
            if actor.image=="paperimg":
                global currentlevel
                currentlevel+=1
                stopanimations()
                Animations.clear()
                Actors.clear()
                createactors()
            else:
                game_over()
                


            




    









Animations=[]













def update():
    pass


createactors()






































































pgzrun.go()