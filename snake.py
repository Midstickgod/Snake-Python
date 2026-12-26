import pygame
from random import randint
import math
import coda
import modes
from webbrowser import open as webOpen
#from pygame.locals import *
pygame.init()

#My desktop size: (1536, 864)
#Settings - Can customise*

#By looking at the code you get the privilage of playing death mode

mode = "normalMode" #normalMode, deathMode, speedMode

settings = {
    "mode": modes.modes[mode]["mode"],
    "scaleFactor": 35,
    "gridSize": modes.modes[mode]["gridSize"],
    "ogGridSize": modes.modes[mode]["gridSize"],
    "gridColours": modes.modes[mode]["gridColours"],
    "windowSize": (1000, 600),
    "bgColour": modes.modes[mode]["bgColour"],
    "playerColour": modes.modes[mode]["playerColour"],
    "playerSpeed": modes.modes[mode]["playerSpeed"],
    "FPS": 20,
    "snakeLength": 5,
    "appleColours": [pygame.Color("#ff0000"), pygame.Color("#ffff00"), pygame.Color("#ff00ff"), pygame.Color("#ff1100")],#DEPRECATED
    "song": modes.modes[mode]["song"],
    "appleNum": modes.modes[mode]["appleNum"],
}

class Snake:
    def __init__(self, colour, controls, name, startCoords, startDir, mode):
        self.name = name
        self.colour = colour
        if not controls:
            self.controls = ["scrumdiddlyumptious", "scrumdiddlyumptious", "scrumdiddlyumptious", "scrumdiddlyumptious"]
        else:
            self.controls = controls
        self.dir = startDir
        self.points = 0
        self.dead = False
        self.canIncreaseGrid = True
        self.length = settings["snakeLength"]
        self.coords = [startCoords[0], startCoords[1]]#Head coords
        self.updateTime = 0
        self.mode = mode #0 = Human, 1 = Easy ai, 2 = Medium ai, 3 = Hard ai

        #Builds snake - By default it starts at length 5
        self.fullCoords = []
        if self.dir == 0:#When theres multiplayer, there are multiple different directions the snake can be facing
            for i in range(self.length - 1, -1, -1):
                self.fullCoords.append([startCoords[0], startCoords[1]+i])
        elif self.dir == 1:
            for i in range(self.length - 1, -1, -1):
                self.fullCoords.append([startCoords[0]+i, startCoords[1]])
        elif self.dir == 2:
            for i in range(self.length - 1, -1, -1):
                self.fullCoords.append([startCoords[0], startCoords[1]-i])
        elif self.dir == 3:
            for i in range(self.length - 1, -1, -1):
                self.fullCoords.append([startCoords[0]-i, startCoords[1]])

        #Makes the head brighter than the rest of the body
        brightnessFactor = 1.5
        self.headColour = pygame.Color(0, 0, 0)
        self.headColour.r = min(int(self.colour.r * brightnessFactor), 255)
        self.headColour.g = min(int(self.colour.g * brightnessFactor), 255)
        self.headColour.b = min(int(self.colour.b * brightnessFactor), 255)
        self.canChangeDir = False
             
    def drawSelf(self):
        for i in self.fullCoords:
            if self.fullCoords.index(i) == len(self.fullCoords) - 1:#Head has a lighter colour than body
                pygame.draw.rect(surface, self.headColour, pygame.Rect(gridAlignment[0] + i[0]*settings["scaleFactor"] ,gridAlignment[1] + i[1]*settings["scaleFactor"], settings["scaleFactor"], settings["scaleFactor"]))
            else:
                pygame.draw.rect(surface, self.colour, pygame.Rect(gridAlignment[0] + i[0]*settings["scaleFactor"] ,gridAlignment[1] + i[1]*settings["scaleFactor"], settings["scaleFactor"], settings["scaleFactor"]))
    def getNearestApple(self):
        smallestDistance = 999
        nearestApple = 0
        for apple in apples:
            distance = math.sqrt((self.coords[0] - apple.coords[0]) ** 2 + (self.coords[1] - apple.coords[1]) ** 2)
            if distance < smallestDistance:
                smallestDistance = distance
                nearestApple = apple
        return nearestApple
    def update(self):
        nextDir = -1
        if self.mode == 1: #Easy AI - I've given up on the AI bro
            if (self.dir == 0 and self.coords[1] == 0) or (self.dir == 1 and self.coords[0] == 0) or (self.dir == 2 and self.coords[1] == settings["gridSize"] - 1) or (self.dir == 3 and self.coords[0] == settings["gridSize"] - 1):
                nextDir = randint(1, 5)
                if nextDir > 3:
                    self.dir -= 1
                elif nextDir > 1:
                    self.dir += 1
            if nextDir == -1:
                nextDir = randint(1, 5)
                if nextDir > 3:
                    if nextDir == 4:
                        self.dir += 1
                    else:
                        self.dir -= 1

        if self.mode == 2 or self.mode == 3: #ai
            if (self.dir == 0 and self.coords[1] == 0) or (self.dir == 1 and self.coords[0] == 0) or (self.dir == 2 and self.coords[1] == settings["gridSize"] - 1) or (self.dir == 3 and self.coords[0] == settings["gridSize"] - 1):
                nextDir = randint(1, 4)
                if nextDir > 2:
                    self.dir -= 1
                else:
                    self.dir += 1
            if nextDir == -1:
                print([self.getNearestApple().coords[0] - self.coords[0], self.getNearestApple().coords[1] - self.coords[1]])
                nearestAppleCoords = self.getNearestApple().coords
                if nearestAppleCoords[0] == self.coords[0]:
                    if nearestAppleCoords[1] > self.coords[1]:
                        nextDir = randint(1, 2)
                        if nextDir != 3: 
                            if self.dir != 0:
                                self.dir == 2
                            else:
                                if nextDir == 1:
                                    self.dir += 1
                                else:
                                    self.dir -= 1
                    else:
                        nextDir = randint(1, 2)
                        if nextDir != 3:
                            if self.dir != 2:
                                self.dir == 0
                            else:
                                if nextDir == 1:
                                    self.dir += 1
                                else:
                                    self.dir -= 1

                elif nearestAppleCoords[0] > self.coords[0]:
                    nextDir = randint(1, 2)
                    if nextDir != 3:
                        if self.dir != 1:
                            self.dir == 3
                        else:
                            if nextDir == 1:
                                self.dir += 1
                            else:
                                self.dir -= 1
                else:
                    nextDir = randint(1, 2)
                    if nextDir != 3:
                        if self.dir != 3:
                            self.dir == 1
                        else:
                            if nextDir == 1:
                                self.dir += 1
                            else:
                                self.dir -= 1
                self.dir = self.dir % 4
                """nextCoords = self.coords
                if self.dir == 0:
                    nextCoords[1] -= 1
                elif self.dir == 1:
                    nextCoords[0] -= 1
                elif self.dir == 2:
                    nextCoords[1] += 1
                elif self.dir == 3:
                    nextCoords[0] += 1
                for snake in snakes:
                    if snake == self:
                        for i in range(len(self.fullCoords)):
                            if self.fullCoords[i] == self.coords and i != len(self.fullCoords) - 1:
                                nextDir = randint(1, 5)
                                if nextDir > 3:
                                    self.dir += 1
                                elif nextDir > 1:
                                    self.dir -= 1
                                break
                    for coords in snake.fullCoords:
                        if self.coords == snake.fullCoords:
                            nextDir = randint(1, 5)
                            if nextDir > 3:
                                self.dir += 1
                            elif nextDir > 1:
                                self.dir -= 1
                            break"""

        self.dir = self.dir % 4

        if self.dead:
            return
        
        if self.dir == 0: #Up
            if self.coords[1] != 0:#If the coords are 0 the snake is about to go into the wall and similarly with all 4 other directions
                self.coords[1] -= 1#Head coords move upwards
            else:#Moving into wall
                self.dead = True
        elif self.dir == 1: #Left
            if self.coords[0] != 0:
                self.coords[0] -= 1
            else:
                self.dead = True
        elif self.dir == 2: #Down
            if self.coords[1] != settings["gridSize"] - 1:#Lists start indexing at 0 so gridSize - 1 is the last cell
                self.coords[1] += 1
            else:
                self.dead = True
        elif self.dir == 3: #Right
            if self.coords[0] != settings["gridSize"] - 1:
                self.coords[0] += 1
            else:
                self.dead = True
        
        self.fullCoords.append([self.coords[0], self.coords[1]])#Snake moves by adding the head to the back and deleting the end(I did it with append so the head of the snake is at the back)
        self.fullCoords.pop(0)#Removes the first element of the list of snake coords - This makes the snake look like it's moving

        #Snake dies if it collides with itself
        if self.fullCoords.count(self.coords) != 1:#Snake collided with self(fullCoords already contains headcoords to counts for if it appears twice)
            self.dead = True

        #If a snake collides with another snake, it dies
        for snake in snakes:
            if snake == self:#The snakes probably collided with itself EDIT: tf that supposed to mean bro
                continue
            for coords in snake.fullCoords:
                if self.coords == coords:#If the snake collides with another snake the head coords will be the first coords to collide
                    self.dead = True

        #Apples
        for apple in apples:
            if apple.coords[0] == self.coords[0] and apple.coords[1] == self.coords[1]:#Head of snake is on an apple
                
                #Adds cell to snake
                if apple.type == 0: #Increases length by 1
                    self.fullCoords.insert(0, self.fullCoords[0].copy())
                    self.length += 1
                    self.points += 1
                elif apple.type == 1: #Increases length by 2
                    self.fullCoords.insert(0, self.fullCoords[0].copy())
                    self.fullCoords.insert(0, self.fullCoords[0].copy())
                    self.length += 2
                    self.points += 3
                elif apple.type == 2: #Increase length by 3
                    self.fullCoords.insert(0, self.fullCoords[0].copy())
                    self.fullCoords.insert(0, self.fullCoords[0].copy())
                    self.fullCoords.insert(0, self.fullCoords[0].copy())
                    self.length += 3
                    self.points += 5
                elif apple.type == 3: #Increases length by 5
                    self.fullCoords.insert(0, self.fullCoords[0].copy())
                    self.fullCoords.insert(0, self.fullCoords[0].copy())
                    self.fullCoords.insert(0, self.fullCoords[0].copy())
                    self.fullCoords.insert(0, self.fullCoords[0].copy())
                    self.fullCoords.insert(0, self.fullCoords[0].copy())
                    self.length += 5
                    self.points += 10
                apple.new() #Makes new apple

                #Increase grid - I think you shouldn't be able to die on snake if you play perfectly because I feel like part of the fun of it is that you can have an arbitrary high score and try and beat it
                if (self.length % 35 <= 4 and self.canIncreaseGrid and mode == "singlePlayer" and settings["mode"] == "deathMode"):#Increases grid size when snake gets large enough because in death mode the grid is quite small
                    addGrid()                                                                                          #35 is on purpose because the grid size in theory grows faster than the player size so if you plot it onto desmos then 19 is the largest time such that it's possible for the grid size to run off to infinity before the player fills up the grid https://www.desmos.com/calculator/jertkyldc7
                    self.canIncreaseGrid = False#This is to stop the grid from increasing once - A little bit of a shame that I have to sacrafice a whole variable for this but there you go
                if (self.length % 35 > 4):#4 because the most you can gain with 1 apple is 5 so even if you get that you can't increase it twice
                    self.canIncreaseGrid = True

