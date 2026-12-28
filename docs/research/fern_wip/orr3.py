import os,sys; S=os.environ['S']; sys.path.insert(0,S); from dual_c import comp
D='int g(int); void ff(int&); struct W { int v; W(int a) : v(a) {} operator int() const { return v; } }; struct W2 { int v; }; W2 gw(int);\n'
F={
'cr':('static inline int& oo(int& a, const int& b) { a = a | b; return a; }','oo(*st, g(1));'),
'crl':('static inline int& oo(int& a, const int& b) { a = a | b; return a; }','int r = g(1); oo(*st, r);'),
'cr2':('static inline int oo(const int& a, const int& b) { return a | b; }','int r = g(1); *st = oo(*st, r);'),
'cr3':('static inline int oo(const int& a, const int& b) { return a | b; }','*st = oo(*st, g(1));'),
'cr4':('static inline int oo(const int& a, const int& b) { return b | a; }','int r = g(1); *st = oo(r, *st);'),
'w':('','W w(g(1)); *st |= w;'),'w2':('','W2 w = gw(1); *st |= w.v;'),'w3':('','*st |= gw(1).v;'),'w4':('static inline W h() { return W(g(1)); }','*st |= h();'),'w5':('static inline W h() { return W(g(1)); }','int r = h(); *st |= r;'),
'ph':('','int r = g(1); if (*st) r |= 0; *st |= r;'),'lp':('','int r; do { r = g(1); *st |= r; } while (0);'),
'un':('union U { int i; unsigned u; };','U u; u.i = g(1); *st |= u.i;'),'un2':('union U { int i; unsigned u; };','U u; u.i = g(1); *st |= u.u;'),
'ar':('','int r[2]; r[1] = g(1); *st |= r[1];'),
'pt':('','int r = g(1); int* p = &r; *st |= *p;'),'ptr2':('static inline void aa(int* a, const int* b) { *a |= *b; }','int r = g(1); aa(st, &r);'),
'cp':('static inline int id(const int& a) { return a; }','*st |= id(g(1));'),'cp2':('static inline const int& id(const int& a) { return a; }','int r = g(1); *st |= id(r);'),
'ini':('','int r = 0; r = g(1); int s = *st; s |= r; *st = s;'),'st':('','static int q; q = g(1); *st |= q;'),
'inl':('static inline int k(int a) { int r = g(a); return r; }','int r = k(1); *st |= r;'),
'inl2':('static inline int k(int a) { int r = g(a); if (r & 2) return r; return r; }','int r = k(1); *st |= r;'),
}
if __name__=='__main__':
 for k,(d,b) in F.items():
  R=[]
  for tail in ('','cmp'):
    s='#include "wkc2.h"\n%s%s\nint fn_t(int* st) { %s %s }\n'%(D,d,b,'if (*st != 0) return 5; return 7;' if tail else 'return 9;')
    try: o=comp('_Z4fn_tPi',s,['-O2']); i=[x[:2] for x in o].index('bl'); R+=[x for x in o if x.startswith('or ')]+['LDafter' if any(x.startswith('lwz r') and '0(r' in x and '(r1)' not in x for x in o[i:]) else 'before']
    except Exception as e: R+=['err'+str(e)[:50]]
  print(k,R)
