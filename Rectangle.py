import pygame as py

py.init()
screen = py.display.set_mode((400, 300))
text = py.font.Font(None, 36).render("Rectangle", True, py.Color("orange"))
text_rect = text.get_rect(center = (400 // 2, 300 // 2 + 100))

done = False

while not done:
    for event in py.event.get():
        if event.type == py.QUIT:
            done = True
    
    py.draw.rect(screen, (120, 135, 150), py.Rect(30, 30, 60, 60))
    screen.blit(text, text_rect)

    py.display.flip()