import sys,random,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
w=int(sys.argv[1]); random.seed(int(sys.argv[2]))
x,f,ad,sy,lab=(('_00bafa54','w43.cpp','00baf4d4','_ZN10W_00bafa54C2Ev','n'),('_00bb41b4','w42.cpp','00bb46bc','_ZN10W_00bb41b4C2Ev','w'))[w]
t=open(S+'/'+f).read(); B='Lc@) { init(); }'.replace('@',x)
b=t
L=[' for (int i = 0; i < 2; ++i) ;',' for (int i = 0; i < 1; ++i) ;',' for (int i = 0; i < 9; ++i) ;',' for (int i = 0; i < 2; ++i) ; for (int i = 0; i < 2; ++i) ;',' for (int i = 0; i < 2; ++i) for (int j = 0; j < 2; ++j) ;',' { int n = 2; do ; while (--n); }']
K=[('Lc@) { init();','Lc@) {% init();'),('ipf = &pf; }','ipf = &pf;% }'),('ipc = &pc; }','ipc = &pc;% }'),('ch(0) { init(s, x);','ch(0) {% init(s, x);'),('ch(0) { init(s, x); }','ch(0) { init(s, x);% }'),('Os@(Sb@<E>* s, bool x) {','Os@(Sb@<E>* s, bool x) {%'),('Os@(Sb@<E>* s, bool x) { init(s, x);','Os@(Sb@<E>* s, bool x) { init(s, x);%'),('g_01435080[0]);','g_01435080[0]);%'),('g_01435080[1]);','g_01435080[1]);%'),('g_01435080[2]);','g_01435080[2]);%'),('if (d) {','if (d) {%'),('= 1; d','= 1;% d'),('{ ini(f, 0); }','{ ini(f, 0);% }'),('{ ini(f, 0); }','{% ini(f, 0); }'),('cvt = 0; }','cvt = 0;% }'),('cin@.tie(&cout@);','cin@.tie(&cout@);%'),('cerr@.tie(&cout@);','cerr@.tie(&cout@);%'),('cerr@.setf(2);','cerr@.setf(2);%'),('bool d;','bool d;%'),('k(2); if (0','k(2);% if (0'),('new (&cerr@)','{% } new (&cerr@)'),('(&fin@, true);','(&fin@, true);%'),('(&fout@, true);','(&fout@, true);%')]
K+=[('clog@.tie(&cout@);','clog@.tie(&cout@);%'),('clog@.tie(&cout@); }','clog@.tie(&cout@); }%'),('clog@.tie(&cout@);','% clog@.tie(&cout@);'),('cerr@.setf(2);','%cerr@.setf(2);'),('{ ti = o; }','{ ti = o;% }'),('{ fl |= f; }','{ fl |= f;% }')]
K=[(u.replace('@',x),w.replace('@',x)) for u,w in K]; K=[k for k in K if k[0] in b]; J=[(b,())]
lk='{ Lk@ k(2); if (0 <= g_C) { ++g_C; d = false; } else { g_C = 1; d = true; } }'.replace('@',x).replace('g_C','g_0141e420' if w else 'g_0141e3b8'); assert lk in b
C='g_0141e420' if w else 'g_0141e3b8'
ALT=[(lk,lk),(lk,('{ Lk@ k(2); d = false; if (0 <= g_C) ++g_C; else { g_C = 1; d = true; } }').replace('@',x).replace('g_C',C)),(lk,('{ Lk@ k(2); if (g_C < 0) { g_C = 1; d = true; } else { ++g_C; d = false; } }').replace('@',x).replace('g_C',C)),(lk,('{ Lk@ k(2); if (__builtin_expect(0 <= g_C, 1)) { ++g_C; d = false; } else { g_C = 1; d = true; } }').replace('@',x).replace('g_C',C)),(lk+' if (d) {',lk+' if (__builtin_expect(d, 0)) {'),(lk+' if (d) {',lk+' if (__builtin_expect(d, 1)) {'),(lk+' if (d) {',lk+' if (!d) return; {'),(lk+' if (d) {',lk+' if (!d) ; else {')]
for n,a in enumerate(ALT):
  assert a[0] in b,n; J.append((b.replace(*a),('A',n)))
for i in range(len(K)):
  for l in range(len(L)): 
    if len(J)<140: J.append((b.replace(K[i][0],K[i][1].replace('%',L[l])),((i,l),)))
while len(J)<330:
  na=random.randrange(len(ALT)); q=b.replace(*ALT[na]); c=[('A',na)]
  for i in random.sample(range(len(K)),random.choice((2,3,3,4,5))):
    if K[i][0] in q: l=random.randrange(len(L)); q=q.replace(K[i][0],K[i][1].replace('%',L[l])); c.append((i,l))
  J.append((q,tuple(c)))
R=run(ad,sy,J,['-O2']); D={}
for q in R: D.setdefault(q[0],[]).append(J[q[2]][1])
for s in sorted(D)[:7]: print(lab,s,len(D[s]),D[s][:4])
open(S+'/w45%s.cpp'%lab,'w').write(J[R[0][2]][0])
