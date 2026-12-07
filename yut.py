# 파일: yut.py
import random
def roll_yut():
    yutt = ['도','개','걸','윷','모','빽도','낙']
    weights = [0.18, 0.35, 0.24, 0.06, 0.06, 0.06, 0.05]
    return random.choices(yutt, weights = weights, k=1)[0]

def record_throw(player,yut):
    player.chance-=1
    if yut=='도':
        move=1
        print('도')
    elif yut=='개':
        move=2
        print('개')
    elif yut=='걸':
        move=3
        print('걸')
    elif yut=='윷':
        move=4
        player.chance += 1
        print('윷')
        print('한번 더')
    elif yut=='모':
        move=5
        player.chance += 1
        print('모')
        print('한번 더')
    elif yut=='빽도':
        move=-1
        print('빽도')
    elif yut=='낙':
        move=0
        print('낙')
    player.moves.append(move)
    player.throw.append(yut)
    return player.throw, player.moves, player.chance
