import pygame
modes = {
    "normalMode": {
        "mode": "normalMode",
        "gridSize": 16,
        "gridColours": (pygame.Color("#77ff77"), pygame.Color("#aaffaa")),
        "bgColour": pygame.Color("#000044"),
        "playerColour": [pygame.Color("#007700"), pygame.Color("#000077"), pygame.Color("#770000"), pygame.Color("#777700"), pygame.Color("#007777"), pygame.Color("#770077")],#Pick any
        "playerSpeed": 300,
        "song": r"background music.mp3",
        "appleNum": 3,
    },
    "deathMode": {
        "mode": "deathMode",
        "gridSize": 10,
        "gridColours": (pygame.Color("#ff8888"), pygame.Color("#ff9999")),
        "bgColour": pygame.Color("#440000"),
        "playerColour": [pygame.Color("#770000"), pygame.Color("#007700"), pygame.Color("#000077"), pygame.Color("#777700"), pygame.Color("#007777"), pygame.Color("#770077")],#Pick any
        "playerSpeed": 2000,
        "song": r"482872_KzX---Stalemate.mp3",
        "appleNum": 3,
    },
    "speedMode": {
        "mode": "speedMode",
        "gridSize": 16,
        "gridColours": (pygame.Color("#8888ff"), pygame.Color("#9999ff")),
        "bgColour": pygame.Color("#000044"),
        "playerColour": [ pygame.Color("#000077"), pygame.Color("#007777"), pygame.Color("#007700"),pygame.Color("#770000"), pygame.Color("#777700"), pygame.Color("#770077")],#Pick any
        "playerSpeed": 75,
        "song": r"574484_F-777---Sonic-Blaster.mp3",
        "appleNum": 10,
    }
}