class Apple:
    def __init__(self):
        self.type = -1 #0 = Normal, 1 point; 1 = Golden apple, 2 points; 2 = God apple, 3 points; 3 = super apple, 5 points
        self.coords = -1
        self.createApple()
    def createApple(self):
        rng = randint(0, 5)#Apple is random
        if rng == 5: #20% chance of it being god apple
            self.type = 2
        elif rng % 2 == 0: #40% chance of being golden apple
            self.type = 1
        else:
            self.type = 0 #Roughly 40% chance of being normal apple - Technically 38.7% chance because a normal apple can be a god apple
        if self.type == 1 and randint(0, 29) == 29: #A normal apple has a 1 in 30 chance of turning into a god apple - 1.33%  chance overall although I suspect there's a bug making them more common
            self.type = 3 #1 in 10 chance of apple being super, 5 points
        flag = True
        while flag:#If the apple is in the same coords as another apple or a snake, it chooses a new place until it finds a valid position
            self.coords = (randint(0, settings["gridSize"] - 1), randint(0, settings["gridSize"] - 1)) #Chooses a random position on the grid
            flag = False

            for snake in snakes:#Checks if the position is already covered by a snake
                for cellCoords in snake.fullCoords:
                    if (cellCoords[0], cellCoords[1]) == self.coords:
                        flag = True #If the snake is covering up the entire board, then the game crashes which I think is an amazing way to end it although impossible in death mode
            
            for apple in apples:#Checks if the position is already covered by an apple
                if apple == self:
                    continue
                if (apple.coords[0], apple.coords[1]) == self.coords:
                    flag = True
                    
    def drawSelf(self):#Minecraft apples
        if self.type == 0 or self.type == 3:#Super apple has the same texture as normal apple
            surface.blit(normalApple, (gridAlignment[0] + self.coords[0]*settings["scaleFactor"], gridAlignment[1] + self.coords[1]*settings["scaleFactor"]))
        elif self.type == 1:#Golden apple
            surface.blit(goldenApple, (gridAlignment[0] + self.coords[0]*settings["scaleFactor"], gridAlignment[1] + self.coords[1]*settings["scaleFactor"]))
        elif self.type == 2:#Enchanted golden/notch/god apple
            surface.blit(godApple, (gridAlignment[0] + self.coords[0]*settings["scaleFactor"], gridAlignment[1] + self.coords[1]*settings["scaleFactor"]))
        #pygame.draw.rect(surface, settings["appleColours"][self.type], pygame.Rect(gridAlignment[0] + self.coords[0]*settings["scaleFactor"], gridAlignment[1] + self.coords[1]*settings["scaleFactor"], settings["scaleFactor"], settings["scaleFactor"]))
    def new(self):
        if self.type == 3:#Super apple players different sound effect when eaten(so you know when you've eaten a super apple)
            pygame.mixer.Sound.play(superAppleEaten)
        else:
            pygame.mixer.Sound.play(appleEaten)
        self.createApple()#Always 3 apple at any given time

