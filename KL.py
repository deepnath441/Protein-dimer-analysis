import networkx as nx
import scipy
import numpy as np
import math

f_dimer=open('edge_list_EsAureo2_4_3005_dimer.txt', 'rb')
G_dimer=nx.Graph()
G_dimer=nx.read_edgelist('edge_list_EsAureo2_4_3005_dimer.txt')
f_dimer.close()

beta=10**(-4.0)

f_KL=open('KL_div.txt', 'w')
#f_KL.write('%d\t%d\t%d\t%d\t%d\t%f\t%f\n'%(beta,N_d,N_B,N_d_B,N_dimer,KL,KL_dlternate))
f_KL.close()

for i in range(8):

	L1_dimer=nx.laplacian_matrix(G_dimer)
	L_dimer=L1_dimer.todense() #laplacian

	rho_dimer_n=scipy.linalg.expm(-1.0*beta*L_dimer)
	rho_dimer_trace=float(np.trace(rho_dimer_n))
	rho_dimer=rho_dimer_n/rho_dimer_trace
	rho_dimer_log=scipy.linalg.logm(rho_dimer, disp=True)

	f_A=open('edge_list_EsAureo2_4_3005_A.txt', 'rb')
	G_A=nx.Graph()
	G_A=nx.read_edgelist('edge_list_EsAureo2_4_3005_A.txt')
	f_A.close()
	N_A=int(G_A.number_of_nodes())

	f_A_B=open('edge_list_EsAureo2_4_3005_A_B.txt', 'w')
	#f_d_B.write('%d\t%d\n'%(edge[0][1], edge[0][2]))
	f_A_B.close()

	for edge_A in G_A.edges:
		f_A_B=open('edge_list_EsAureo2_4_3005_A_B.txt', 'a')
		f_A_B.write('%d\t%d\n'%(int(edge_A[0]), int(edge_A[1])))
		f_A_B.close()

	f_B=open('edge_list_EsAureo2_4_3005_B.txt', 'rb')
	G_B=nx.Graph()
	G_B=nx.read_edgelist('edge_list_EsAureo2_4_3005_B.txt')
	f_B.close()
	N_B=G_B.number_of_nodes()

	for edge_B in G_B.edges:
		f_A_B=open('edge_list_EsAureo2_4_3005_A_B.txt', 'a')
		f_A_B.write('%d\t%d\n'%(int(edge_B[0])+N_A, int(edge_B[1])+N_A))
		f_A_B.close()

	f_A_B=open('edge_list_EsAureo2_4_3005_A_B.txt', 'rb')
	G_A_B=nx.Graph()
	G_A_B=nx.read_edgelist('edge_list_EsAureo2_4_3005_A_B.txt')
	f_A_B.close()
	N_A_B=G_A_B.number_of_nodes()
	N_dimer=G_dimer.number_of_nodes()

	#print(N_A,N_B,N_A_B,N_Aimer)

	L1_A_B=nx.laplacian_matrix(G_A_B)
	L_A_B=L1_A_B.todense() #laplacian

	rho_A_B_n=scipy.linalg.expm(-1.0*beta*L_A_B)
	rho_A_B_trace=float(np.trace(rho_A_B_n))
	rho_A_B=rho_A_B_n/rho_A_B_trace
	rho_A_B_log=scipy.linalg.logm(rho_A_B, disp=True)

	diff=(rho_dimer_log-rho_A_B_log)
	multi=np.matmul(rho_dimer_log, diff)
	KL=np.trace(multi)
	
	###########Brownstein
	
	rho_dimer_Alternate=L_dimer/float(np.trace(L_dimer))
	rho_dimer_Alternate_log=scipy.linalg.logm(rho_dimer_Alternate, disp=True)
	rho_A_B_Alternate=L_A_B/float(np.trace(L_A_B))
	rho_A_B_Alternate_log=scipy.linalg.logm(rho_A_B_Alternate, disp=True)
	
	diff_Alternate=(rho_dimer_Alternate_log-rho_A_B_Alternate_log)
	multi_Alternate=np.matmul(rho_dimer_Alternate_log, diff_Alternate)
	KL_Alternate=np.trace(multi_Alternate)
	
	############
	
	f_KL=open('KL_div.txt', 'a')
	f_KL.write('%s\t%f\t%d\t%d\t%d\t%d\t%f\t%f\n'%('EsAureo2_4_3005',beta,N_A,N_B,N_A_B,N_dimer,math.sqrt((KL.real)**2.0+(KL.imag)**2.0),math.sqrt((KL_Alternate.real)**2.0+(KL_Alternate.imag)**2.0)))
	f_KL.close()
	beta=beta*10.0
#print(KL)

f_KL_c=open('KL_div_c.txt', 'w')
f_KL_c.close()

nodes_dimer=[]
for i in G_dimer.nodes:
	nodes_dimer.append(float(G_dimer.degree[i]))
nodes_A_B=[]
for i in G_A_B.nodes:
	nodes_A_B.append(float(G_A_B.degree[i]))
#print(len(nodes_dimer),len(nodes_A_B))

KL_classical=0.0
for i in range(int(len(nodes_dimer))):
	KL_classical+=nodes_dimer[i]*(math.log(nodes_dimer[i],2.0)-math.log(nodes_A_B[i],2.0))
	
f_KL_c=open('KL_div_c.txt', 'w')
f_KL_c.write('%s\t%10.5f\t%10.5f\n'%('EsAureo2_4_3005', KL_classical, KL_classical/float(N_dimer)))
f_KL_c.close()
