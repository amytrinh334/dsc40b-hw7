def cluster(graph, weights, level):
    '''
    Clusters a graph based on similarity.
    '''
    # TODO: Implement the cluster function
    visited = set()
    clusters = []

    for start_node in graph.nodes:
        if start_node not in visited:
            current_cluster = []
            
            queue = [start_node]
            visited.add(start_node)
            
            head = 0
            while head < len(queue):
                u = queue[head]
                head += 1
                current_cluster.append(u)
                
                for v in graph.neighbors(u):
                    if v not in visited:
                        if weights(u, v) >= level:
                            visited.add(v)
                            queue.append(v)
            
            clusters.append(frozenset(current_cluster))
            
    return frozenset(clusters)



