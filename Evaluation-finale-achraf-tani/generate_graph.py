from src.graph import build_graph

graph = build_graph()

png = graph.get_graph().draw_mermaid_png()

with open("graph.png", "wb") as f:
    f.write(png)

print("Graph generated successfully!")