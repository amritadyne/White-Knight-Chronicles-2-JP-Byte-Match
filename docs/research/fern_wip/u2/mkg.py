import os; S=os.environ['S']
exec(open(S+'/u2/ps7.py').read().split("if __name__")[0])
for (i,j),v in zip(N,V):
    if (i,j) in((0,3),(0,4),(1,3),(1,4),(3,3),(3,4)): open(S+'/dl_ffi/dl_g%d%d.c'%(i,j),'w').write(v)
