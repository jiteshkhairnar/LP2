# Graph data
graph = {
    'A': [('B', 1), ('C', 3), ('D', 7)],
    'B': [('D', 5)],
    'C': [('D', 12)],
    'D': []
}

# Heuristic values
H = {
    'A': 1,
    'B': 1,
    'C': 1,
    'D': 1
}

# A* Algorithm
def a_star(start, goal):

    open_list = set([start])
    closed_list = set([])

    g = {}
    g[start] = 0

    parents = {}
    parents[start] = start

    while len(open_list) > 0:

        n = None

        # Find node with lowest f(n)
        for v in open_list:
            if n == None or g[v] + H[v] < g[n] + H[n]:
                n = v

        if n == None:
            print("Path does not exist!")
            return None

        # Goal node found
        if n == goal:

            path = []

            while parents[n] != n:
                path.append(n)
                n = parents[n]

            path.append(start)
            path.reverse()

            print("Path found:", path)
            return path

        # Check neighbors
        for (m, weight) in graph[n]:

            if m not in open_list and m not in closed_list:

                open_list.add(m)
                parents[m] = n
                g[m] = g[n] + weight

            else:

                if g[m] > g[n] + weight:

                    g[m] = g[n] + weight
                    parents[m] = n

                    if m in closed_list:
                        closed_list.remove(m)
                        open_list.add(m)

        open_list.remove(n)
        closed_list.add(n)

    print("Path does not exist!")
    return None


# Function call
a_star('A', 'D')