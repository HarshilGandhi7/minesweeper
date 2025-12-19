import pygame
import pygame_widgets
import random
from pygame_widgets.button import Button
import pyautogui


pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48)
font_small = pygame.font.SysFont(None, 36)
BG_COLOR = "#000033"


running = True
balance=100
mines=20
pos=[]
vis=[False]*100
color=[0]*100
total_cells=100
steps=0
win=10.0

def multiplier(steps,house_edge=0.10):
    safe=total_cells-mines
    prob=1.0
    for i in range(steps):
        prob*=(safe-i)/(total_cells-i)
    fair=1/prob
    return fair*(1-house_edge)

def showBalance():
    BalanceText=font.render(f"Balance: ${balance}", True, (255, 255, 255))
    screen.fill(BG_COLOR,(50,30,290,50))
    screen.blit(BalanceText, (50, 30))

def showMultiplier():
    MultiplierText=font.render(f"Multiplier: x{round(multiplier(steps+1),2)}", True, (255, 255, 255))
    screen.fill(BG_COLOR,(50,100,290,50))
    screen.blit(MultiplierText, (50, 100))

def showWinAmount():
    WinAmountText=font.render(f"Win: ${win}", True, (255, 255, 255))
    screen.fill(BG_COLOR,(50,30,290,50))
    screen.blit(WinAmountText,(50, 30))

def startGame():
    global balance
    if(balance<10):
        pyautogui.alert("Insufficient Balance to play,Minimum Balance required is 10!")
        return
    balance-=10
    screen.fill(BG_COLOR)
    global pos
    pos=[]
    while(len(pos)<mines):
        r=random.randint(0,99)
        if r not in pos:
            pos.append(r)
    global color
    color=[0]*100
    box_x, box_y, box_w, box_h = 340, 60, 600, 600
    pygame.draw.rect(screen, (255, 255, 255), (box_x, box_y, box_w, box_h), 5)

    cols, rows = 10, 10
    cell_w = box_w / cols
    cell_h = box_h / rows

    for i in range(1, cols):
        x = box_x + i * cell_w
        pygame.draw.line(screen, (255, 255, 255), (x, box_y), (x, box_y + box_h), 1)

    for j in range(1, rows):
        y = box_y + j * cell_h
        pygame.draw.line(screen, (255, 255, 255), (box_x, y), (box_x + box_w, y), 1)

    text_surface3 = font.render("Minesweeper Game!", True, (200, 255, 255))
    screen.blit(text_surface3, (500, 10))    
    showWinAmount()
    showMultiplier()

def gameEnded():
    global steps
    steps=0
    global balance
    balance+=win
    main()
    global pos
    pos=[]
    global color
    color=[0]*100
    
def main():
    screen.fill(BG_COLOR)
    text_surface = font.render("Lets play Mini Sweep!", True, (255, 255, 255))
    screen.blit(text_surface, (500, 50))
    rules = [
        "Rules:",
        "- Each round costs 10 from your balance.",
        "- Click a tile to reveal it; green = safe.",
        "- Hitting a mine ends the round immediately.",
        "- Cash Out anytime to keep current winnings.",
        "- Payout grows with each safe click (multiplier).",
        "- Clear all safe tiles to win the maximum reward.",
        "- Balance must stay >= 10 to start a new round."
    ]
    for idx, line in enumerate(rules):
        line_surface = font_small.render(line, True, (200, 220, 255))
        screen.blit(line_surface, (350, 190 + idx * 32))
    showBalance()

main()

playButton = Button(
    screen,
    1050, 300, 200, 120,            
    text='START',
    fontSize=40,
    onClick=startGame,
    inactiveColour=(34, 139, 34),        
    hoverColour=(50, 205, 50),           
    pressedColour=(0, 100, 0),           
    textColour=(255, 255, 255),
    radius=20,
    borderThickness=3,
    borderColour=(255, 215, 0)           
)

cashOutButton=Button(screen,
    1050, 300, 200, 120,            
    text='Cash Out',
    fontSize=40,
    onClick=gameEnded,
    inactiveColour=(220, 20, 60),        
    hoverColour=(255, 69, 0),            
    pressedColour=(139, 0, 0),           
    textColour=(255, 255, 255),
    radius=20,
    borderThickness=3,
    borderColour=(255, 215, 0)           
)


while running:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False

            
        if(event.type == pygame.MOUSEBUTTONDOWN):
                if(len(pos)!=0):
                    mouse_x, mouse_y = pygame.mouse.get_pos()
                    box_x, box_y, box_w, box_h = 340, 60, 600, 600
                    cols, rows = 10, 10
                    cell_w = box_w / cols
                    cell_h = box_h / rows
                    if box_x < mouse_x < box_x + box_w and box_y < mouse_y < box_y + box_h:
                        col = int((mouse_x - box_x) // cell_w)
                        row = int((mouse_y - box_y) // cell_h)
                        cell_index = row * cols + col
                        if cell_index in pos:
                            win=0
                            gameEnded()
                        else:
                            if(vis[cell_index]==False):
                                vis[cell_index]=True
                                color[cell_index]=True
                                r=cell_index//10
                                c=cell_index%10
                                box_x_pos=box_x+c*cell_w
                                box_y_pos=box_y+r*cell_h
                                pygame.draw.rect(screen,(0,255,0),(box_x_pos,box_y_pos,cell_w,cell_h))
                                steps+=1
                                win=round((multiplier(steps)*10),2)
                                showWinAmount()
                                showMultiplier()
                                if steps==total_cells - mines:
                                    pyautogui.alert("Congratulations! You have won the game!")
                                    gameEnded()





    pygame_widgets.update(events)

    # RENDER YOUR GAME HERE
    if len(pos) != 0:
        cashOutButton.show()
    else:
        playButton.show()
    
    pygame.display.flip()

    clock.tick(60) 

pygame.quit()