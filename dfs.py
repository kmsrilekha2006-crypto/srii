graph ={'a':['b','c'],
       'b':['a','d','e'],
       'c':['a'],
        'd':['b'],
         'e':['b']}
def dfs(graph,start):
    visited=set()
    stack=[start]
    while stack:
        vertex =stack.pop()
        visited.add(vertex)
        print(vertex,end="-->")
        neighbour=graph[vertex]
        for neighbour in neighbour:
            if neighbour not in visited:
                stack.append(neighbour)
print("DFS(stack):")
dfs(graph,'a')