class tile:#I don't really think I need to make this a class
    def __init__(self, coords):
        self.coords = coords
        self.colour = settings["gridColours"][sum(coords) % 2]#Makes it a checkerboard pattern - Kinda fun to play around with although not that by default it only chooses the first 2 bc % 2
    def drawSelf(self):
        pygame.draw.rect(surface, self.colour, pygame.Rect(gridAlignment[0] + self.coords[0]*settings["scaleFactor"], gridAlignment[1] + self.coords[1]*settings["scaleFactor"], settings["scaleFactor"], settings["scaleFactor"]))

class CB:#Caption box - Tells you the score and length of each snake whilst playing(although you can just pause)
    #No init
    def drawSelf(self):
        #Transparent
        shape_surf = pygame.Surface((settings["windowSize"][0] // 3, settings["windowSize"][1] // 3), pygame.SRCALPHA)
        pygame.draw.rect(shape_surf, "#000000aa", shape_surf.get_rect())
        surface.blit(shape_surf, (0, 0))

        #Points and length
        if settings["mode"] == "deathMode":#Red in deathmode
            text = calibri.render("Snakes:", False, "#880000")
            surface.blit(text, (settings["windowSize"][0] // 30, 30 * 1.05))
            for i in range(len(snakes)):#Info for each snake
                text = calibri.render(f"{snakes[i].name}: {snakes[i].points} points, {snakes[i].length} long", False, "#880000")
                surface.blit(text, (settings["windowSize"][0] // 30, 30 * (i+2) * 1.05))#30 is font-size
        else:
            text = calibri.render("Snakes:", False, "white")
            surface.blit(text, (settings["windowSize"][0] // 30, 30 * 1.05))
            for i in range(len(snakes)):
                text = calibri.render(f"{snakes[i].name}: {snakes[i].points} points, {snakes[i].length} long", False, "white")
                surface.blit(text, (settings["windowSize"][0] // 30, 30 * (i+2) * 1.05))#30 is font-size

#Scenes / Screens
#Basically just whenever I want something that doesn't require any user input
#Look it it if you dare... I ain't commenting that EDIT: ye no

def startScreen():
    if settings["mode"] == "deathMode":
        surface.fill("black")
        #Text
        text = calibriLarge.render("-Snake-", False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] / 5))
        text = calibri.render("Press space to start", False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 2 / 5))
        #Controls
        text = calibri.render("Space to start game", False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 7 / 10))
        text = calibri.render("P to pause game", False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 7 / 10 + 30))
        text = calibri.render("M to mute audio", False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 7 / 10 + 60))
        #Players
        pygame.draw.rect(surface, "#880000", pygame.Rect(settings["windowSize"][0] / 5 - settings["windowSize"][0] / 10, settings["windowSize"][1] / 2 - settings["windowSize"][1] / 16, settings["windowSize"][0] / 5, settings["windowSize"][1] / 8), 10)
        text = calibri.render("Larry", False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0] - settings["windowSize"][0] / 2 + settings["windowSize"][0] / 5, text.get_rect(center = surface.get_rect().center)[1] - 15))
        pygame.draw.rect(surface, "#880000", pygame.Rect(settings["windowSize"][0] * 4 / 5 - settings["windowSize"][0] / 10, settings["windowSize"][1] / 2 - settings["windowSize"][1] / 16, settings["windowSize"][0] / 5, settings["windowSize"][1] / 8), 10)
        text = calibri.render("Garry", False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0] - settings["windowSize"][0] / 2 + settings["windowSize"][0] * 4 / 5, text.get_rect(center = surface.get_rect().center)[1] - 15))
        pygame.draw.rect(surface, "#880000", pygame.Rect(settings["windowSize"][0] / 5 - settings["windowSize"][0] / 10, settings["windowSize"][1] * 3 / 4 - settings["windowSize"][1] / 16, settings["windowSize"][0] / 5, settings["windowSize"][1] / 8), 10)
        text = calibri.render("Barry", False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0] - settings["windowSize"][0] / 2 + settings["windowSize"][0] / 5, text.get_rect(center = surface.get_rect().center)[1] + settings["windowSize"][1] / 4 - 15))
        pygame.draw.rect(surface, "#880000", pygame.Rect(settings["windowSize"][0] * 4 / 5 - settings["windowSize"][0] / 10, settings["windowSize"][1] * 3 / 4 - settings["windowSize"][1] / 16, settings["windowSize"][0] / 5, settings["windowSize"][1] / 8), 10)
        text = calibri.render("Harry", False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0] - settings["windowSize"][0] / 2 + settings["windowSize"][0] * 4 / 5, text.get_rect(center = surface.get_rect().center)[1] + settings["windowSize"][1] / 4 - 15))
        #Controller
        for controller in range(len(snakeControllers)):
            if snakeControllers[controller] == 0:
                text = calibri.render("None", False, "#880000")
            elif snakeControllers[controller] == 1:
                text = calibri.render("Human", False, "#880000")
            elif snakeControllers[controller] == 2:
                text = calibri.render("Easy AI", False, "#880000")
            elif snakeControllers[controller] == 3:
                text = calibri.render("Medium AI", False, "#880000")
            elif snakeControllers[controller] == 4:
                text = calibri.render("Hard AI", False, "#880000")
            if controller == 0:
                surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0] - settings["windowSize"][0] / 2 + settings["windowSize"][0] / 5, text.get_rect(center = surface.get_rect().center)[1] + 15))
            elif controller == 1:
                surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0] - settings["windowSize"][0] / 2 + settings["windowSize"][0] * 4 / 5, text.get_rect(center = surface.get_rect().center)[1] + 15))
            elif controller == 2:
                surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0] - settings["windowSize"][0] / 2 + settings["windowSize"][0] / 5, text.get_rect(center = surface.get_rect().center)[1] + settings["windowSize"][1] / 4 + 15))
            elif controller == 3:
                surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0] - settings["windowSize"][0] / 2 + settings["windowSize"][0] * 4 / 5, text.get_rect(center = surface.get_rect().center)[1] + settings["windowSize"][1] / 4 + 15))

    else:
        surface.fill("black")
        #Text
        text = calibriLarge.render("-Snake-", False, "#008800")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] / 5))
        text = calibri.render("Press space to start", False, "#008800")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 2 / 5))
        #Controls
        text = calibri.render("Space to start game", False, "#008800")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 7 / 10))
        text = calibri.render("P to pause game", False, "#008800")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 7 / 10 + 30))
        text = calibri.render("M to mute audio", False, "#008800")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 7 / 10 + 60))
        #Players
        pygame.draw.rect(surface, "#008800", pygame.Rect(settings["windowSize"][0] / 5 - settings["windowSize"][0] / 10, settings["windowSize"][1] / 2 - settings["windowSize"][1] / 16, settings["windowSize"][0] / 5, settings["windowSize"][1] / 8), 10)
        text = calibri.render("Larry", False, "#008800")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0] - settings["windowSize"][0] / 2 + settings["windowSize"][0] / 5, text.get_rect(center = surface.get_rect().center)[1] - 15))
        pygame.draw.rect(surface, "#008800", pygame.Rect(settings["windowSize"][0] * 4 / 5 - settings["windowSize"][0] / 10, settings["windowSize"][1] / 2 - settings["windowSize"][1] / 16, settings["windowSize"][0] / 5, settings["windowSize"][1] / 8), 10)
        text = calibri.render("Garry", False, "#008800")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0] - settings["windowSize"][0] / 2 + settings["windowSize"][0] * 4 / 5, text.get_rect(center = surface.get_rect().center)[1] - 15))
        pygame.draw.rect(surface, "#008800", pygame.Rect(settings["windowSize"][0] / 5 - settings["windowSize"][0] / 10, settings["windowSize"][1] * 3 / 4 - settings["windowSize"][1] / 16, settings["windowSize"][0] / 5, settings["windowSize"][1] / 8), 10)
        text = calibri.render("Barry", False, "#008800")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0] - settings["windowSize"][0] / 2 + settings["windowSize"][0] / 5, text.get_rect(center = surface.get_rect().center)[1] + settings["windowSize"][1] / 4 - 15))
        pygame.draw.rect(surface, "#008800", pygame.Rect(settings["windowSize"][0] * 4 / 5 - settings["windowSize"][0] / 10, settings["windowSize"][1] * 3 / 4 - settings["windowSize"][1] / 16, settings["windowSize"][0] / 5, settings["windowSize"][1] / 8), 10)
        text = calibri.render("Harry", False, "#008800")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0] - settings["windowSize"][0] / 2 + settings["windowSize"][0] * 4 / 5, text.get_rect(center = surface.get_rect().center)[1] + settings["windowSize"][1] / 4 - 15))
        #Controller
        for controller in range(len(snakeControllers)):
            if snakeControllers[controller] == 0:
                text = calibri.render("None", False, "#008800")
            elif snakeControllers[controller] == 1:
                text = calibri.render("Human", False, "#008800")
            elif snakeControllers[controller] == 2:
                text = calibri.render("Easy AI", False, "#008800")
            elif snakeControllers[controller] == 3:
                text = calibri.render("Medium AI", False, "#008800")
            elif snakeControllers[controller] == 4:
                text = calibri.render("Hard AI", False, "#008800")
            if controller == 0:
                surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0] - settings["windowSize"][0] / 2 + settings["windowSize"][0] / 5, text.get_rect(center = surface.get_rect().center)[1] + 10))
            elif controller == 1:
                surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0] - settings["windowSize"][0] / 2 + settings["windowSize"][0] * 4 / 5, text.get_rect(center = surface.get_rect().center)[1] + 10))
            elif controller == 2:
                surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0] - settings["windowSize"][0] / 2 + settings["windowSize"][0] / 5, text.get_rect(center = surface.get_rect().center)[1] + settings["windowSize"][1] / 4 + 10))
            elif controller == 3:
                surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0] - settings["windowSize"][0] / 2 + settings["windowSize"][0] * 4 / 5, text.get_rect(center = surface.get_rect().center)[1] + settings["windowSize"][1] / 4 + 10))
