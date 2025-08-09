import networkx as nx
import numpy as np
from numpy import zeros,sqrt,ones,diff
#from math import *
import math

f_u = open('all_data_for_paper.txt').readlines()
count_u=int(len(f_u))
r_u=[]
summ=0.0
for u in range(1,count_u):
	#print(f_u[u].split()[4])
	r_u.append(float(f_u[u].split()[4]))

av=sum(r_u)/float(len(r_u))
deviation=0.0
for u in range(count_u-1):
	deviation+=(r_u[u]-av)**2.0
sd=(math.sqrt(deviation/float(len(r_u))))
sd1=av-(1.0*sd)
#sd1=av+(1.0*sd)
#print sd
#m=max(r_u)
#m=min(r_u)

f3=open('I_10sd_stable.txt', 'w')
#f3=open('total_entropy_15sd_all.txt', 'w')
f3.close()

for u in range(1,count_u):
	if (float(f_u[u].split()[4]))<=sd1:
		f3=open('I_10sd_stable.txt', 'a')
		#f3=open('total_entropy_15sd_all.txt', 'a')
		f3.write('%s\t%s\n'%((f_u[u].split()[0]), (float(f_u[u].split()[4]))))
		f3.close()
	else:
		pass
