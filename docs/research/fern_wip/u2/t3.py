exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
import sys
t=open(S+'/u2/t2.py').read(); T2x=t
def seg(a,b,T=None): T=T or T2x; return T[T.index(a):T.index(b,T.index(a))]
T1x=open(S+'/u2/t1.py').read()
def many(a,O,n=16):
  best=None
  r=[bat.score(a,[o])[0][0] for o in O] if any(re.search(r'\n(?!extern|static|typedef|return|struct)[\w*]+ g_\w+;',o) for o in O) else bat.score(a,O)[0]
  k=min(range(len(r)),key=lambda i:r[i]); print(a,sorted(r)[:6],'best',k); go(a,[O[k]])
STS=['s->m_0 = s;','s->m_4 = s;','s->m_8 = -1;','s->m_12 = 0;']
INIS=['static inline void ini(Nd* s) { %s }\n'%' '.join(p) for p in itertools.permutations(STS)]+['static inline void ini(Nd* s) { %s }\n'%' '.join(p) for p in itertools.permutations(['s->m_0 = s->m_4 = s;']+STS[2:])]
W=sys.argv[1:]
if 'a' in W:
  exec(seg("H='typedef unsigned long size_t;","O=[]\nfor i in ('N.m_0",T1x)); H=H.replace('extern Gr g_','Gr g_')
  P='int f(const char* c) { memset(&g_01538a80_, 0, 76); fn_00aa5bb0(c, "sgx-res-nslot", &g_01538a80_.m_8, 64); g_01538a80_.m_4 = (Rs*)fn_00aa6780(g_01538a80_.m_8 * 424, 1); if (!g_01538a80_.m_4) return 0; ini(&g_01538a80_.m_%d); ini(&g_01538a80_.m_%d); fn_00aa4abc(&g_01538a80_.m_28, g_01538a80_.m_4, g_01538a80_.m_8, 424); g_01538a80_.m_0 = 1; return 1; }\n// as ._Z1fPKc 00a97090\n'
  many('00a97090',[H+i+P%q for i in INIS for q in ((12,28),(28,12))])
if 'b' in W:
  H=(BQ%'').replace('Gq g_01538acc_;','')
  i=H.index('extern "C" { void fn_00a7a920'); H=H[:i]+'struct Pq { char z[96]; }; struct Pt : Nd { int m_16, m_20; Nd m_24; Nd m_40; Pq m_56; char y[8]; int m_160, m_164; s64 m_168; float m_176, m_180, m_184; }; struct Gp { int z0; Nd m_4; Nd m_20; char z36[56]; Pq m_92; }; Gp g_01534c14_; extern "C" void* memcpy(void*, const void*, unsigned long);\n'
  a=H.index('static inline void ini'); e=H.index('\n',a)+1
  B='Nd* s0 = g_01534c14_.m_20.m_4; Pt* s; if (s0->m_8 >= 0) s = (Pt*)s0; else s = 0; if (!s) { %s return -1; } '%LG2('sgxport.c',608,'empty port slot\\n')
  Z='s->m_160 = 0; s->m_164 = -1; s->m_168 = 0; s->m_176 = 0; s->m_180 = 0; s->m_184 = 0;'
  O=[H[:a]+i+H[e:]+UL+INS+'int f(int k, int x) { '+B+q+' if (k == 1) s->m_56 = g_01534c14_.m_92; '+Z+' unl(s); ins(s, &g_01534c14_.m_4); return s->m_8; }\n// as ._Z1fii 00a86f7c\n' for i in INIS for q in ('ini(&s->m_24); ini(&s->m_40); s->m_12 = 1; s->m_16 = x; s->m_20 = k;','s->m_12 = 1; s->m_16 = x; s->m_20 = k; ini(&s->m_24); ini(&s->m_40);')]
  many('00a86f7c',O)
if 'c' in W:
  A='Nd* s0 = g_01538acc_.m_20.m_4; Sq* s; if (s0->m_8 >= 0) s = (Sq*)s0; else s = 0; if (!s) { %s return -1; } %s unl(s); ins(s, &g_01538acc_.m_4); return s->m_8;'
  O=[]
  for i in INIS:
    for e in ('ini(&s->m_20); s->m_12 = 1; s->m_16 = p; s->m_36 = s->m_40 = s->m_44 = 0;','s->m_12 = 1; s->m_16 = p; s->m_36 = s->m_40 = s->m_44 = 0; ini(&s->m_20);'):
      k=BQ%''; a=k.index('static inline void ini'); b=k.index('\n',a)+1; k=k[:a]+i+k[b:]
      O.append(k+UL+INS+'int f(void* p) { %s }\n// as ._Z1fPv 00a9b758\n'%(A%(LG2('sgxseq.c',268,'empty sequence slot\\n'),e)))
  many('00a9b758',O)
