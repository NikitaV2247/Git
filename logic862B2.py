from collections import deque

def max_grafh_to_add(n, edges): #0
    if n <= 1: #1
        return 0 #2
    
    adj = [[] for _ in range(n + 1)] #3
    for u, v in edges: #4
        adj[u].append(v) #5
        adj[v].append(u) #6
    
    color = [-1] * (n + 1)  
    color[1] = 0 
    q = deque([1]) 
    
    while q: #7
        u = q.popleft() 
        for v in adj[u]: #8
            if color[v] == -1: #9
                color[v] = 1 - color[u] #10
                q.append(v) #11
    
    cnt0 = 0  
    cnt1 = 0 
    for i in range(1, n + 1): #12
        if color[i] == 0: #13
            cnt0 += 1 #14
        elif color[i] == 1: #15
            cnt1 += 1 #16
    
    return cnt0 * cnt1 - (n - 1) #17
#18
if __name__ == '__main__':
    print(max_grafh_to_add(1, []))
    print(max_grafh_to_add(3, [(1, 2), (1, 3)]))
    print(max_grafh_to_add(5, [(1, 2), (2, 3), (3, 4), (4, 5)]))

#R1 = 0 - 1 - 2 - 18
#R2 = 0 - 1 - 3 - 4 - 5 - 6 - 4 - 7 - 8 - 9 - 10 - 11 - 8 - 7 - 8 - 9 - 8 - 7 - 8 - 9 - 8 - 7 - 12 - 13 - 14 - 12 - 13 - 15 - 16 - 12 - 17 - 18
#R3 = 0 - 1 - 3 - 4 - 5 - 6 - 4 - 7 - 8 - 9 - 10 - 11 - 8 - 7 - 8 - 9 - 10 - 11 - 8 - 7 - 8 - 9 - 10 - 11 - 8 - 7 - 8 - 9 - 10 - 11 - 8 - 7 - 8 - 9 - 8 - 7 - 12 - 13 - 14 - 12 - 13 - 15 - 16 - 12 - 13 - 14 - 12 - 13 - 15 - 16 - 12 - 13 - 14 - 12 - 17 - 18
