import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n872 import *
Q='''    d = putc(d, io.flags() & 4 ? "E" : "e", 1);
    p += k; n -= k;
'''
N0=R(('d = rep(d, e0, tr); tr = 0;','d = rep(d, e0, tr);'))
W={}
for nm,q in (('a','    d = putc(d, io.flags() & 4 ? "E" : "e", 1);\n    p += k; n -= k; tr = 0;\n'),('b','    d = putc(d, io.flags() & 4 ? "E" : "e", 1);\n    tr = 0; p += k; n -= k;\n'),('c','    d = putc(d, io.flags() & 4 ? "E" : "e", 1);\n    p += k; tr = 0; n -= k;\n'),('d','    d = putc(d, io.flags() & 4 ? "E" : "e", 1);\n    p += k, n -= k, tr = 0;\n'),('n',Q)):
  W[nm]=lambda t,q=q: R((Q,q))(N0(t))
W['e']=lambda t: R(('  d = rep(d, e0, tr);\n  io.width(0);','  d = rep(d, e0, r != 0 ? 0 : tr);\n  io.width(0);'))(N0(t))
W['f']=lambda t: R(('  d = putg(d, p, n, ks);\n  d = rep(d, e0, tr);\n  io.width(0);','  if (r != 0) tr = 0;\n  d = putg(d, p, n, ks);\n  d = rep(d, e0, tr);\n  io.width(0);'))(N0(t))
if __name__=='__main__':
  J=[(fp(OA,31,lambda t:X[x](V[s](W[w](t)))),w+s+'/'+x) for w in W for s in ('0','psg') for x in ('0','lab')]
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r]);open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])
