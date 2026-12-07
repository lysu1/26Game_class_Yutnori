#파일 : board.py
# 가져옴: 팀 노트 [1]번 셀 61~83번째 줄
class InvalidPieceError(Exception):
    pass
# 가져옴: 정준영 [1]번 셀 14~18번째 줄
WIN_POS=30
NEXT={i:i+1 for i in range(35)}
NEXT.update({20:30,22:25,25:26,27:15,29:20,24:25})
Short={5:21,10:23,25:28}
Back={21:5,23:10,28:25,25:22}
def move_pieces(self,idx,step):
        old=self.pieces[idx]
        if (old==0 and step==-1):
            return 0
        elif step==-1:
            new=self.Back.get(old,old-1)
        else:
            prev,new=old,old
            for i in range(step):
                if new==30:
                    break
                if i==0 and prev in self.Short:
                    prev,new=new,self.Short[new]
                elif prev==24 and new==25:
                    prev,new=new,28
                else:
                    prev,new=new,self.NEXT.get(new,new+1)
        for i in range(len(self.pieces)):
              if old>0 and self.pieces[i]==old:
                    self.pieces[i]=new
        if all(p>=self.WIN_POS for p in self.pieces):
            self.win=True
            return self.WIN_POS
        self.pieces[idx]=new
        return new
# 가져옴: 팀 노트 [1]번 셀 85~93번째 줄
def catch(defender,target):
        if target==0 or target>=WIN_POS:
            return False
        caught=False
        for i in range(len(defender.pieces)):
            if defender.pieces[i]==target:
                defender.pieces[i]=0
                caught=True
        return caught
# 가져옴: 팀 노트 [1]번 셀 95~113번째 줄
def show_board(cls,players):
        k={i:'.' for i in range(30)}
        k[20]='출'
        for i in players:
            pb=i.name[0]
            for idx,pos in enumerate(i.pieces):
                    if pos>=cls.WIN_POS:
                        continue
                    if k[pos][0]==pb:
                        k[pos]='{}*'.format(pb)
                    else:
                        k[pos]='{}{}'.format(pb,idx+1)
        print(f'[{k[10]}]  [{k[9]}]  [{k[8]}]  [{k[7]}]  [{k[6]}]  [{k[5]}]')
        print(f'[{k[11]}]  [{k[23]}]            [{k[21]}]  [{k[4]}]')
        print(f'[{k[12]}]      [{k[24]}]     [{k[22]}]     [{k[3]}]')
        print(f'            [{k[25]}]         ')
        print(f'[{k[13]}]      [{k[26]}]     [{k[28]}]     [{k[2]}]')
        print(f'[{k[14]}]  [{k[27]}]            [{k[29]}]  [{k[1]}]')
        print(f'[{k[15]}]  [{k[16]}]  [{k[17]}]  [{k[18]}]  [{k[19]}] [{k[20]}]')
def print_winner(cls,players):
    if players.win==True:
        print(f'{players.name}가 승리하였습니다 !')
    else:
        print(f'{players.name}은 우승자가 아닙니다.')