def pausedScreen():
    #Transparent screen
    shape_surf = pygame.Surface(settings["windowSize"], pygame.SRCALPHA)
    pygame.draw.rect(shape_surf, "#000000aa", shape_surf.get_rect())
    surface.blit(shape_surf, (0, 0))
    if settings["mode"] == "deathMode":
        #Text
        text = calibriLarge.render("-Game paused-", False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] / 5))
        #Points
        if mode == "singlePlayer":
            displayText = "Points:" + str(snakes[0].points)
            text = calibri.render(displayText, False, "#880000")
            surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 2 / 5))
        else:
            for i in range(len(snakes)):
                text = calibri.render(f"{snakes[i].name}: {snakes[i].points} points", False, "white")
                surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 2 / 5 + (i * 30 * 1.05)))#30 is font-size

    else:
        #Text
        text = calibriLarge.render("-Game paused-", False, "white")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] / 5))
        #Points
        if mode == "singlePlayer":
            displayText = "Points:" + str(snakes[0].points)
            text = calibri.render(displayText, False, "white")
            surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 2 / 5))
        else:
            for i in range(len(snakes)):
                text = calibri.render(f"{snakes[i].name}: {snakes[i].points} points", False, "white")
                surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 2 / 5 + (i * 30 * 1.05)))#30 is font-size
