src=open(__import__('os').environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
s=open(S+'/best/00b5c894.cpp').read(); V=[]
for rt,ty in (('int','int'),('u32','u32'),('s64','s64'),('int','void*')):
 for l in ('{ int q = (int)n->a40(); r->q = q; r->p = n->a72((TY)q); }','{ RT q = n->a40(); r->q = q; r->p = n->a72((TY)q); }'):
  V.append(s.replace('virtual void* a72();','virtual void* a72(TY);').replace('virtual void* a40();','virtual RT a40();').replace('{ u8 q5 = r->q; q5 = (u32)n->a40(); r->p = n->a72(); }',l).replace('TY',ty).replace('RT',rt))
go('00b5c894',V)
s=open(S+'/best/00b5eab8.cpp').read(); V=[]
i=s.index('u32 f(void* o)')
H='static inline u32 a2(u32 x, u32 a) { return (x + a - 1) & ~(a - 1); }\n'
for k in ('u32','int'):
 for al in ('al(','AL16('):
  for ex in ('n * 16 + al(n * 2) + 32 + k * 4','al(n * 2) + n * 16 + 32 + k * 4','32 + n * 16 + al(n * 2) + k * 4','(al(n * 2) + 32 + n * 16) + k * 4','k * 4 + (n * 16 + al(n * 2) + 32)','k * 4 + 32 + al(n * 2) + n * 16'):
   for w in ('u32 s = al(fn_00b5da5c(o, &a) + 80); n = 32; K k = fn_00b5df7c(o, x, 25, y, &n); s += al(EX); return al(s);','n = 32; u32 s = al(fn_00b5da5c(o, &a) + 80); K k = fn_00b5df7c(o, x, 25, y, &n); s += al(EX); return al(s);','u32 s = fn_00b5da5c(o, &a); s += 80; n = 32; K k = fn_00b5df7c(o, x, 25, y, &n); u32 z = EX; return al(al(s) + al(z));','u32 s = fn_00b5da5c(o, &a) + 80; n = 32; K k = fn_00b5df7c(o, x, 25, y, &n); return al(al(s) + al(EX));'):
    b=s[:i]+H+'u32 f(void* o) { u8 a; u32 x[25]; u32 n; u32 y[32][2]; fn_00bce070(o); '+w.replace('EX',ex).replace('K k',k+' k')+' }\n// as ._Z1fPv 00b5eab8\n'
    V.append(b if al=='al(' else b.replace('al(n * 2)','a2(n * 2, 16)'))
go('00b5eab8',V)
