import sys,os,re;sys.argv=['x','1','1']
from vpd import *
s0=open(S+'/vp_00c2fec0.cpp').read();T=bat.target('00c2fec0')
O='  const T* pw_ = w.p; T* pw = (T*)pw_;\n'
m=re.search(r'struct Ic \{ ([^;]*;)',s0); print(m.group(0))
D={'plain':m.group(1),'un':'union { T* p; u32 u; };','arr1':'T* p; char z[0];','bf':'T* p; u32 : 0;'}
Q={'0':O,'1':'  T* pw = w.p;\n','2':'  It w1 = w; T* pw = w1.p;\n','3':'  T* pw = base(w);\n'}
if 'T* p; u32' not in D['un']: pass
V={}
for a in D:
    for b in Q:
        V[a,b]=s0.replace(m.group(0),'struct Ic { '+D[a]).replace(O,Q[b])
V['un','u']=V['un','1'].replace('  T* pw = w.p;\n','  T* pw = (T*)w.u;\n')
def f(t):
    i,(n,z)=t; r=compf('8insert_nE',i,z,['-O2']); return n,(bat.sc(T,r[1]),len(r[1])) if r!='x' else ERR[-1][-200:]
for x in ThreadPool(4).map(f,list(enumerate(V.items()))): print(x)