def singlePlayerDeadScreen():
    pygame.mixer.music.pause()
    #Transparent screen
    shape_surf = pygame.Surface(settings["windowSize"], pygame.SRCALPHA)
    pygame.draw.rect(shape_surf, "#000000aa", shape_surf.get_rect())
    surface.blit(shape_surf, (0, 0))
    if settings["mode"] == "deathMode":
        #Text
        text = calibriLarge.render("-You died!-", False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] / 5))
        text = calibri.render("Press space to start again", False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 4 / 5))
        #Points
        for i in range(len(snakes)):
            text = calibri.render(f"{snakes[i].name}: {snakes[i].points} points", False, "#880000")
            surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 2 / 5 + (i * 30 * 1.05)))#30 is font size

    else:
        #Text
        text = calibriLarge.render("-You died!-", False, "white")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] / 5))
        text = calibri.render("Press space to start again", False, "white")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 4 / 5))
        #Points
        for i in range(len(snakes)):
            text = calibri.render(f"{snakes[i].name}: {snakes[i].points} points", False, "white")
            surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 2 / 5 + (i * 30 * 1.05)))#30 is font size
def winScreen(snake):#For multiplayer
    #Transparent screen
    shape_surf = pygame.Surface(settings["windowSize"], pygame.SRCALPHA)
    pygame.draw.rect(shape_surf, "#000000aa", shape_surf.get_rect())
    surface.blit(shape_surf, (0, 0))
    if settings["mode"] == "deathMode":
        #Text
        text = calibriLarge.render(f"{snake.name} has won the game!", False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] / 5))
        text = calibri.render("Press space to start again", False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 3 / 5))
        #Points
        displayText = "Final points:" + str(snakes[0].points)
        text = calibri.render(displayText, False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 2 / 5))

    else:
        #Text
        text = calibriLarge.render(f"{snake.name} has won the game!", False, "white")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] / 5))
        text = calibri.render("Press space to start again", False, "white")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 3 / 5))
        #Points
        displayText = "Final points:" + str(snakes[0].points)
        text = calibri.render(displayText, False, "white")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 2 / 5))
