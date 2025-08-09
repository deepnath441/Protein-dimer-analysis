import networkx as nx
from numpy import linalg as LA
import math

f=open('edge_list_EsAureo2_4_3005_dimer.txt', 'rb')
G=nx.Graph()
G=nx.read_edgelist('edge_list_EsAureo2_4_3005_dimer.txt')
f.close()

f_A=open('edge_list_EsAureo2_4_3005_A.txt', 'rb')
G_A=nx.Graph()
G_A=nx.read_edgelist('edge_list_EsAureo2_4_3005_A.txt')
f_A.close()

f_B=open('edge_list_EsAureo2_4_3005_B.txt', 'rb')
G_B=nx.Graph()
G_B=nx.read_edgelist('edge_list_EsAureo2_4_3005_B.txt')
f_B.close()

f2= open('all_data_of_participation_coefficient_EsAureo2_4_3005.txt').readlines()
count_node=int(len(f2))
f3=open('non-zero_participation_coefficient_EsAureo2_4_3005.txt', 'w')
#f3.write('%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n'%('#node_id', 'residue', 'residue_name', 'chain', '(Participation co.)', '(neighbors_from_A)', '(neighbors_from_B)', '(total_neighbors)'))
f3.close()

total_participation_co=[]
for i in range(1,count_node):
	if float(f2[i].split()[4])!=0.0:
		total_participation_co.append(float(f2[i].split()[4]))
		f3=open('non-zero_participation_coefficient_EsAureo2_4_3005_dimer.txt', 'a')
		f3.write('%s\n'%(f2[i]))
		f3.close()
	else:
		pass
		
f4=open('av_participation_coefficient_and_energy_EsAureo2_4_3005_dimer.txt', 'w')
#f4.write('%s\t%s\t%s\t%s\t%s\n'%('#(av Participation co.)', '(energy_dimer)', '(energy_A)', '(energy_B)', '(relative_energy)'))
f4.close()
		
av_participation_co=sum(total_participation_co)/float(len(total_participation_co))

A=nx.adjacency_matrix(G)

adjacency_matrix=A.todense() #laplacian

eigenvals, eigenvecs= LA.eig(adjacency_matrix)

sum_eigenvals=0.0
for i in range(len(eigenvals)):
	sum_eigenvals+=abs(eigenvals[i])
	


A_A=nx.adjacency_matrix(G_A)

adjacency_matrix_A=A_A.todense() #laplacian

eigenvals_A, eigenvecs_A= LA.eig(adjacency_matrix_A)

sum_eigenvals_A=0.0
for i in range(len(eigenvals_A)):
	sum_eigenvals_A+=abs(eigenvals_A[i])
	
	
A_B=nx.adjacency_matrix(G_B)

adjacency_matrix_B=A_B.todense() #laplacian

eigenvals_B, eigenvecs_B= LA.eig(adjacency_matrix_B)

sum_eigenvals_B=0.0
for i in range(len(eigenvals_B)):
	sum_eigenvals_B+=abs(eigenvals_B[i])
	
relative_graph_energy=(sum_eigenvals-sum_eigenvals_A-sum_eigenvals_B)/float(G.number_of_nodes())
	
f4=open('av_participation_coefficient_and_energy_EsAureo2_4_3005_dimer.txt', 'a')
f4.write('%10.5f\t%10.5f\t%10.5f\t%10.5f\t%10.5f\t%10.5f\n'%(av_participation_co, sum(total_participation_co)/float(G.number_of_nodes()), sum_eigenvals, sum_eigenvals_A, sum_eigenvals_B, relative_graph_energy))
f4.close()


	

