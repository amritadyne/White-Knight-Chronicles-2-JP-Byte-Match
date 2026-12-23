# dump.py NEAR,NEAR ADDR OUTFILE: full source of the best near state
import sys,pickle; sys.path.insert(0,'tools'); from beam import *; import beam
P._worker_init(); C={}; a=int(sys.argv[2],16)
for f in sys.argv[1].split(','):
    x=pickle.load(open(f,'rb')).get(a)
    if x and (a not in C or x[0]<C[a][0]): C[a]=x
s,v=C[a]; d,c,k=v[-3:]; open(sys.argv[3],'w').write(file_text([],k,[(a,d,c)])); print(s)
