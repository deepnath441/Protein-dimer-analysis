import networkx as nx
#import matplotlib.pyplot as plt

f=open('edge_list_EsAureo2_4_3005_dimer.txt', 'rb')
G=nx.Graph()
G=nx.read_edgelist('edge_list_EsAureo2_4_3005_dimer.txt')
f.close()

f2= open('node_identity_EsAureo2_4_3005_dimer.txt').readlines()
count_node=int(len(f2))
chain=[]
node=[]
residue=[]
residue_name=[]
for i in range(1,count_node):
	chain.append(f2[i].split()[2])
	residue.append(f2[i].split()[1])
	residue_name.append(f2[i].split()[3])
	node.append(f2[i].split()[0])
	#print(chain)

#for i in G.edges():
#	if chain[int(e[0])]!=chain[int(e[0])]:
		#calculate participation coefficient
		
f3=open('all_data_of_participation_coefficient_EsAureo2_4_3005.txt', 'w')
#f3.write('%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n'%('#node_id', 'residue', 'residue_name', 'chain', '(Participation co.)', '(neighbors_from_A)', '(neighbors_from_B)', '(total_neighbors)'))
f3.close()
for i in G.nodes:
	neighbors_of_A=0.0
	neighbors_of_B=0.0
	for j in G.neighbors(i):
		#print(j)
		#print(len(chain[0]))
		if chain[int(j)-1]=='A':
			#print('A')
			neighbors_of_A+=1.0
		elif chain[int(j)-1]=='B':
			#print('B',i)
			neighbors_of_B+=1.0
	total_neighbors=float(neighbors_of_A+neighbors_of_B)
	if chain[int(i)-1]=='A':
		P_i=1.0-(neighbors_of_A/total_neighbors)**2.0
	elif chain[int(i)-1]=='B':
		P_i=1.0-(neighbors_of_B/total_neighbors)**2.0
		
	f3=open('all_data_of_participation_coefficient_EsAureo2_4_3005.txt', 'a')
	f3.write('%d\t%s\t%s\t%s\t%10.5f\t%10.5f\t%10.5f\t%10.5f\n'%(int(i), residue[int(i)-1], residue_name[int(i)-1], chain[int(i)-1], P_i, neighbors_of_A, neighbors_of_B, total_neighbors))
	f3.close()
	
	
#nx.draw(G)
#plt.show()

