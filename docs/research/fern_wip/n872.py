import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n871 import *; from n868 import X
OA=J0+A1
G=dict(V)
G.update({
'po':R(('    p = (char*)gs.cstr();','    p = (char*)gs.my();')),
'np':R(('char* p, u32 be','const char* p, u32 be'),('p = (char*)gs.cstr();','p = gs.cstr();')),
'pu':R(('  if (*g.cstr() != 127','  if (g.cstr()[0] != 127')),
'pp':R(('d = putc(d, p, 1); ++p; --n;','d = putc(d, p++, 1); --n;')),
'pp2':R(('d = putc(d, p, 1); ++p; --n;','d = putc(d, p, 1); --n; ++p;')),
'rk':R(('p += k; n -= k;','n -= k; p += k;')),
'rk2':R(('    p += k; n -= k;\n  }\n  if ((r','    n -= k; p += k;\n  }\n  if ((r')),
'pt':R(('p += k; n -= k;','p = r + 1; n -= k;'),('char* p, u32 be','const char* p, u32 be'),('p = (char*)gs.cstr();','p = gs.cstr();')),
'tr0':R(('d = rep(d, e0, tr); tr = 0;','d = rep(d, e0, tr);\n    tr = 0;')),
'nt':R(('d = rep(d, e0, tr); tr = 0;','d = rep(d, e0, tr);')),
'an':R(("gs.appends(p, n);\n    const char* e;","const char* e;\n    gs.appends(p, n);")),
'rr':R(("  const char* r = mchr_@(p, pt[0], n);\n  if (r != 0) {","  const char* r;\n  if ((r = mchr_@(p, pt[0], n)) != 0) {")),
'rs':R(("  const char* r = mchr_@(p, pt[0], n);\n  if (r != 0) {","  const char* r = mchr_@(p, pt[0], n);\n  if (r) {")),
})
if __name__=='__main__':
  J=[]
  for g in G:
    for x in ('0','lab'):
      def f(t): 
        t=G[g](t) if g!='0' and g!='psg' else t
        if 'bool sg = ' in t: t=V['psg'](t)
        return X[x](t)
      try: J.append((fp(OA,31,f),g+'/'+x))
      except AssertionError: pass
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r]);open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])
