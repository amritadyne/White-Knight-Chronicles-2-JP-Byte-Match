import nz9; from nz9 import *
F.clear()
for sel in ('u32 p = t->pr; if (unlikely(p > 4)) p = 3; ','u32 p = pk(t->pr); '):
 for loc in ('u32 ss = pq.st[p]; ','u32 ss = pq.st[p]; int pp = pq.p[p]; ','int pp = pq.p[p]; u32 ss = pq.st[p]; ','size_t ss = pq.st[p]; '):
  for w in range(2):
   g='fn_00adea8c(%s, t->nm, r, fn_00bcdd90(r)); '%cs(0x12092b8)
   loc_=loc.replace('size_t','u64')
   bb=[sel+loc_+'t->id = 0; ','t->id = 0; '+sel+loc_][w]
   C('00adf7ac','P1T',H()+XP7+TT+'static inline u32 pk(u32 p) { if (unlikely(p > 4)) return 3; return p; }\nvoid f(T* t) { if (likely(!t->on)) { %sint r = fn_0105af68(&t->id, (void*)lbl_TH, t, %s, ss, 1, t->nm); if (unlikely(r != 0)) { %st->id = 0; } else t->on = true; } }'%(bb,'pp' if 'pp' in loc else 'pq.p[p]',g))
LGX='extern "C" { int fn_010589a8(const char*, void*); void fn_00ad88bc(void*, const char*, const char*); }\n'
for ty in ('int','bool'):
 for sg in ('struct SG { u32 z[6]; u32 fl; }; extern SG sg __asm__("lbl_SG");\n','struct SG { u32 z[6]; u32 fl; }; SG sg __asm__("lbl_SG");\n'):
  for l in range(2):
   C('00ada5e0','P1T',z+LGX+sg+'struct T { u8 z[746]; char p[4]; };\n%s f(T* t) { if (unlikely(sg.fl & 16)) fn_00ad88bc(0, "cellFsStat", t->p); u64 st[8]; %s }'%(ty,['return fn_010589a8(t->p, st) == 0;','int r = fn_010589a8(t->p, st); return r == 0;'][l]))
AC=['((x & 3) == 2 ? 1 : 0)','((x & 3) == 3 ? 2 : 0)']
for m1 in (AC,['(a == 2 ? 1 : 0)','(a == 3 ? 2 : 0)'],['m1','m2'],['n1','n2']):
  pre={'(a':'u32 a = x & 3; ','m1':'int m1 = 0, m2 = 0; if ((x & 3) == 2) m1 = 1; else if ((x & 3) == 3) m2 = 2; ','n1':'int n1 = 0, n2 = 0; u32 a = x & 3; switch (a) { case 2: n1 = 1; break; case 3: n2 = 2; break; } '}.get(m1[0][:2],'')
  c='((x & 8) ? 64 : 0)'; t='((x & 16) ? 512 : 0)'; a='((x & 4) ? 1024 : (x & 2048) ? 4096 : 0)'
  for perm in itertools.permutations((m1[0],m1[1],c,t,a)): C('00ada1dc','j',z+'int f(u32 x) { %sreturn %s; }'%(pre,' | '.join(perm)))
for b in ('return b ? 0x80010713 : 0x80010702;','if (b) return 0x80010713; return 0x80010702;','int r = 0x80010702; if (b) r = 0x80010713; return r;','int r = 0x80010713; if (!b) r = 0x80010702; return r;'):
  for a3 in ('bool b','u8 b','int b'):
   for tst in ('b','!!b','b != false','b == true'):
    for lk in ('%s','likely(%s)','unlikely(%s)'):
     C('00ada0d8',{'bool b':'jjb','u8 b':'jjh','int b':'jji'}[a3],z+'int f(u32 a, u32 c, %s) { %s }'%(a3,re.sub(r'\bb\b',lk%('(%s)'%tst),b)))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],50); print([(x[0],x[2][-7:-4]) for x in r][:4])
