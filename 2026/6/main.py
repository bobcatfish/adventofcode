#!/usr/bin/env python3


from collections import namedtuple, Counter


Node = namedtuple("Node", ["id", "conns"])


def get_node(line):
    id_str, conn_str = line.split("-")
    return Node(
        int(id_str),
        set(int(x) for x in conn_str.split(","))
    )

def find_length(nodes):
    side_count = 0
    for _, node in nodes.items():
        if len(node.conns) == 3:
            side_count += 1
    return (side_count // 4) + 1


def find_corner(nodes):
    for _, node in nodes.items():
        if len(node.conns) == 2:
            return node
    return None


def walk_corner(corner, nodes, seen):
    next_conns = []
    for conn in corner.conns:
        if conn in seen:
            continue
        for ccon in nodes[conn].conns:
            if ccon != corner.id:
                next_conns.append(ccon)
        seen.add(conn)
    counts = Counter(next_conns)
    for conn, count in counts.items():
        if count == 2:
            return nodes[conn]
    return None


if __name__ == "__main__":
    nodes = {}
    with open("input.txt") as f:
        for line in f.readlines():
            node = get_node(line)
            nodes[node.id] = node

    missing_nodes = set()
    for node_id in nodes:
        for conn in nodes[node_id].conns:
            if conn not in nodes:
                missing_nodes.add(conn)

    print(missing_nodes)
    for node in missing_nodes:
        nodes[node] = Node(node, set())

    for _, node in nodes.items():
        for conn in node.conns:
            nodes[conn].conns.add(node.id)


    length = find_length(nodes)
    corner = find_corner(nodes)
    seen = set()
    for _ in range(0, length // 2):
        seen.add(corner.id)
        corner = walk_corner(corner, nodes, seen)
    print(corner.id)





