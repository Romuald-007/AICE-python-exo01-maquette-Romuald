def solution(board):
    n=len(board)
    # Dessous et dessus
    f1=0
    for i in board:
        for j in i:
            if j>0:
                f1+=1    
    f1=f1*2
    #derriere et devant  
    f2=0
    for i in board:
        f2+=i[0]+i[-1]    
    # cote à cote
    f3=0
    for j in range(len(board[0])):
        f3+=board[0][j]+board[-1][j]
    # faces intermédiaire
    f4=0    # sur les ligne 
    for i in board:
        for j in range(len(i)-1):
            f4+=abs(i[j]-i[j+1])
    f5=0 # sur les colonnes 
    for i in range(n-1):
        for j in range(len(board[0])):
            f5+=abs(board[i][j]-board[i+1][j])
    return f1+f2+f3+f4+f5

board1=[[1,3,4],[2,2,3],[1,2,4]]
board2=[[1,0],[2,1]]
print(solution(board1))
print(solution(board2))
