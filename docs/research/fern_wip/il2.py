from il1 import *
SZ=re.search(r'  void sz\(int k\) \{.*?n = k; \} \};\n',t,re.S).group(0)
def mk(g,rd,ord_,g2,ref):
  D={'a':'for (int i = k; i < n; i++) d[i].~A3();','b':'for (int i = k; i < o; i++) d[i].~A3();','c':'for (int i = 0; i < o - k; i++) d[k + i].~A3();','d':'for (int i = o - 1; i >= k; i--) d[i].~A3();'}[g]
  R={'p':'if (((const Pq*)this)->cap() < w) rs(w, sizeof(A3));','s':'if (cap() < w) rs(w, sizeof(A3));','n':'rx(w);'}[rd]
  I={'0':'c = 0x80000000; n = 0; d = 0;','1':'d = 0; n = 0; c = 0x80000000;','2':'new (this) Ar<A3>;'}[ord_]
  C={'a':'for (int i = o; i < k; i++) new (&d[i]) A3;','b':'for (int i = n; i < k; i++) new (d + i) A3;','c':'{ A3* const p = d + o; for (int i = 0; i < k - o; i++) new (p + i) A3; }'}[g2]
  return 'void rx(int w) { if (((const Pq*)this)->cap() < w) rs(w, sizeof(A3)); }\n  void sz(int k) { const int o = n; if (k < o) { %s } else { const int f = c; const int cp = f & 0x3fffffff; if (cp < k) { int c2 = 2 * cp; int w = k < c2 ? c2 : k; A3* const od = d; %s %s { A3* const nd = d; for (int i = 0; i < o; i++) new (nd + i) A3(od[i]); } n = o; for (int i = 0; i < o; i++) od[i].~A3(); if (f >= 0) TM->de(od, cp * sizeof(A3), 24); } %s } n = k; } };\n'%(D,I,R,C)
b=t.replace('struct AA : Ar<A3> {','struct Pq { void* d; int n; int c; int cap() const { return c & 0x3fffffff; } };\nstruct AA : Ar<A3> {')
J=[(b.replace(SZ,mk(*k)),k) for k in itertools.product('abc','ps','012','abc','0')]
if __name__=='__main__': init('00cc5700',t); ev(J,out='hp/il2',top=8); s=open(S+'/hp/il2.cpp').read(); show(s,w=170)