def NOTaDrawScreen():
    #Transparent screen
    shape_surf = pygame.Surface(settings["windowSize"], pygame.SRCALPHA)
    pygame.draw.rect(shape_surf, "#000000aa", shape_surf.get_rect())
    surface.blit(shape_surf, (0, 0))
    if settings["mode"] == "deathMode":
        #Text
        text = calibri.render("Winner is person who wins at chess", False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 1 / 5))
        text = calibri.render("If draw, winner is person who best rubix's the cube", False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 3 / 10))
        text = calibri.render("There is no drawing in this game. There is only the winner, and the people who fail to see that there is no drawing in this game. There is only the winner, and the people who fail to see that there is no drawing in this game. There is only the winner, and the people who fail to see that there is no drawing in this game. There is only the winner, and the people who fail to see that", False, "#880000")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 4 / 5))

    else:
        #Text
        text = calibri.render("Winner is person who wins at chess", False, "white")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 1 / 5))
        text = calibri.render("If draw, winner is person who best rubix's the cube", False, "white")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 3 / 10))
        text = calibri.render("There is no drawing in this game. There is only the winner, and the people who fail to see that there is no drawing in this game. There is only the winner, and the people who fail to see that there is no drawing in this game. There is only the winner, and the people who fail to see that there is no drawing in this game. There is only the winner, and the people who fail to see that", False, "white")
        surface.blit(text, (text.get_rect(center = surface.get_rect().center)[0], settings["windowSize"][1] * 4 / 5))

