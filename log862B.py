from sys import stdin
from collections import deque
 
def main():
    data = stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    adj = [[] for _ in range(n + 1)]
    for _ in range(n - 1):
        u = int(next(it))
        v = int(next(it))
        adj[u].append(v)
        adj[v].append(u)
 
    color = [-1] * (n + 1)
    color[1] = 0
    q = deque([1])
    
    while q:
        u = q.popleft()
        for v in adj[u]:
            if color[v] == -1:
                color[v] = 1 - color[u]
                q.append(v)
 
    cnt0 = 0
    cnt1 = 0
    for i in range(1, n + 1):
        if color[i] == 0:
            cnt0 += 1
        elif color[i] == 1:
            cnt1 += 1
 
    result = cnt0 * cnt1 - (n - 1)
    print(result)
 
if __name__ == "__main__":
    main()