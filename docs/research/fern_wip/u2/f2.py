exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
import itertools
BM='struct Bm { u32 m_0[8]; int m_32, m_36; };\n'
C0='if (!b || i < b->m_32 || i >= b->m_36 || (u32)(b->m_36 - b->m_32) > 256) return 3; X return 0;'
O=[(BM,C0.replace('X',x)) for x in ('int d = i - b->m_32; int k = d >> 5; u32 v = b->m_0[k]; b->m_0[k] = v | (1 << (d & 31));','int d = i - b->m_32; int n = d & 31; int m = 1 << n; b->m_0[d >> 5] |= m;','int d = i - b->m_32; b->m_0[d / 32] = (1 << (d % 32)) | b->m_0[d / 32];','int d = i - b->m_32; b->m_0[d >> 5] = b->m_0[d >> 5] | (1 << (d & 31));','u32 d = i - b->m_32; u32 m = 1 << (d & 31); u32* p = &b->m_0[d >> 5]; *p |= m;','u32 d = i - b->m_32; u32 n = d & 31; d >>= 5; b->m_0[d] |= 1 << n;','u32 d = i - b->m_32; u32 n = d & 31; u32 k = d >> 5; b->m_0[k] |= 1 << n;','u32 d = i - b->m_32; u32 n = d & 31; b->m_0[d >> 5] |= 1 << n;','u32 d = i - b->m_32; u32 k = d >> 5; b->m_0[k] = b->m_0[k] | (1 << (d & 31));')]
G('00a2dd4c','Bm* b, int i','P2Bmi',O,'u32',w=500)
SX='struct Ss { char z[132]; int m_132; char y[1036]; int m_1172; }; '
O=[]
for p,m,c in (('int s_','i','s_'),('Ss* s','P2Ss','s')):
 O=[]
 for r in ('int','u32','void*'):
  for q in ('Ss*','int','void*'):
   if c=='s' and q=='int': continue
   for rr in ('int r = stub_00a31fb8(1); if (!r) return 0;',):
    for a in ('u32 n = g_0141abd0_[0]; if (n <= 2) { g_0141abd0_[0] = n + 1; if (A(n + 1) == 0) return 0; }','u32 n = g_0141abd0_[0] + 1; if (n <= 3) { g_0141abd0_[0] = n; if (A(n) == 0) return 0; }','if (g_0141abd0_[0] < 3) { if (A(++g_0141abd0_[0]) == 0) return 0; }'):
     a=a.replace('A','stub_00a31fb8')
     b='if (s->m_132) { %s } '%a
     for tl in ('return (int)stub_00a3224c(%s);','stub_00a3224c(%s);'):
      b2=b+tl%(c if q!='Ss*' or c=='s' else '(Ss*)s_')
      if 'return' not in tl: b2=b2.replace('return 0;','return;')
      O.append(('void' if 'return' not in tl else 'int',(SX+'extern u32 g_0141abd0_[];\n'+stub('int','stub_00a31fb8','u32')+stub(r,'stub_00a3224c',q),('Ss* s = (Ss*)s_; ' if c=='s_' else '')+b2)))
 for rt in ('void','int'): G('00a3232c',p,m,[x for t,x in O if t==rt],rt,w=400)
PD='struct Ps { char z[1040]; int m_1032x; }; '
O=[]
for ar,ix in (('',''),('[]','[0]')):
 for n in ('u32 r = 3; if (o) { r = 20; Ps* p = A(1312); *o = p; if (p) { p->m_1308 = G->m_4232; G->m_4232 = *o; (*o)->m_1040 = 0; (*o)->m_1032 = 0; r = 0; } } return r;','if (!o) return 3; *o = A(1312); if (!*o) return 20; (*o)->m_1308 = G->m_4232; G->m_4232 = *o; (*o)->m_1040 = 0; (*o)->m_1032 = 0; return 0;','if (!o) return 3; *o = A(1312); if (*o) { Gx* g = G; (*o)->m_1308 = g->m_4232; g->m_4232 = *o; (*o)->m_1040 = 0; (*o)->m_1032 = 0; return 0; } return 20;'):
  for st in (0,1):
   O.append(('struct Ps { char z[1032]; int m_1032; int y; int m_1040; char y2[264]; Ps* m_1308; }; struct Gx { char z[4232]; Ps* m_4232; }; extern "C" { extern Gx* g_014313c0_%s; Ps* fn_00a355c8(int); }\n'%ar+(stub('Ps*','stub_00a355c8','int') if st else ''),n.replace('G->','g_014313c0_%s->'%ix).replace('A(','%s_00a355c8('%('stub' if st else 'fn'))))
G('00a361dc','Ps** o','PP2Ps',O,'u32',w=900)
O=[]
for st in ('struct R6 { int a[6]; };','struct R6 { u32 a, b, c, d, e, f; };'):
 for s in (0,1):
  for b in ('u32 r = 3; if (o) { R6 t; r = F(&t, x); *o = t; } return r;','if (!o) return 3; R6 t; u32 r = F(&t, x); *o = t; return r;'):
   for x in ('u32 x','void* x'):
    O.append((x,(st+'\n'+(stub('u32','stub_00a38034','R6*, '+x[:-2]) if s else 'extern "C" u32 fn_00a38034(R6*, %s);\n'%x[:-2]),b.replace('F(',('stub' if s else 'fn')+'_00a38034('))))
