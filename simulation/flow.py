import networkx as nx
import matplotlib.pyplot as plt

def draw_flow():
    G = nx.DiGraph()

    G.add_edge("Machine A", "Machine B")
    G.add_edge("Machine B", "Machine C")

    nx.draw(G, with_labels=True)
    plt.show()