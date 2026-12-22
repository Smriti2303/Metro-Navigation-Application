"""Fictional metro graph, not operational transit directions."""
import heapq
import streamlit as st
EDGES = [("Central","Park",5),("Park","Museum",4),("Museum","Harbor",7),("Central","Tech Hub",9),("Tech Hub","Harbor",12),("Park","Airport",16),("Harbor","Airport",11),("Museum","Library",3),("Library","Tech Hub",4)]
NODES = sorted({n for a,b,_ in EDGES for n in (a,b)})
def shortest(start, end):
    graph = {n: [] for n in NODES}
    for a,b,w in EDGES:
        graph[a].append((b,w)); graph[b].append((a,w))
    queue = [(0,start,[start])]; seen=set()
    while queue:
        cost,node,path=heapq.heappop(queue)
        if node in seen: continue
        seen.add(node)
        if node==end: return cost,path
        for neighbor,w in graph[node]:
            if neighbor not in seen: heapq.heappush(queue,(cost+w,neighbor,path+[neighbor]))
    return None
st.set_page_config(page_title="Sample Metro Route Planner",layout="wide")
st.title("Metro route planner")
st.info("Fictional network for algorithm practice. Not real travel or fare guidance.")
a=st.selectbox("Origin",NODES); b=st.selectbox("Destination",NODES,index=1)
result=shortest(a,b)
if result:
    st.metric("Estimated sample minutes",result[0]); st.write(" → ".join(result[1]))
else: st.warning("No route")
st.dataframe([{"From":a,"To":b,"Minutes":w} for a,b,w in EDGES])
