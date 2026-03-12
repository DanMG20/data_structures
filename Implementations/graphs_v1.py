# Como luce un grafo   {"VERTICE": [CONEXIONES]}
G = {'S': ['A','B','C']}

class DirectedGraph: 
    def __init__(self): 
        self.graph_dict = {}
    def add_vertex(self, vertex):
        if vertex in self.graph_dict: 
            return 'Vertex already added'
        self.graph_dict[vertex] = []
    
    def add_edge(self,edge):
        v1 = edge.get_v1()
        v2=edge.get_v2()
        self._vertex_validation(v1)
        self._vertex_validation(v2)
        self.graph_dict[v1].append(v2)

    def _vertex_validation(self, v): 
        if v not in self.graph_dict: 
            raise ValueError(f"Vertex {v} not in graph")
        
    def is_vertex_in(self, vertex): 
        return vertex in self.graph_dict
    
    def get_vertex(self, vertex_name): 
        for vertex in self.graph_dict: 
            if vertex_name == vertex.get_name(): return vertex
        print(f'Vertex: {vertex_name} does not exist')

    def get_neighboors(self, vertex): 
        return self.graph_dict[vertex]
    
    def __str__(self): 
        all_edges = ''
        for v1 in self.graph_dict: 
            for v2 in self.graph_dict[v1]:
                all_edges += v1.get_name() + '-------->' + v2.get_name() + '\n'
        
        return all_edges


class UndirectedGraph(DirectedGraph):
    def add_edge(self, edge):
        super().add_edge(edge)
        edge_back = Edge(edge.get_v2(), edge.get_v1()) 
        super().add_edge(edge_back)

    
class Edge: 
    def __init__(self, v1, v2):
        self.v1 = v1
        self.v2 = v2

    def get_v1(self):
        return self.v1

    def get_v2(self): 
        return self.v2
        
    def __str__(self):
        return self.v1.get_name() + ' -------> ' + self.v2.get_name()
    

class Vertex: 
    def __init__(self,name):
        self.name = name

    def get_name(self):
        return self.name

    def __str__(self):
        return self.name
    


def build_graph(graph):
    g = graph()

    vertexs = ('s','a','b','c','d','e','f','g','i','x')
    for v in vertexs:
        g.add_vertex(Vertex(v))
    g.add_edge(Edge(g.get_vertex('s'), g.get_vertex("a")) )

    

    return g 


G1 = build_graph(DirectedGraph)

print(G1)