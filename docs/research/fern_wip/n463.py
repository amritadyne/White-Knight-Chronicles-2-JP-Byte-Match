import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
HK=['-O3','-fno-strict-aliasing','-fno-exceptions']
P='''#include "wkc2.h"
struct K { u8 a, b; u16 c; @O };
struct Ls { K e[8]; u8 p; u8 n; int add(int, int, const K& k); int size() const { return n; } K& operator[](int i) { return e[i]; }
 int fnd(const K& k) const { for (int i = n - 1; i >= 0; i--) if (e[i].a == k.a && e[i].b == k.b) return i; return -1; }
 int fnd2(const K& k, int s) const { for (int i = s - 1; i >= 0; i--) if (e[i].a == k.a && e[i].b == k.b) return i; return -1; }
 bool has(const K& k, int s) const { for (int i = s - 1; i >= 0; i--) if (e[i].a == k.a && e[i].b == k.b) return true; return false; } };
int Ls::add(int, int, const K& k) { %s }
'''
A='e[s] = k; n++; r = s;'; A2='e[s].a = k.a; e[s].b = k.b; e[s].c = k.c; n++; r = s;'
B=[]
for a in (A,A2):
  B+=['int r = -1; int s = n; if (s <= 8 && fnd2(k, s) < 0 && s < 8) { %s } return r;'%a,
  'int r = -1; int s = n; if (s <= 8 && !has(k, s) && s < 8) { %s } return r;'%a,
  'int r = -1; int s = n; if (s <= 8) { if (has(k, s)) r = -1; else if (s < 8) { %s } else r = -1; } return r;'%a,
  'int r = -1; int s = n; if (s <= 8) { for (int i = s - 1; i >= 0; i--) { if (e[i].a == k.a && e[i].b == k.b) { r = -1; goto end; } } if (s < 8) { %s } else r = -1; } end: return r;'%a,
  'int r = -1; int s = n; if (s > 8) goto end; for (int i = s - 1; i >= 0; i--) { if (e[i].a == k.a && e[i].b == k.b) goto end; } if (s < 8) { %s } end: return r;'%a,
  'int r; int s = n; if (s > 8) r = -1; else { int i; for (i = s - 1; i >= 0; i--) { if (e[i].a == k.a && e[i].b == k.b) break; } if (i >= 0) r = -1; else if (s < 8) { %s } else r = -1; } return r;'%a,
  'int r; int s = n; if (s > 8) { r = -1; goto end; } { for (int i = s - 1; i >= 0; i--) { if (e[i].a == k.a && e[i].b == k.b) { r = -1; goto end; } } } if (s >= 8) { r = -1; goto end; } %s end: return r;'%a,
  'int r; int s = n; if (s > 8) { r = -1; goto end; } { for (int i = s - 1; i >= 0; i--) { if (e[i].a == k.a && e[i].b == k.b) { r = -1; goto end; } } } r = -1; if (s < 8) { %s } end: return r;'%a,
  'int r = -1; int s = n; if (s > 8) goto end; r = -1; for (int i = s - 1; i >= 0; i--) { if (e[i].a == k.a && e[i].b == k.b) { goto end; } } r = -1; if (s < 8) { %s } end: return r;'%a]
J=[(P.replace('%s',x).replace('@O',o),'%d%s'%(i,o[:1])) for i,x in enumerate(B) for o in ('','void operator=(const K& o) { a = o.a; b = o.b; c = o.c; }')]
if __name__=='__main__':
  r=run('01021080','_ZN2Ls3addEiiRK1K',J,HK); print([(z[0],J[z[2]][1],z[1][:300] if z[0]>9000 else '') for z in r][:14]); open(S+'/w66.cpp','w').write(J[r[0][2]][0])