for x,m in (('u32 x','j'),('void* x','Pv')): G('00a385dc','R6* o, '+x,'P2R6'+m,[b for t,b in O if t==x],'u32',w=700)
O=[]
for b in ('if (!s->m_1128) return 4; return fn_00a45df0(a, b, s->m_1040) == 0 ? 0 : 20;','if (s->m_1128) { if (fn_00a45df0(a, b, s->m_1040)) return 20; return 0; } return 4;','u32 r = 4; if (s->m_1128) r = fn_00a45df0(a, b, s->m_1040) ? 20 : 0; return r;'):
 for t in ('int','void*','u32'):
  for t2 in ('int','bool','u32'):
   O.append(('struct Ss { char z[1040]; %s m_1040; char y[84]; int m_1128; }; extern "C" %s fn_00a45df0(u32, u32, %s);\n'%(t,t2,t),b))
G('00a3a548','Ss* s, u32 a, u32 b','P2Ssjj',O,'u32',w=700)
O=[]
for b in ('if (!q || !o) return 2; if (q->m_4 > q->m_0) { *o = 0; return 0; } if (q->m_12 && q->m_0) { *o = 1; return 0; } *o = 0; return 0;','if (q && o) { if (q->m_4 <= q->m_0 && q->m_12 && q->m_0) *o = 1; else *o = 0; return 0; } return 2;','if (!q || !o) return 2; *o = (q->m_4 <= q->m_0 && q->m_12 != 0 && q->m_0 != 0); return 0;','if (!q || !o) return 2; if (q->m_4 > q->m_0 || q->m_12 == 0 || q->m_0 == 0) *o = 0; else *o = 1; return 0;'):
 O.append(('struct Qq { u32 m_0, m_4, m_8, m_12; };\n',b))
G('00a3c080','const Qq* q, int* o','PK2QqPi',O,'u32',w=700)
O=[]
for b in ('if (!q) return 2; if (!p && q->m_24) return 2; if (p && !q->m_20) return 201; return stub_00a3c3fc(q, p, q->m_20);','if (!q) return 2; if (p) { if (!q->m_20) return 201; } else if (q->m_24) return 2; return stub_00a3c3fc(q, p, q->m_20);','if (!q) return 2; if (!p) { if (q->m_24) return 2; } else { if (!q->m_20) return 201; } return stub_00a3c3fc(q, p, q->m_20);'):
 for r in ('u32','int'): 
  O.append(('struct Qq { int z[5]; void* m_20; int m_24; };\n'+stub(r,'stub_00a3c3fc','Qq*, void*, void*'),b))
G('00a3c544','Qq* q, void* p','P2QqPv',O,'u32',w=700)
O=[]
for st in ('struct Fr { u32 m_0; float m_4, m_8; };',):
 for b in ('if (t) { q->m_4 = (float)q->m_0 / ((float)t / 1000.0f); } else q->m_4 = 0; if (q->m_8 < q->m_4) q->m_8 = q->m_4; q->m_0 = 0;','if (t == 0) q->m_4 = 0; else q->m_4 = (float)q->m_0 / ((float)t / 1000.0f); if (q->m_4 > q->m_8) q->m_8 = q->m_4; q->m_0 = 0;','q->m_4 = t ? q->m_0 / (t / 1000.0f) : 0; if (q->m_8 < q->m_4) q->m_8 = q->m_4; q->m_0 = 0;'):
  O.append((st,b)); O.append((st.replace('float m_4','union { float m_4; int i; }; float ').replace('float , ','float '),b.replace('q->m_4 = 0;','q->i = 0;')))
G('00a3cd80','Fr* q, u32 t','P2Frj',O,'void',w=700)
O=[]
for gd in ('extern "C" { extern Gt g_01533e90_; }','Gt g_01533e90_ = {1};'):
 for ty in ('int','u32'):
  for b in ('if (g.m_12) { if (a) { g.m_24++; g.m_36 += a + c; } if (b) { g.m_48++; g.m_60 += b + c; } stub_00a3d018(); }','if (!g.m_12) return; if (a) { g.m_24++; g.m_36 += c + a; } if (b) { g.m_48++; g.m_60 += c + b; } stub_00a3d018();','if (!g.m_12) return; if (a) { g.m_36 += a + c; g.m_24++; } if (b) { g.m_60 += b + c; g.m_48++; } stub_00a3d018();','if (!g.m_12) return; if (a) { g.m_24++; g.m_36 = g.m_36 + a + c; } if (b) { g.m_48++; g.m_60 = g.m_60 + b + c; } stub_00a3d018();'):
   O.append((ty,('struct Gt { int z[3]; int m_12; int y[2]; %s m_24; int y2[2]; %s m_36; int y3[2]; %s m_48; int y4[2]; %s m_60; }; '%((ty,)*4)+gd+'\n'+stub('void','stub_00a3d018','').replace('()','()'),b.replace('g.','g_01533e90_.'))))
for t,m in (('int','iii'),('u32','jjj')): G('00a3d0cc','%s a, %s b, %s c'%(t,t,t),m,[x for y,x in O if y==t],'void',w=700)
O=[]
for gd in ('extern "C" { extern Gt g_01533e90_; }','Gt g_01533e90_ = {1};'):
 for r in ('int','u32'):
  for p in ('u32','void*','int'):
   for b in ('*o = 0; if (!g_01533e90_.m_0) return 5; return stub_00a3d614(g_01533e90_.m_4, o, V, p);',):
    for t in ('const u32&','u64'):
     O.append((r,p,('struct Gt { int m_0; int m_4; }; '+gd+'\n'+stub(r,'stub_00a3d614','int, int*, u64, '+p),b.replace('V','v'))))
for r in ('int','u32'):
 for p,m in (('u32','j'),('void*','Pv'),('int','i')): G('00a3d774','int* o, u64 v, %s p'%p,'Piy'+m,[x for a,b,x in O if (a,b)==(r,p)],r,w=500)
