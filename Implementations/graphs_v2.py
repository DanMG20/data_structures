#Directed 

vertex_num = 8 

A = [[0,1],[1,2],[0,3],[3,4],[3,6],[3,7],[4,2],[4,2],[4,5],[5,2]]

# Convert Array of Edges -> Adjacency Matrix 

M = []

for index in range(vertex_num):
    M.append([0]*vertex_num)

for u,v in A: 
    M[u][v]=1 


# If  the graph is undirected  Uncomment
#M[v][u] = 1


for row in M: 
    print(row)

# Conver Array of Edges - > Adjacency List 

from collections import defaultdict 

D=defaultdict(list)

for u, v in A: 
    D[u].append(v)
# if the graph is undirected uncomment 
#D[v].append(u)



def dfs_recursive(node):
    print(node)
    for nei_node in D[node]:
        if nei_node not in seen:
            seen.add(nei_node)
            dfs_recursive(nei_node)



source = 0
seen = set()
seen.add(source)
dfs_recursive(source)












