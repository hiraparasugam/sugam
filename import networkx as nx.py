import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# ------------------------------
# STEP 1: Create Graph
# ------------------------------
G = nx.Graph()
edges = [
    ('A', 'B', 3), ('A', 'C', 1), ('B', 'C', 3),
    ('B', 'D', 1), ('C', 'D', 1), ('C', 'E', 5),
    ('D', 'E', 6), ('D', 'F', 2), ('E', 'F', 4)
]
G.add_weighted_edges_from(edges)

# ------------------------------
# STEP 2: Kruskal's Algorithm Setup
# ------------------------------
sorted_edges = sorted(edges, key=lambda x: x[2])

# Union-Find helpers
parent = {}
def find(u):
    if parent[u] != u:
        parent[u] = find(parent[u])
    return parent[u]

def union(u, v):
    u_root, v_root = find(u), find(v)
    if u_root != v_root:
        parent[v_root] = u_root

# Initialize sets
for node in G.nodes():
    parent[node] = node

MST_edges = []
frames = []

# Apply Kruskal
for u, v, w in sorted_edges:
    if find(u) != find(v):
        union(u, v)
        MST_edges.append((u, v, w))
    frames.append(list(MST_edges))  # save each step

# ------------------------------
# STEP 3: Animation
# ------------------------------
pos = nx.spring_layout(G, seed=42)  # fixed layout
fig, ax = plt.subplots(figsize=(6, 4))

def update(i):
    ax.clear()
    nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=800, ax=ax)
    nx.draw_networkx_edge_labels(G, pos, edge_labels={(u, v): w for u, v, w in edges}, ax=ax)
    nx.draw_networkx_edges(G, pos, edgelist=[(u, v) for u, v, w in frames[i]],
                           width=3, edge_color='red', ax=ax)
    ax.set_title(f"Kruskal's Step {i+1}")

ani = animation.FuncAnimation(fig, update, frames=len(frames), interval=1500, repeat=False)

plt.show()

# Optional: Save as video or gif
# ani.save("kruskal_animation.gif", writer="pillow")
# ani.save("kruskal_animation.mp4", writer="ffmpeg")