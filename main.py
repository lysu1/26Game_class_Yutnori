# 파일: main.py
from board import InvalidPieceError
from engine import Yutnori

def play(name1='철수',name2='영희'):
            p1=Yutnori(name1)
            p2=Yutnori(name2)
            players=[p1,p2]
            turn=0

            print('===윷놀이 게임을 시작합니다.===')
            Yutnori.show_board(players)

            while True:
                current=players[turn%2]
                opponent=players[(turn+1)%2]
                current.chance=1
                current.move=[]
                current.throw=[]

                print(f'=={current.name} 차례 ==')
                while current.chance>0:
                    input(f'{current.name}:Enter를 눌러 윷을 던지세요...')
                    yut_res = current.roll_yut()
                    current.record_throw(yut_res)

                while current.moves:
                    print(f'남은 이동 목록:{list(zip(current.throw,current.moves))}')
                    print(f'내 말 상태(0=대기,30=완주): {current.pieces}')

                    movable_indices=[i for i,pos in enumerate(current.pieces) if pos<Yutnori.WIN_POS]
                    if not movable_indices:
                        break
                    movable_choices = [i+1 for i in movable_indices]
                    while True:
                        try:
                            choice_num = int(input(f'움직일 말을 선택해주세요. {movable_choices}'))
                            choice = choice_num -1
                            if choice not in movable_indices:
                                raise InvalidPieceError('이동가능한 말을 선택해주세요.')
                            break
                        except ValueError:
                            print('숫자를 입력해주세요.')
                        except InvalidPieceError as e:
                            print(e)

                    while True:
                        try:
                            for idx_m, m_val in enumerate(current.moves):
                                print(f'{idx_m+1} : {current.throw[idx_m]} : {m_val}칸')
                            m_idx = int(input(f'이동할 칸 수를 선택하세요.: ')) -1
                            if 0 <= m_idx < len(current.moves):
                                break
                            print('사용가능한 칸 수를 선택하세요.')
                        except ValueError:
                            print('숫자를 입력해주세요.')

                    step = current.moves.pop(m_idx)
                    current.throw.pop(m_idx)

                    landing_pos = current.move_pieces(choice, step)
                    if current.catch(opponent, landing_pos):
                            print(f'상대 말 {opponent.name}을 잡았습니다. 보너스 윷 +1')
                            input('Enter를 눌러 윷을 던지세요.')
                            bonus_yut = current.roll_yut()
                            current.record_throw(bonus_yut)
                    Yutnori.show_board(players)

                    if current.win:
                            Yutnori.print_winner(current)
                            return
                turn += 1            

if __name__ == '__main__':
    play()
