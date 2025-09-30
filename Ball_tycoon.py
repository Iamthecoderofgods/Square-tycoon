import pygame
import time
import os
from random import randint
from pygame.locals import *
import sys


pygame.init()
WIDTH = 800
HEIGHT = 801

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.update()
x = 0
y = 203

game_over = False
money = 0
ball_speed = 20
ball_amount = 1
money_gain = 10
money_gain_price = 30
Running = True

smiley_face = pygame.image.load("images/smiley_face.png")
smiley_face_ = pygame.transform.scale(smiley_face,(100,100))

green = pygame.image.load("images/greenblock.png")

class Rectangle():
    def __init__(self):
        print("testing")
        self.surface = screen
        self.color = "Black"
        self.dimension =(0,303, 400, 500)
    
    def drawrect(self):
        self.Draw_rectangle = pygame.draw.rect(self.surface,self.color,self.dimension)



    def update(self):
        global x
        if pygame.mouse.get_pressed()[0]:
            #self.clicked == False
            x += ball_speed 
class Square():
    def __init__(self):
        self.surface = screen
        self.color = "green"
        self.dimension = (700, 170, 130,130)
    
    def drawrect(self):
        self.Draw_Square = pygame.draw.rect(self.surface,self.color,self.dimension)    

moneyx = 200
moneyy = 50
class Money_gain():
    
    def __init__(self):
        self.surface = screen
        self.color = "cyan"
        self.dimension = (moneyx,moneyy,150,70)

    def drawrect(self):
        self.draw_moneygain = pygame.draw.rect(self.surface,self.color,self.dimension)




pygame.display.update()
object_r = Rectangle()
green = Square()
money_button = Money_gain()

font = pygame.font.SysFont("Times New Roman",36)
button_font = pygame.font.SysFont("Times New Roman",30)




while Running:
    screen.fill((13,0,250))
    smily_rect = screen.blit(smiley_face_,(x,y))
    object_r.drawrect()
    green.drawrect()
    money_button.drawrect()
    Gain = button_font.render("Money gain:"+str(money_gain_price),True,"Black")
    screen.blit(Gain,(moneyx,moneyy))
    Money = font.render("Money:"+str(money),True,"white","black")
    screen.blit(Money,(50,50))
    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            Running = False
        if event.type == pygame.MOUSEBUTTONDOWN and game_over == False:
            object_r.update()
        #if event.type == pygame.MOUSEBUTTONDOWN:
           

    if smily_rect.colliderect(pygame.Rect(green.dimension)):
        money += money_gain
        print(money)
        x = 0 
        y = 203
    if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 0:
                if money_button.collidepoint(event.pos):
                    money_gain += 5
                    money -= money_gain_price
                    money_gain_price += 20
                    
        

          
       
        

        

            










 


        

