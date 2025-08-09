import networkx as nx

f_dimer=open('edge_list_EsAureo2_4_3005_dimer.txt', 'rb')
G_dimer=nx.Graph()
G_dimer=nx.read_edgelist('edge_list_EsAureo2_4_3005_dimer.txt')
f_dimer.close()

I_dimer=nx.information_centrality(G_dimer)

f2= open('all_data_of_participation_coefficient_EsAureo2_4_3005.txt').readlines()
count_node=int(len(f2))
I_dimer_non_zero_P=[]
count_N_non_zero_P=0.0
total_N_dimer=float(G_dimer.number_of_nodes())
total_I_dimer=0.0
for i in range(1,count_node):
	total_I_dimer+=float(I_dimer[(f2[i].split()[0])])
	if float(f2[i].split()[4])!=0.0:
		count_N_non_zero_P+=1.0
		I_dimer_non_zero_P.append(float(I_dimer[(f2[i].split()[0])]))
	else:
		pass
		
f_A=open('edge_list_EsAureo2_4_3005_A.txt', 'rb')
G_A=nx.Graph()
G_A=nx.read_edgelist('edge_list_EsAureo2_4_3005_A.txt')
f_A.close()

I_A=(nx.information_centrality(G_A))
total_I_A=0.0
total_N_A=0.0
#print(I_A)
for i in range(1,int(len(I_A))):
	#print(i)
	total_I_A+=float(I_A[str(i)])
	total_N_A+=1.0
	
	
f_B=open('edge_list_EsAureo2_4_3005_B.txt', 'rb')
G_B=nx.Graph()
G_B=nx.read_edgelist('edge_list_EsAureo2_4_3005_B.txt')
f_B.close()

I_B=(nx.information_centrality(G_B))
total_I_B=0.0
total_N_B=0.0
for i in range(1,int(len(I_B))):
	total_I_B+=float(I_B[str(i)])
	total_N_B+=1.0



f_dimer_results=open('information_centrality_results_dimer.txt', 'w')
#f_dimer_results.write('%s\t%s\t%s\t%s\t%s\t%s\t%s\n'%('#model', 'N_P', 'N', 'I_P/N_P', 'I/N', '(I/N)_A', '(I/N)_B'))
f_dimer_results.close()
		
f_dimer_results=open('information_centrality_results_dimer.txt', 'a')
f_dimer_results.write('%s\t%d\t%d\t%8.5f\t%8.5f\t%8.5f\t%8.5f\n'%('EsAureo2_4_3005', count_N_non_zero_P, total_N_dimer, sum(I_dimer_non_zero_P)/float(count_N_non_zero_P), total_I_dimer/float(total_N_dimer), total_I_A/total_N_A, total_I_B/total_N_B))
f_dimer_results.close()
