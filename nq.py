n=int(input())
board=[["."]*n]*n
def check(i,j):
    r,c=i,j
    while r>=0:
        if board[r][c]=="Q":
            return False
        r-=1
    r,c=i,j
    while r>=0 and c<n:
        if board[r][c]=="Q":
            return False
        r-=1
        j+=1
    r,c=i,j
    while r>=0 and c>=0:
        if board[r][c]=="Q":
            return False
        r-=1
        j-=1
    return True
#board[2][2]="Q"

print(check(2,2))
