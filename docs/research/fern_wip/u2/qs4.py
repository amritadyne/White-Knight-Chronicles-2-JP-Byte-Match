from qs3 import *
d='struct C { u32 z[5]; u32 m_20; };\n'
def O(sig,x=''): return 'struct O { inline %s { return a%s->m_20 < b%s->m_20; } };\n'%(sig,x,x)
R='hkBool operator()(const D& a, const D& b)'; 
p1='typedef C* D;\n'; p2='struct D { C* p; };\n'
A=[(p1+O(R),BD,'ref'),(p1+O('hkBool operator()(D a, D b)'),BD,'val'),(p1+O('bool operator()(const D& a, const D& b)'),BD,'bool'),(p2+O(R,'.p'),BD,'st'),(p2+O('bool operator()(const D& a, const D& b)','.p'),BD,'stbool'),(p1+O(R+' const'),BD,'constop')]
sw={'e2':'T e = a[j]; a[j] = a[i]; a[i] = e;','ptr':'T* x = a + i; T* y = a + j; T e = *x; *x = *y; *y = e;'}
for k,v in sw.items(): A.append((p1+O(R),body('less(a[j], m)','less(m, a[i])',v),k))
A.append((p1+O(R),body('less(*(a + j), m)','less(m, *(a + i))','T e = *(a + i); *(a + i) = *(a + j); *(a + j) = e;'),'deref'))
A.append((p1+O(R),body('less(j[a], m)','less(m, i[a])','T e = i[a]; i[a] = j[a]; j[a] = e;'),'rev'))
A.append((p1+O(R),BD.replace('T m = a[(d + h) >> 1];','const T m = a[(d + h) >> 1];'),'cm'))
A.append((p1+O(R),BD.replace('T m = a[(d + h) >> 1];','const T& m0 = a[(d + h) >> 1]; T m = m0;'),'cr'))
A.append((p1+O(R),BD.replace('int i, j;\nbegin: i = h; j = d; {','\nbegin: int i = h; int j = d; {').replace('goto begin; }','goto begin; }'),'decl'))
A.append((p1+O(R),BD.replace('int i, j;\nbegin: i = h; j = d; {','int i, j; T m;\nbegin: i = h; j = d; {').replace('{ T m =','{ m ='),'decm'))
for c in A:
    r,Rr=sweep('00e045b8',[(d+c[0],c[1]+Q)],0,256,8,0)
    T=bat.target('00e045b8'); k=min(range(len(r)),key=lambda i:r[i]); print(c[2],r[k],sum('add r10,r28,r0'==x for x in (Rr[k][1] if not isinstance(Rr[k],str) else [])),sum('add r10,r28,r0'==x for x in T))
