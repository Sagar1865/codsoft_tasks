import random
board=[' 'for _ in range(9)]

def insertletter(letter,pos):
    board[pos]=letter
    return

def spaceIsFree(pos):
    return board[pos]==' '

def printBoard(board):
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("------------")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("------------")
    print(f"{board[6]} | {board[7]} | {board[8]}")
    print()

def isBoardFull(board):
    return board.count(' ')==0

def isWinner(board,le):
    return((board[6]==le and board[7] == le and board[8]==le)or
           (board[3]==le and board[4] == le and board[5]==le)or
           (board[0]==le and board[1] == le and board[2]==le)or
           (board[6]==le and board[3] == le and board[0]==le)or
           (board[7]==le and board[4] == le and board[1]==le)or
           (board[8]==le and board[5] == le and board[2]==le)or
           (board[6]==le and board[4] == le and board[2]==le)or
           (board[8]==le and board[4] == le and board[0]==le))

def minimax(board,depth,isMaximizing):
    if isWinner(board,'x'):
        return -10+depth
    elif isWinner(board,'o'):
        return 10-depth
    elif isBoardFull(board):
        return 0
    
    if isMaximizing:
        bestScore=-1000
        for i in range(len(board)):
            if spaceIsFree(i):
                board[i]='o'
                score=minimax(board,depth+1,False)
                board[i]=' '
                bestScore=max(score,bestScore)
        return bestScore
    else:
        bestScore=1000
        for i in range(len(board)):
            if spaceIsFree(i):
                board[i]='x'
                score=minimax(board,depth+1,True)
                board[i]=' '
                bestScore=min(score,bestScore)
        return bestScore

def aiMove(board):
    bestScore=-1000
    bestMove=0
    for i in range(len(board)):
        if spaceIsFree(i):
            board[i]='o'
            score=minimax(board,0,False)
            board[i]=' '
            if score>bestScore:
                bestScore=score
                bestMove=i
    insertletter('o',bestMove)
    return

def main():
    print("you play as X and AI plays as O")
    printBoard(board)

    while not(isBoardFull(board)):
        move=input("please select a position to place an 'X'(1-9):" )
        if spaceIsFree(int(move)-1):
            insertletter('x',int(move)-1)
            printBoard(board)

            if isWinner(board,'x'):
                print("you win! Congratulations!")
                break

            if not isBoardFull(board):
                aiMove(board)
                printBoard(board)
                print()

            if isWinner(board,'o'):
                print("AI wins!Better luck next time!")
                break
        else:
            print("Sorry,this space is occupied!")
    if isBoardFull(board) and not isWinner(board, 'x') and not isWinner(board, 'o'):
        print("Tie Game!")
main()