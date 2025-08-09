f1 = open('EsAureo2_4_3005.txt').readlines()
count_1=int(len(f1))

f3=open('EsAureo2_4_3005_A.txt', 'w')
f3.close()
f4=open('EsAureo2_4_3005_B.txt', 'w')
f4.close()
		
for i in range(count_1):
	if f1[i].split()[0]=='ATOM' and f1[i].split()[4]=='A':
		f3=open('EsAureo2_4_3005_A.txt', 'a')
		f3.write('%s'%(f1[i]))
		f3.close()
	else:
		pass
		
for i in range(count_1):
	if f1[i].split()[0]=='ATOM' and f1[i].split()[4]=='B':
		f4=open('EsAureo2_4_3005_B.txt', 'a')
		f4.write('%s'%(f1[i]))
		f4.close()
	else:
		pass
		
		
		