if 'd' in W:
  exec(seg("H=E0+'struct Cb { int a","L=LG2(")); 
  L=LG2('sgxps3.c',4273,fmt,'g_01534ce0_.m_4','g_01534ce0_.m_68','g_01534ce0_.m_64')
  H0=H
  for v in ('int z; volatile int m_4; char y[40]; Bk m_48; int m_64; volatile int m_68;','int z; int m_4; char y[40]; Bk m_48; volatile int m_64, m_68;','int z; volatile int m_4; char y[40]; Bk m_48; volatile int m_64; int m_68;','int z; int m_4; char y[40]; Bk m_48; int m_64, m_68;'):
    H=re.sub(r'int z, m_4; char y\[40\]; Bk m_48; [^}]*',v,H0)
    if 'volatile' not in v: H=H.replace('extern Gv','extern volatile Gv')
    E('00a89420','','v',['while (g_01534ce0_.m_68 >= 0) { %s fn_00a935d8(0.0001f); } g_01534ce0_.m_68 = g_01534ce0_.m_64; g_01534ce0_.m_64 = !g_01534ce0_.m_64; g_01534ce0_.m_48.m_8[g_01534ce0_.m_64]->m_8 = 0;'%L,'while (g_01534ce0_.m_68 >= 0) { %s fn_00a935d8(0.0001f); } int k = g_01534ce0_.m_64; g_01534ce0_.m_68 = k; k = !k; g_01534ce0_.m_64 = k; g_01534ce0_.m_48.m_8[k]->m_8 = 0;'%L])
  exec(seg("H=E0+'typedef long long s64; struct Gv { char z[284]","E('00a89738'",T1x)); H=H.replace('int m_8728;','volatile int m_8728;')
  _i=T2x.index("E('00a89738','void*'"); exec(T2x[_i:T2x.index("\n",_i)])
  exec(seg("H='struct Cb {","E('00a89528'",T1x)); H=H.split('extern "C"')[0]+stub('void','stub_00a89420','')+stub('void','stub_00a88514','Cb*, int, int, int')
  E('00a89528','int a, int b, int n','iii',['Cb* c = g_01534ce0_.m_48.m_8[g_01534ce0_.m_64]; if (c->m_4 <= n + (c->m_8 + 8)) stub_00a89420(); stub_00a88514(g_01534ce0_.m_48.m_8[g_01534ce0_.m_64], a, b, n);'])
if 'e' in W:
  exec(seg("H='struct Cq { int op","E('00a8833c'",T1x))
  O=[]
  X='if (op != 3) { if (v->m_17 > 2) { a += 637; b += 637; } else { a += 256; b += 256; } } '
  Y='if (op != 3) { int d; if (v->m_17 > 2) { d = 637; a += d; } else { d = 256; a += d; } b += d; } '
  for x in (X,Y,X.replace('m_17 > 2) { a += 637; b += 637; } else { a += 256; b += 256; }','m_17 <= 2) { a += 256; b += 256; } else { a += 637; b += 637; }')):
   for l in ('if (a < 0) a = 0; if (b < 0) b = 0; ','a = a < 0 ? 0 : a; b = b < 0 ? 0 : b; ','if (a < 0) a = 0; b = b < 0 ? 0 : b; ','a = a > 0 ? a : 0; b = b > 0 ? b : 0; ','if (a <= -1) a = 0; b = b > 0 ? b : 0; ','b = b < 0 ? 0 : b; a = a < 0 ? 0 : a; '):
    for h in ('if (a > n) a = n; if (b > n) b = n;','a = a > n ? n : a; b = b > n ? n : b;','a = a < n ? a : n; b = b < n ? b : n;','if (n < a) a = n; if (n < b) b = n;'):
     O.append(H+'int f(Vc* v, int op, int a, int b) { '+x+l+'if (v->m_96 > 0) { int n = v->m_96 / v->m_90 * v->m_94; '+h+' } if (a < b) { Cq* c = &v->m_252[v->m_348++]; v->m_352++; c->op = op; c->a = a; c->b = b; return 1; } return 0; }\n// as ._Z1fP2Vciii 00a8833c\n')
  many('00a8833c',O)
if 'f' in W:
  exec(seg("H='struct Nd { Nd* m_0; Nd* m_4; int m_8; int m_12; };\\nstatic inline Nd* nx","E('00aa4b14'"))
  E('00aa4b14','Nd* h, int* o','P2NdPi',['Nd* s = nz(h); int n = 0; for (; s; s = nz(s), n++) { if (o) o[n] = s->m_8; } return n;','int n; Nd* s; for (n = 0, s = nz(h); s; s = nz(s), n++) { if (o) o[n] = s->m_8; } return n;','int n; Nd* s; for (s = nz(h), n = 0; s; n++, s = nz(s)) { if (o) o[n] = s->m_8; } return n;','int n = 0; Nd* s = nz(h); if (!s) return n; for (; s; s = nz(s), n++) { if (o) o[n] = s->m_8; } return n;','int n = 0; for (Nd* s = nx(h); s; s = nx(s), n++) { if (o) o[n] = s->m_8; } return n;','int n = 0; Nd* s = h->m_4; if (s->m_8 < 0) return n; do { if (o) o[n] = s->m_8; n++; s = s->m_4; } while (s->m_8 >= 0); return n;','int n = 0; for (Nd* s = nz(h); s; s = nz(s), n++, o++) { if (o) *o = s->m_8; } return n;','int n = 0; Nd* s = nz(h); while (s) { if (o) { o[n] = s->m_8; } s = nz(s); n++; } return n;','int n = 0; for (Nd* s = nz(h); s; s = nz(s)) { n++; if (o) o[n - 1] = s->m_8; } return n;','int n = 0; Nd* s = nz(h); if (s) do { if (o) o[n] = s->m_8; n++; s = nz(s); } while (s); return n;','int n = 0; for (Nd* s = h->m_4; s->m_8 >= 0; s = s->m_4) { if (o) o[n] = s->m_8; ++n; } return n;','int n = 0; Nd* s = h->m_4; while (s->m_8 >= 0) { if (o) { o[n] = s->m_8; } s = s->m_4; n++; } return n;','int n = 0; Nd* s = h; while ((s = nz(s))) { if (o) o[n] = s->m_8; n++; } return n;','int n = 0; Nd* s = h; while ((s = nx(s)) != 0) { if (o) o[n] = s->m_8; n++; } return n;'],'int')
