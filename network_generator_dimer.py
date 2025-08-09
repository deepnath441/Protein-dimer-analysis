import networkx as nx
import numpy as np
from numpy import zeros,sqrt,ones,diff
import math
f_u= open('EsAureo2_4_3005_dimer.txt').readlines()
count_u=int(len(f_u))
atom_id=[]
atom_name=[]
residue_name=[]
residue_id=[]
chain_name=[]
x=[]
y=[]
z=[]
f1=open('node_identity_EsAureo2_4_3005_dimer.txt', 'w')
f1.write('%s\t%s\t%s\t%s\n'%('#node_id', 'residue_id', 'chain_residue', 'residue_name'))
f1.close()
cutoff=4.5
for u in range(count_u):
	atom_id.append(int(f_u[u].split()[1]))
	atom_name.append((f_u[u].split()[2]))
	residue_name.append((f_u[u].split()[3]))
	residue_id.append(int(f_u[u].split()[5]))
	chain_name.append((f_u[u].split()[4]))
	x.append(float(f_u[u].split()[6]))
	y.append(float(f_u[u].split()[7]))
	z.append(float(f_u[u].split()[8]))


previous_residue=0
residue=[]
count_residue=0
chain_residue=[]
residue_name_sort=[]
for i in range(count_u):
	if residue_id[i]!=previous_residue:
		residue.append(residue_id[i])
		chain_residue.append(chain_name[i])
		residue_name_sort.append(residue_name[i])
		count_residue+=1
		previous_residue=residue_id[i]
	else:
		pass
node_number=0
for i in range(count_residue):
	node_number+=1
	f1=open('node_identity_EsAureo2_4_3005_dimer.txt', 'a')
	f1.write('%d\t%d\t%s\t%s\n'%(node_number, residue[i], chain_residue[i], residue_name_sort[i]))
	f1.close()

f_u_node= open('node_identity_EsAureo2_4_3005_dimer.txt').readlines()
count_u_node=int(len(f_u_node))
node_id=[]
for i in range(count_residue):
	node_id.append(int(f_u_node[i+1].split()[0]))

f2=open('edge_list_EsAureo2_4_3005_dimer.txt', 'w')
f2.close()
for j in range(count_residue):
	for k in range(count_residue):
		if node_id[j]<node_id[k]:
			residue_1=residue[j]
			residue_2=residue[k]
			chain_1=chain_residue[j]
			chain_2=chain_residue[k]
			d_ij_u_s=[]
			for l in range(count_u):
				if residue_id[l]==residue_1 and chain_name[l]==chain_1:
					for i in range(count_u):
						if residue_id[i]==residue_2 and chain_name[i]==chain_2:

							d_u=math.sqrt(((x[l]-x[i])**2.0)+((y[l]-y[i])**2.0)+((z[l]-z[i])**2.0))
							d_ij_u_s.append(float(d_u))
						else:
							pass
				else:
					pass
			#distance=sum(d_ij_u_s)/float(len(d_ij_u_s))
			distance=min(d_ij_u_s)
			if distance<=cutoff:
				#print(distance)
				f2=open('edge_list_EsAureo2_4_3005_dimer.txt', 'a')
				f2.write('%d\t%d\n'%(node_id[j], node_id[k]))
				f2.close()
			else:
				pass
		else:
			pass



