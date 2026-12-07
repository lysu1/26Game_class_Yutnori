#파일 : engine.py

import board
import yut

class Yutnori:
    WIN_POS=board.WIN_POS
    NEXT=board.NEXT
    Short=board.Short
    Back=board.Back
    
    def __init__(self,name):
        self.name=name
        self.chance=1
        self.moves=[]
        self.throw=[]
        self.pieces=[0,0]
        self.win=False
        
    @staticmethod
    def roll_yut():
        return yut.roll_yut()
    
    def record_throw(self,yut_res):
        return yut.record_throw(self,yut_res)
    
    def move_pieces(self,idx,step):
        return board.move_pieces(self,idx,step)
    
    @staticmethod
    def catch(defender,target):
        return board.catch(defender,target)
    
    @classmethod
    def show_board(cls,players):
        board.show_board(cls,players)
    
    @classmethod
    def print_winner(cls,player):
        board.print_winner(cls,player)