#Setup start
def start():
    settings["gridSize"] = settings["ogGridSize"]
    global grid
    grid = []
    for i in range(settings["gridSize"]):
            yList = []
            for j in range(settings["gridSize"]):
                yList.append(tile((j, i)))
            grid.append(yList)

    #Offset for the squares on the grid to centre them on the screen
    global gridAlignment
    gridAlignment = ((settings["windowSize"][0] - settings["scaleFactor"]*settings["gridSize"]) // 2, (settings["windowSize"][1] - settings["scaleFactor"]*settings["gridSize"]) // 2)

    #Sets up the snakes(players)
    #Look here to check controls
    global snakes
    snakes = []
    if snakeControllers[0]:
        if snakeControllers[0] > 1:
            snakes.append(Snake(settings["playerColour"][0], False, "Larry", (settings["snakeLength"] + 1, 1), 3, snakeControllers[0] - 1))
        else:
            snakes.append(Snake(settings["playerColour"][0], ["w", "a", "s", "d"], "Larry", (settings["snakeLength"] + 1, 1), 3, 0))
    if snakeControllers[1]:
        if snakeControllers[1] > 1:
            snakes.append(Snake(settings["playerColour"][1], False, "Garry", (settings["gridSize"] - 2, settings["snakeLength"] + 1), 2, snakeControllers[1] - 1))
        else:
            snakes.append(Snake(settings["playerColour"][1], ["up", "left", "down", "right"], "Garry", (settings["gridSize"] - 2, settings["snakeLength"] + 1), 2, 0))
    if snakeControllers[2]:
        if snakeControllers[2] > 1:
            snakes.append(Snake(settings["playerColour"][2], False, "Barry", (settings["gridSize"] - settings["snakeLength"] - 2, settings["gridSize"] - 2), 1, snakeControllers[2] - 1))
        else:
            snakes.append(Snake(settings["playerColour"][2], ["[8]", "[4]", "[5]", "[6]"], "Barry", (settings["gridSize"] - settings["snakeLength"] - 2, settings["gridSize"] - 2), 1, 0))
    if snakeControllers[3]:
        if snakeControllers[3] > 1:
            snakes.append(Snake(settings["playerColour"][3], False, "Harry", (1, settings["gridSize"] - settings["snakeLength"] - 2), 0, snakeControllers[3] - 1))
        else:
            snakes.append(Snake(settings["playerColour"][3], ["i", "j", "k", "l"], "Harry", (1, settings["gridSize"] - settings["snakeLength"] - 2), 0, 0))
    
    global mode
    if len(snakes) <= 1:#Smaller so it doesn't crash if you decide to select 0 players - Still doesn't really work though
        mode = "singlePlayer"
    else:
        mode = "multiPlayer"

    global apples
    apples = []#sets up apples - Always 3
    for i in range(settings["appleNum"]):
        apples.append(Apple())

    global startTime
    startTime = pygame.time.get_ticks()
    global totalPauseTime
    totalPauseTime = 0
    pygame.mixer.music.play(-1)
    if settings["mode"] == "deathMode":
        settings["playerSpeed"] = 200#Sometimes it bugs where it continues to do the speed of the drop

def addGrid():#In death mode you can increase the grid size just to not make is impossible - I figured I may as well make this a function because it's kinda fun to asign it a key
    yList = []
    for j in range(settings["gridSize"]):
        yList.append(tile((j, settings["gridSize"])))
    grid.append(yList)
    i = 0
    for yList in grid:
        yList.append(tile((settings["gridSize"], i)))
        i += 1
    settings["gridSize"] += 1
    global gridAlignment
    gridAlignment = ((settings["windowSize"][0] - settings["scaleFactor"]*settings["gridSize"]) // 2, (settings["windowSize"][1] - settings["scaleFactor"]*settings["gridSize"]) // 2)

#My desktop size: (1536, 864)
surface = pygame.display.set_mode(settings["windowSize"])
pygame.display.set_caption("Concepts of a game")
surface.fill(settings["bgColour"]) #Background

#Sounds
pygame.mixer.music.load(settings["song"])
appleEaten = pygame.mixer.Sound(r"Clash Royal Intro 1st part.wav")#Gets normal apple eating sound
superAppleEaten = pygame.mixer.Sound(r"Clash Royal Intro 2nd part.wav")#Gets eating super apple sound (and also the sound for when someone wins a game)
appleEaten.set_volume(0.5)#Original sound is really loud for some reason
superAppleEaten.set_volume(0.5)

#Images
normalApple = pygame.transform.scale(pygame.image.load(r"Mincraft apple.png"), (settings["scaleFactor"], settings["scaleFactor"]))
goldenApple = pygame.transform.scale(pygame.image.load(r"Minecraft golden apple.png"), (settings["scaleFactor"], settings["scaleFactor"]))
godApple = pygame.transform.scale(pygame.image.load(r"Minecraft god apple.png"), (settings["scaleFactor"], settings["scaleFactor"]))

#Fonts
calibriLarge = pygame.font.SysFont("Calibri", 60)
calibri = pygame.font.SysFont("Calibri", 30)

#Caption box
captionBox = CB()#Creates caption box

#Main loop
flag = True
paused = False
started = False
muted = False
clock = pygame.time.Clock()
snakeControllers = [1, 0, 0, 0]#0 is nothing, 1 is player, 2 is easy ai, 3 is medium ai, 4 is hard ai
startPauseTime = 0
totalPauseTime = 0
startTime = 0

startScreen()

while flag == True:#Main loop, flag is so you can stop it when the window closes
    pygame.display.flip()#Updates display

    #In death mode, changes speed to music cos I thought that'd be cool
    timeElapsed = pygame.time.get_ticks() - startTime - totalPauseTime
    if settings["mode"] == "deathMode":#170000 is the length of the song(roughly) so it should repeat
        if timeElapsed % 170000 < 51500 and timeElapsed % 170000 > 50500:
            settings["playerSpeed"] = 120#Lower number is greater speed since the speed is just the distance between snake movement
        if timeElapsed % 170000 < 74500 and timeElapsed % 170000 > 73500:
            settings["playerSpeed"] = 200
        if timeElapsed % 170000 < 119500 and timeElapsed % 170000 > 118500:
            settings["playerSpeed"] = 100
        if timeElapsed % 170000 < 142000 and timeElapsed % 170000 > 141000:
            settings["playerSpeed"] = 200

    #Inputs
    for event in pygame.event.get():

    #Mouse - Allows you to change the players
        if event.type == pygame.MOUSEBUTTONUP:
            mousePos = pygame.mouse.get_pos()
            if mousePos[0] > settings["windowSize"][0] / 5 - settings["windowSize"][0] / 10 and mousePos[0] < settings["windowSize"][0] * 2 / 5 - settings["windowSize"][0] / 10:#x
                if mousePos[1] > settings["windowSize"][1] / 2 - settings["windowSize"][1] / 16 and mousePos[1] < settings["windowSize"][1] / 2 - settings["windowSize"][1] / 16 + settings["windowSize"][1] / 8:#y
                    snakeControllers[0] += 1
                    snakeControllers[0] = snakeControllers[0] % 5
            if mousePos[0] > settings["windowSize"][0] * 4 / 5 - settings["windowSize"][0] / 10 and mousePos[0] < settings["windowSize"][0] * 8 / 5 - settings["windowSize"][0] / 10:
                if mousePos[1] > settings["windowSize"][1] / 2 - settings["windowSize"][1] / 16 and mousePos[1] < settings["windowSize"][1] / 2 - settings["windowSize"][1] / 16 + settings["windowSize"][1] / 8:
                    snakeControllers[1] += 1
                    snakeControllers[1] = snakeControllers[1] % 5
            if mousePos[0] > settings["windowSize"][0] / 5 - settings["windowSize"][0] / 10 and mousePos[0] < settings["windowSize"][0] * 2 / 5 - settings["windowSize"][0] / 10:
                if mousePos[1] > settings["windowSize"][1] * 3 / 4 - settings["windowSize"][1] / 16 and mousePos[1] < settings["windowSize"][1] * 3 / 4 - settings["windowSize"][1] / 16 + settings["windowSize"][1] / 8:
                    snakeControllers[2] += 1
                    snakeControllers[2] = snakeControllers[2] % 5
            if mousePos[0] > settings["windowSize"][0] * 4 / 5 - settings["windowSize"][0] / 10 and mousePos[0] < settings["windowSize"][0] * 8 / 5 - settings["windowSize"][0] / 10:
                if mousePos[1] > settings["windowSize"][1] * 3 / 4 - settings["windowSize"][1] / 16 and mousePos[1] < settings["windowSize"][1] * 3 / 4 - settings["windowSize"][1] / 16 + settings["windowSize"][1] / 8:
                    snakeControllers[3] += 1
                    snakeControllers[3] = snakeControllers[3] % 5
            startScreen()

    #Keys
        if event.type == pygame.KEYDOWN:
            print(f"Key pressed: {pygame.key.name(event.key)}")
            if pygame.key.name(event.key) == "space":
                if not started:
                    started = True
                    start()
                elif paused:
                    paused = not paused
                    pygame.mixer.music.unpause()
                    totalPauseTime += pygame.time.get_ticks() - startPauseTime

            elif pygame.key.name(event.key) == "p" or pygame.key.name(event.key) == "escape":
                paused = not paused#Toggle
                if paused:
                    pausedScreen()
                    pygame.mixer.music.pause()
                    startPauseTime = pygame.time.get_ticks()
                else:
                    pygame.mixer.music.unpause()
                    totalPauseTime += pygame.time.get_ticks() - startPauseTime

            elif pygame.key.name(event.key) == "m":
                muted = not muted
                if muted:
                    pygame.mixer.music.set_volume(0)
                    appleEaten.set_volume(0)
                    superAppleEaten.set_volume(0)
                else:
                    pygame.mixer.music.set_volume(1)
                    appleEaten.set_volume(0.5)
                    superAppleEaten.set_volume(0.5)

            if started and not paused:
                for snake in snakes:#Snake controls
                    if pygame.key.name(event.key) in snake.controls and (snake.controls.index(pygame.key.name(event.key)) + snake.dir) % 2 == 1:#Second part to make sure the snake doesn't go bck on itself
                        snake.dir = snake.controls.index(pygame.key.name(event.key))#0 = Up, 1 = Left, 2 = Left, 3 = Right
                        snake.updateTime = pygame.time.get_ticks()#Counting or not counting cbf? - Honestly remove this line to get a grate demo on cbf

    #Main game loop
    if started and not paused:

        surface.fill(settings["bgColour"])
        for i in grid:#Draws grid
            for j in i:
                j.drawSelf()
        for apple in apples:#Draws apples
            apple.drawSelf()
        for snake in snakes:
            if snake.dead == False:#Draws snakes
                snake.drawSelf()
        
        #Background pulse
        if settings["mode"] == "deathMode":
            #Transparent screen
            shape_surf = pygame.Surface(settings["windowSize"], pygame.SRCALPHA)
            pygame.draw.rect(shape_surf, (0, 0, 0, round(64*(math.sin(pygame.time.get_ticks()/1000) + 1))), shape_surf.get_rect())
            surface.blit(shape_surf, (0, 0))  

        #Caption box - Drawn above everything else
        captionBox.drawSelf()

        counter = 0#To check how many snakes are alive
        for snake in snakes:
            if snake.dead == False:
                counter += 1
            updateTime = (pygame.time.get_ticks() - snake.updateTime) % settings["playerSpeed"]
            if updateTime <= 500 / settings["FPS"] or updateTime >= settings["playerSpeed"] - (500 / settings["FPS"]):#Updates snake
                snake.update()
        if mode == "singlePlayer":#There isn't a win lose in single player
            if counter == 0:
                singlePlayerDeadScreen()
                started = False
        elif mode == "multiPlayer":
            if counter == 1:
                for snake in snakes:
                    if snake.dead == False:
                        pygame.mixer.Sound.play(superAppleEaten)#Same sound effect
                        winScreen(snake)
                        started = False
            elif counter == 0:#This happens if the final snakes die at the same time
                #Winner is person with the most amount of points
                snakePoints = []#Gets a list of all the snake points
                for snake in snakes:
                    snakePoints.append(snake.points)
                if snakePoints.count(max(snakePoints)) == 1:#There's not ties for first
                    for snake in snakes:
                        if snake.points == max(snakePoints):
                            winScreen(snake)
                else:#If the last 2(or more) people died at the same time and have the same number of points, it is settled over a game of chess
                    if len(snakes) == 4:
                        webOpen("https://www.chess.com/variants")
                    elif len(snakes) == 3:
                        webOpen("https://3-chess.com/game/offline")
                    elif len(snakes) == 2:
                        webOpen("https://www.chess.com/play")

                NOTaDrawScreen()
                started = False

    #End of main loop
    if event.type == pygame.QUIT:
        pygame.display.quit()
        print("Window closed")
        flag = False
    if not paused:
        clock.tick(settings["FPS"])
