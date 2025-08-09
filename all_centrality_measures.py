import networkx as nx
import numpy

f_dimer=open('edge_list_EsAureo2_4_3005_dimer.txt', 'rb')
#G1_dimer=nx.Graph()
#G1_dimer=nx.read_edgelist('edge_list_EsAu1_homodimer_dimer.txt')
G_dimer=nx.Graph()
G_dimer=nx.read_edgelist('edge_list_EsAureo2_4_3005_dimer.txt')
f_dimer.close()
#total_N_dimer=G1_dimer.number_of_nodes()
total_N_dimer=G_dimer.number_of_nodes()

#Gcc_dimer = sorted(nx.connected_components(G1_dimer), key=len, reverse=True)
#G_dimer = G1_dimer.subgraph(Gcc_dimer[0])

B_dimer=(nx.betweenness_centrality(G_dimer))
C_dimer=(nx.closeness_centrality(G_dimer))
D_dimer=(nx.degree_centrality(G_dimer))
E_dimer=(nx.eigenvector_centrality_numpy(G_dimer))
P_dimer=(nx.pagerank(G_dimer))
#print(E_dimer)
#print(P_dimer)
total_B_dimer=0.0
total_C_dimer=0.0
total_D_dimer=0.0
total_E_dimer=0.0
total_P_dimer=0.0
#total_N_dimer=0.0

for i in G_dimer.nodes:
	#total_N_dimer+=1.0
	total_B_dimer+=float(B_dimer[str(i)])
	total_C_dimer+=float(C_dimer[str(i)])
	total_D_dimer+=float(D_dimer[str(i)])
	total_E_dimer+=float(E_dimer[str(i)])
	total_P_dimer+=float(P_dimer[str(i)])

	
#############################
	
f_A=open('edge_list_EsAureo2_4_3005_A.txt', 'rb')
#G1_A=nx.Graph()
#G1_A=nx.read_edgelist('edge_list_EsAu1_homodimer_A.txt')
G_A=nx.Graph()
G_A=nx.read_edgelist('edge_list_EsAureo2_4_3005_A.txt')
f_A.close()
#total_N_A=G1_A.number_of_nodes()
total_N_A=G_A.number_of_nodes()

#Gcc_A = sorted(nx.connected_components(G1_A), key=len, reverse=True)
#G_A = G1_A.subgraph(Gcc_A[0])

B_A=(nx.betweenness_centrality(G_A))
C_A=(nx.closeness_centrality(G_A))
D_A=(nx.degree_centrality(G_A))
E_A=(nx.eigenvector_centrality_numpy(G_A))
P_A=(nx.pagerank(G_A))
total_B_A=0.0
total_C_A=0.0
total_D_A=0.0
total_E_A=0.0
total_P_A=0.0
#total_N_A=0.0

for i in G_A.nodes:
	#total_N_A+=1.0
	total_B_A+=float(B_A[str(i)])
	total_C_A+=float(C_A[str(i)])
	total_D_A+=float(D_A[str(i)])
	total_E_A+=float(E_A[str(i)])
	total_P_A+=float(P_A[str(i)])

#############################
	
f_B=open('edge_list_EsAureo2_4_3005_B.txt', 'rb')
#G1_B=nx.Graph()
#G1_B=nx.read_edgelist('edge_list_EsAu1_homodimer_B.txt')
G_B=nx.Graph()
G_B=nx.read_edgelist('edge_list_EsAureo2_4_3005_B.txt')
f_B.close()
#total_N_B=G1_B.number_of_nodes()
total_N_B=G_B.number_of_nodes()

#Gcc_B = sorted(nx.connected_components(G1_B), key=len, reverse=True)
#G_B = G1_B.subgraph(Gcc_B[0])

B_B=(nx.betweenness_centrality(G_B))
C_B=(nx.closeness_centrality(G_B))
D_B=(nx.degree_centrality(G_B))
E_B=(nx.eigenvector_centrality_numpy(G_B))
P_B=(nx.pagerank(G_B))
total_B_B=0.0
total_C_B=0.0
total_D_B=0.0
total_E_B=0.0
total_P_B=0.0
#total_N_B=0.0

for i in G_B.nodes:
	#total_N_B+=1.0
	total_B_B+=float(B_B[str(i)])
	total_C_B+=float(C_B[str(i)])
	total_D_B+=float(D_B[str(i)])
	total_E_B+=float(E_B[str(i)])
	total_P_B+=float(P_B[str(i)])
	
f_results=open('all_centrality_measures_results.txt', 'w')
#f_results.write('%s\t%s\t%s\t%s\t%s\n'%('Measure', 'relative_value' 'av_dimer', 'av_chain_A', 'av_chain_B'))
f_results.close()

av_B_dimer=total_B_dimer/float(total_N_dimer)
av_B_A=total_B_A/float(total_N_A)
av_B_B=total_B_B/float(total_N_B)
retative_B=(av_B_A+av_B_B-av_B_dimer)/float(av_B_A+av_B_B)

av_C_dimer=total_C_dimer/float(total_N_dimer)
av_C_A=total_C_A/float(total_N_A)
av_C_B=total_C_B/float(total_N_B)
retative_C=(av_C_A+av_C_B-av_C_dimer)/float(av_C_A+av_C_B)

av_D_dimer=total_D_dimer/float(total_N_dimer)
av_D_A=total_D_A/float(total_N_A)
av_D_B=total_D_B/float(total_N_B)
retative_D=(av_D_A+av_D_B-av_D_dimer)/float(av_D_A+av_D_B)

av_E_dimer=total_E_dimer/float(total_N_dimer)
av_E_A=total_E_A/float(total_N_A)
av_E_B=total_E_B/float(total_N_B)
retative_E=(av_E_A+av_E_B-av_E_dimer)/float(av_E_A+av_E_B)

av_P_dimer=total_P_dimer/float(total_N_dimer)
av_P_A=total_P_A/float(total_N_A)
av_P_B=total_P_B/float(total_N_B)
retative_P=(av_P_A+av_P_B-av_P_dimer)/float(av_P_A+av_P_B)

f_results=open('all_centrality_measures_results.txt', 'a')
f_results.write('%s\t%8.5f\t%8.5f\t%8.5f\t%8.5f\n'%('B', retative_B, av_B_dimer, av_B_A, av_B_B))
f_results.write('%s\t%8.5f\t%8.5f\t%8.5f\t%8.5f\n'%('C', retative_C, av_C_dimer, av_C_A, av_C_B))
f_results.write('%s\t%8.5f\t%8.5f\t%8.5f\t%8.5f\n'%('D', retative_D, av_D_dimer, av_D_A, av_D_B))
f_results.write('%s\t%8.5f\t%8.5f\t%8.5f\t%8.5f\n'%('E', retative_E, av_E_dimer, av_E_A, av_E_B))
f_results.write('%s\t%8.5f\t%8.5f\t%8.5f\t%8.5f\n'%('P', retative_P, av_P_dimer, av_P_A, av_P_B))
f_results.close()



