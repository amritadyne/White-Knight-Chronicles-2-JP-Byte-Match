import nz6; from nz6 import *
F.clear()
inl=INL[0]
MTs=['struct Mt { u64 x, y, w; };']
P3=list(itertools.permutations('xyw')); 
seqs=[]
for l in P3:
  for st in P3:
    seqs.append('u64 '+', '.join('t%s = iv.m.%s'%(c,c) for c in l)+'; '+''.join('t->m.%s = t%s; '%(c,c) for c in st))
for l in P3: seqs.append(''.join('t->m.%s = iv.m.%s; '%(c,c) for c in l))
seqs+=['Mt x = iv.m; t->m = x; ','t->m = iv.m; ','iset(&t->m); ']
for q in seqs:
  s=H().replace('struct Mt { u64 x; u32 y, y2; u64 w; };',MTs[0])
  C('00adf308','P1TPKc',s+inl+HI%('Mt','Mt','m','Mt','m')+'struct A { u32 p, r; char n[8]; };\nstruct T { u32 z0, mg; const char* nm; u32 z1; Mt m; };\nvoid f(T* t, const char* n) { fn_00ab6c68(t); t->nm = n; fn_00c5f3ac(t); t->mg = 0x6d757478; A at; at.p = 2; at.n[0] = 0; at.r = 16; ns(at.n, n); %sint r = fn_0105afe8(&t->m, &at); %s}'%(q,FAIL%cs(0x12091f0)))
for ld in ('u32 xb = iv.c.b, xa = iv.c.a; ','u32 xa = iv.c.a, xb = iv.c.b; ','u32 xb, xa; xb = iv.c.b; xa = iv.c.a; ','Cd x; x.b = iv.c.b; x.a = iv.c.a; ','Cd x = iv.c; ','const Cd x = iv.c; '):
  for st in ('t->c.b = xb; t->c.a = xa; ','t->c.a = xa; t->c.b = xb; ','t->c = x; '):
    if 'Cd x' in ld: st=st.replace('xb','x.b').replace('xa','x.a')
    elif 'c = x;' in st: continue
    for pos in range(3):
     for ptr in (0,1):
      e=FAIL.replace('fn_00adea8c(','{ fn_00adea8c(')%cs(0x1209150)+st+'} '
      nm='A at; at.n[0] = 0; ns(at.n, n); '
      bb=[nm+ld+st,nm+ld+'Mt* mm = &m->m; '+st,nm+'Mt* mm = &m->m; '+ld+st][pos]
      call='mm' if pos else '&m->m'
      if ptr: bb=nm+'Cd* c = &t->c; '+bb[len(nm):]
      C('00adf134','P1TPKcP1NP1M',H()+inl+'struct A { char n[8]; };\nstruct M { u32 z[4]; Mt m; }; struct N;\nstruct T { u32 z0, mg; const char* nm; N* o; Cd c; };\nvoid f(T* t, const char* n, N* o, M* m) { fn_00ab6c68(t); t->nm = n; t->o = o; fn_00c5f384(t); t->mg = 0x636f6e64; %sint r = fn_0105b1e8(%s, %s, &at); %s}'%(bb,'c' if ptr else '&t->c',call,e))
# 7ac thread start: struct {u32 z0,mg; name@8; prio@12; b started@16; u64 id@32}
XP7='extern "C" { int fn_0105af68(u64*, void*, void*, int, u64, u64, const char*); void lbl_TH(u64); }\nstruct PQ { int a[7]; int p[5]; u32 st[5]; }; extern PQ pq __asm__("lbl_PR");\nstruct PV { int a[4]; int z[3]; int p[5]; u32 st[5]; };\n'
TT='struct T { u32 z0, mg; const char* nm; u32 pr; bool on; u32 z[3]; u64 id; };\n'
for k in range(4):
 for sz in ('pq.st[p]',):
  sel=['u32 p = t->pr; if (unlikely(p > 4)) p = 3; ','u32 p = t->pr; if (unlikely(!(p <= 4))) p = 3; ','u32 p = likely(t->pr <= 4) ? t->pr : 3; ','u32 p = pk(t->pr); '][k]
  for w in range(4):
   for arr in ('pq.p[p]','(int)pq.p[p]'):
    fa='fn_0105af68(&t->id, (void*)lbl_TH, t, %s, %s, 1, t->nm)'%(arr,sz)
    g='fn_00adea8c(%s, t->nm, r, fn_00bcdd90(r)); '%cs(0x12092b8)
    b=['if (likely(!t->on)) { %st->id = 0; int r = %s; if (unlikely(r != 0)) { %st->id = 0; } else t->on = true; }'%(sel,fa,g),'if (likely(!t->on)) { %st->id = 0; int r = %s; if (likely(r == 0)) t->on = true; else { %st->id = 0; } }'%(sel,fa,g),'if (unlikely(t->on)) return; %st->id = 0; int r = %s; if (unlikely(r != 0)) { %st->id = 0; return; } t->on = true;'%(sel,fa,g),'if (likely(t->on == false)) { t->id = 0; %sint r = %s; if (unlikely(r != 0)) { %st->id = 0; } else t->on = true; }'%(sel,fa,g)][w]
    C('00adf7ac','P1T',H()+XP7+TT+'static inline u32 pk(u32 p) { if (unlikely(p > 4)) return 3; return p; }\nvoid f(T* t) { %s }'%b)
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],80); print([(x[0],x[2][-7:-4]) for x in r][:4])