if 'g' in W:
  exec(seg("H=E0+LE+'struct Wv","O=[]\nfor A,B",T1x))
  O=[]
  for T,C in (('Wv*','(Wv*)'),('u32','(u32)')):
   for b in ('if (!s) r = 0; else { u32 n = k + 1000; if (o) *o = &s->m_140; if (n <= 64) { g_0141b654_.m_16 = le(n); r = C&g_0141b654_; } else if (!s->m_36 || k < 0 || k > s->m_48 - 1) r = 0; else r = C((Wv*)(s->m_36 + 8) + k); } return (Wv*)r;','if (!s) goto z; { u32 n = k + 1000; if (o) *o = &s->m_140; if (n <= 64) { g_0141b654_.m_16 = le(n); r = C&g_0141b654_; } else { if (!s->m_36 || k < 0 || k > s->m_48 - 1) goto z; r = C((Wv*)(s->m_36 + 8) + k); } return (Wv*)r; } z: r = 0; return (Wv*)r;','r = 0; if (s) { if (o) *o = &s->m_140; if ((u32)(k + 1000) <= 64) { g_0141b654_.m_16 = le(k + 1000); r = C&g_0141b654_; } else { if (s->m_36 && k >= 0 && k <= s->m_48 - 1) r = C((Wv*)(s->m_36 + 8) + k); } } return (Wv*)r;'):
    O.append('Rr* s = stub_00a93b0c(id, "FindWave"); T r; '.replace('T',T)+b.replace('C',C))
  E('00a95398','int id, int k, int** o','iiPPi',O,'Wv*')

if 'h' in W:
  exec(seg("  H=(BQ%'').replace('Gq g_01538acc_;','')","  O=[H[:a]+i").replace('\n  ','\n').strip())
  H=H.replace(H[a:e],'static inline void ini(Nd* s) { s->m_0 = s; s->m_4 = s; s->m_12 = 0; s->m_8 = -1; }\n').replace('s->m_0 = s; s->m_4 = s; s->m_12 = 0; s->m_8 = -1;',' '.join(itertools.islice(itertools.permutations(STS),0,1).__next__()))
  U2=['static inline void mv(Nd* h, Nd* s) { unl(s); ins(s, h); }\n','static inline void mv(Nd* h, Nd* s) { unl(s); Nd* n = h->m_0; s->m_4 = h; s->m_0 = n; n->m_4 = s; s->m_4->m_0 = s; }\n','static inline void mv(Nd* h, Nd* s) { unl(s); Nd* n = h->m_0; s->m_4 = h; s->m_0 = n; s->m_0->m_4 = s; h->m_0 = s; }\n','static inline void mv(Nd* h, Nd* s) { unl(s); s->m_4 = h; s->m_0 = s->m_4->m_0; s->m_0->m_4 = s; s->m_4->m_0 = s; }\n','static inline void mv(Nd* h, Nd* s) { unl(s); s->m_4 = h; s->m_0 = h->m_0; h->m_0->m_4 = s; s->m_4->m_0 = s; }\n']
  O=[]
  for u in U2:
    for bb in (B,'Gp* g = &g_01534c14_; '+B.replace('g_01534c14_.','g->')):
      for g in ('g_01534c14_.m_4','mv2'):
       for c in ('s->m_56 = PP;','memcpy(&s->m_56, &PP, 96);','memcpy((char*)s0 + 56, &PP, 96);'):
        gg='g->' if 'Gp* g' in bb else 'g_01534c14_.'
        q='ini(&s->m_24); ini(&s->m_40); s->m_12 = 1; s->m_16 = x; s->m_20 = k;'
        tail=('mv(&%sm_4, s);'%gg) if g!='mv2' else 'Nd* h = &%sm_4; mv(h, s);'%gg
        O.append(H+UL+INS+u+'int f(int k, int x) { '+bb+q+' if (k == 1) '+c.replace('PP',gg+'m_92')+' '+Z+tail+' return s->m_8; }\n// as ._Z1fii 00a86f7c\n')
        O.append(O[-1].replace('Gp g_01534c14_;','extern Gp g_01534c14_;'))
  many('00a86f7c',O)
