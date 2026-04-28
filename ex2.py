class Graph:
 def get_heuristic(self, node, goal):
        if node == goal:
            return 0
        if node in self.heuristic:
            return self.heuristic[node]
        h = int(input(f"Enter heuristic value for node {node}: "))
        self.heuristic[node] = h
        return h
 # ================= A* SEARCH =================
    def a_star_search(self, start, goal):
        frontier = [(self.get_heuristic(start, goal), 0, start)]  # (f, g, node)
        explored = set()
        parent = {start: None}
        step = 1

        print("\nGoal:", goal)
        print("\nIter | Frontier (f, g, node) | Explored")
        print("-" * 60)

        while frontier:
            frontier.sort()
            print(f"{step:<4} | {frontier} | {list(explored)}")

            f, g, node = frontier.pop(0)

            if node == goal:
                path = []
                while node is not None:
                    path.append(node)
                    node = parent[node]
                path.reverse()

                print("\nGoal Found!")
                print("Optimal Path:", " -> ".join(path))
                print("Total Cost (g):", g)
                return

            explored.add(node)

            for neigh, cost in self.graph.get(node, []):
                if neigh not in explored:
                    new_g = g + cost
                    h_neigh = self.get_heuristic(neigh, goal)
                    new_f = new_g + h_neigh

                    found = False
                    for i in range(len(frontier)):
                        if frontier[i][2] == neigh:
                            found = True
                            if new_f < frontier[i][0]:
                                frontier[i] = (new_f, new_g, neigh)
                                parent[neigh] = node

                    if not found:
                        frontier.append((new_f, new_g, neigh))
                        parent[neigh] = node

            step += 1

        print("\nGoal not found")

directed = input("Graph directed or not (y/n): ").lower() == 'y'
g = Graph(directed)
g.create_graph()
Graph directed or not (y/n): n
Enter number of nodes: 10
Enter nodes:
A
B
C
D
E
F
G
H
L
M

Enter number of edges: 12
Enter edges (u v wt)
A B 20
A C 8
A F 10
B D 15
B C 15
B E 12
B G 7
C E 11
E L 6
G H 4
G L 3
L M 2

1. Display Graph
2. Add Node
3. Add Edge
4. Delete Node
5. Delete Edge
6. A* Search
7. Exit

Enter your choice: 1
A -> [('B', 20), ('C', 8), ('F', 10)]  h = Not set
B -> [('A', 20), ('D', 15), ('C', 15), ('E', 12), ('G', 7)]  h = Not set
C -> [('A', 8), ('B', 15), ('E', 11)]  h = Not set
D -> [('B', 15)]  h = Not set
E -> [('B', 12), ('C', 11), ('L', 6)]  h = Not set
F -> [('A', 10)]  h = Not set
G -> [('B', 7), ('H', 4), ('L', 3)]  h = Not set
H -> [('G', 4)]  h = Not set
L -> [('E', 6), ('G', 3), ('M', 2)]  h = Not set
M -> [('L', 2)]  h = Not set

Enter your choice: 2
Enter node: P
Enter heuristic value: 41
Node added

Enter your choice: 3
Enter source: P
Enter destination: M
Enter weight: 14
Edge added

Enter your choice: 1
A -> [('B', 20), ('C', 8), ('F', 10)]  h = Not set
B -> [('A', 20), ('D', 15), ('C', 15), ('E', 12), ('G', 7)]  h = Not set
C -> [('A', 8), ('B', 15), ('E', 11)]  h = Not set
D -> [('B', 15)]  h = Not set
E -> [('B', 12), ('C', 11), ('L', 6)]  h = Not set
F -> [('A', 10)]  h = Not set
G -> [('B', 7), ('H', 4), ('L', 3)]  h = Not set
H -> [('G', 4)]  h = Not set
L -> [('E', 6), ('G', 3), ('M', 2)]  h = Not set
M -> [('L', 2), ('P', 14)]  h = Not set
P -> [('M', 14)]  h = 41

Enter your choice: 4
Enter node to delete: P
Node deleted

Enter your choice: 1
A -> [('B', 20), ('C', 8), ('F', 10)]  h = Not set
B -> [('A', 20), ('D', 15), ('C', 15), ('E', 12), ('G', 7)]  h = Not set
C -> [('A', 8), ('B', 15), ('E', 11)]  h = Not set
D -> [('B', 15)]  h = Not set
E -> [('B', 12), ('C', 11), ('L', 6)]  h = Not set
F -> [('A', 10)]  h = Not set
G -> [('B', 7), ('H', 4), ('L', 3)]  h = Not set
H -> [('G', 4)]  h = Not set
L -> [('E', 6), ('G', 3), ('M', 2)]  h = Not set
M -> [('L', 2)]  h = Not set

Enter your choice: 6
Enter start node: A
Enter goal node: L
Enter heuristic value for node A: 18

Goal: L

Iter | Frontier (f, g, node) | Explored
------------------------------------------------------------
1    | [(18, 0, 'A')] | []
Enter heuristic value for node B: 24
Enter heuristic value for node C: 20
Enter heuristic value for node F: 18
2    | [(28, 8, 'C'), (28, 10, 'F'), (44, 20, 'B')] | ['A']
Enter heuristic value for node E: 17
3    | [(28, 10, 'F'), (36, 19, 'E'), (44, 20, 'B')] | ['C', 'A']
4    | [(36, 19, 'E'), (44, 20, 'B')] | ['C', 'A', 'F']
5    | [(25, 25, 'L'), (44, 20, 'B')] | ['C', 'A', 'E', 'F']

Goal Found!
Optimal Path: A -> C -> E -> L
Total Cost (g): 25