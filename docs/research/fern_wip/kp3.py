from hv1 import *; import itertools
src=open(S+'/kp1.py').read(); src=src[src.index("A+='''"):src.index("w=sys.argv")]
from pm import PM as A
exec(src)
s=A+'''struct R3 : M3 { SR det() const; };
PRE
SR R3::det() const { BODY }
// as ._ZNK2R33detEv 00cc0904
'''
init('00cc0904',s.replace('BODY','').replace('PRE','')); J=[]
# row getter: inline void row(W& o, int i) const / order variants
Hs=[]
Ac={'uf':'((const UF&)%s).f[i]','at':'%s.at(i)','ptr':'((const float*)&%s)[i]'}
Cs=[('','a','b','c'),('','a','col(1)','col(2)'),('const W& c1 = col(1); const W& c2 = col(2); ','a','c1','c2'),('','(*this)','col(1)','col(2)'),('const W& c1 = col(1); const W& c2 = col(2); ','(*this)','c1','c2'),('const W& c0 = col(0); const W& c1 = col(1); const W& c2 = col(2); ','c0','c1','c2'),('','col(0)','col(1)','col(2)')]
St=['set4(o, %s, %s, %s, 0.0f);','((UF&)o).f[0] = %s; ((UF&)o).f[1] = %s; ((UF&)o).f[2] = %s; ((UF&)o).i[3] = 0;','((UF&)o).f[0] = %s; ((UF&)o).f[1] = %s; ((UF&)o).f[2] = %s; ((UF&)o).f[3] = 0.0f;','o.at(0) = %s; o.at(1) = %s; o.at(2) = %s; o.at(3) = 0.0f;','const float x = %s, y = %s, z = %s; ((UF&)o).f[0] = x; ((UF&)o).f[1] = y; ((UF&)o).f[2] = z; ((UF&)o).i[3] = 0;','UF u; u.f[0] = %s; u.f[1] = %s; u.f[2] = %s; u.i[3] = 0; o.q = u.q;']
Us=['W u; row(u, 0); W v; row(v, 1); W w; row(w, 2); W x; x.crs(v, w); return SR(hd(u, x));','M3 r; row(r.a, 0); row(r.b, 1); row(r.c, 2); W x; x.crs(r.b, r.c); return SR(hd(r.a, x));','M3 r; for (int i = 0; i < 3; i++) row(r.col(i), i); W x; x.crs(r.b, r.c); return SR(hd(r.a, x));','W r[3]; row(r[0], 0); row(r[1], 1); row(r[2], 2); W x; x.crs(r[1], r[2]); return SR(hd(r[0], x));','M3 r; row(r.col(0), 0); row(r.col(1), 1); row(r.col(2), 2); W x; x.crs(r.col(1), r.col(2)); return SR(hd(r.col(0), x));','SR o_; W u; row(u, 0); W v; row(v, 1); W w; row(w, 2); W x; x.crs(v, w); o_.v = hd(u, x); return o_;']
for (a,c),(b,ac),(d,st),(e,u) in itertools.product(enumerate(Cs),Ac.items(),enumerate(St),enumerate(Us)):
  g='inline void M3::row(W& o, int i) const { '+c[0]+st%tuple(ac%x for x in c[1:])+' }'
  J.append((s.replace('struct M3 { W a, b, c;','struct M3 { W a, b, c; inline void row(W& o, int i) const; inline void tr(const M3& m);').replace('PRE',g).replace('BODY',u),(a,b,d,e)))
t=re.search(r'inline void M3::tr\(const M3& m\) \{.*?\}\n',open(S+'/hp/km3.cpp').read())[0]
for k,u in enumerate(['M3 r; r.tr(*this); W x; x.crs(r.b, r.c); return SR(hd(r.a, x));','M3 r; r.tr(*this); W x; x.crs(r.col(1), r.col(2)); return SR(hd(r.col(0), x));','M3 r; r.tr(*this); const W& b = r.col(1); const W& c = r.col(2); W x; x.crs(b, c); return SR(hd(r.a, x));']):
  J.append((s.replace('struct M3 { W a, b, c;','struct M3 { W a, b, c; inline void row(W& o, int i) const; inline void tr(const M3& m);').replace('PRE',t).replace('BODY',u),('tr',k)))
print(len(J)); ev(J,out='hp/kp3',top=6); raw(open(S+'/hp/kp3.cpp').read(),n=0,m=60)
