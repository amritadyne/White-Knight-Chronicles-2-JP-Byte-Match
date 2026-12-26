import nz5; from nz5 import *
F.clear()
INL=['static inline void ns(char* d, const char* s) { fn_00ac7a50(d, s, 8); }\n','static inline void ns(char d[8], const char* s) { fn_00ac7a50(d, s, 8); }\n','static inline char* ns(char* d, const char* s) { return (char*)fn_00ac7a50(d, s, 8); }\n','static inline void ns(char* d, const char* s, u64 n = 8) { fn_00ac7a50(d, s, n); }\n']
def fixr(s,i): return s.replace('void fn_00ac7a50','char* fn_00ac7a50') if i==2 else s
SEQ={'c':['t->c = iv.c; ','Cd x = iv.c; t->c = x; ','t->c.b = iv.c.b; t->c.a = iv.c.a; ','iset(&t->c); ','ic2(&t->c); ','u32 xb = iv.c.b, xa = iv.c.a; t->c.b = xb; t->c.a = xa; '],
     'm':['t->m = iv.m; ','Mt x = iv.m; t->m = x; ','iset(&t->m); ','ic2(&t->m); ','u64 xw = iv.m.w, xx = iv.m.x, xy = iv.m.y; t->m.x = xx; t->m.y = xy; t->m.w = xw; ']}
HI='static inline void iset(%s* p) { %s x = iv.%s; *p = x; }\nstatic inline void ic2(%s* p) { *p = iv.%s; }\n'
for i,inl in enumerate(INL):
  for q in SEQ['m']:
    for mt in ('struct Mt { u64 x; u32 y, y2; u64 w; };','struct Mt { u64 x, y, w; };'):
      if 'xx' in q and 'y2' in mt: continue
      s=fixr(H(),i).replace('struct Mt { u64 x; u32 y, y2; u64 w; };',mt)
      C('00adf308','P1TPKc',s+inl+HI%('Mt','Mt','m','Mt','m')+'struct A { u32 p, r; char n[8]; };\nstruct T { u32 z0, mg; const char* nm; u32 z1; Mt m; };\nvoid f(T* t, const char* n) { fn_00ab6c68(t); t->nm = n; fn_00c5f3ac(t); t->mg = 0x6d757478; A at; at.p = 2; at.r = 16; at.n[0] = 0; ns(at.n, n); %sint r = fn_0105afe8(&t->m, &at); %s}'%(q,FAIL%cs(0x12091f0)))
  for qi,q in enumerate(SEQ['c']):
    for l in range(3):
      mm=['&m->m','m->g()','gm(m)'][l]
      back=q if qi in (0,3,4) else ('t->c.b = xb; t->c.a = xa; ' if qi==5 else 't->c = x; ' if qi==1 else 't->c.b = iv.c.b; t->c.a = iv.c.a; ')
      e=FAIL.replace('fn_00adea8c(','{ fn_00adea8c(')%cs(0x1209150)+back+'} '
      C('00adf134','P1TPKcP1NP1M',fixr(H(),i)+inl+HI%('Cd','Cd','c','Cd','c')+'struct A { char n[8]; };\nstruct M { u32 z[4]; Mt m; Mt* g() { return &m; } }; struct N;\nstatic inline Mt* gm(M* m) { return m ? &m->m : 0; }\nstruct T { u32 z0, mg; const char* nm; N* o; Cd c; };\nvoid f(T* t, const char* n, N* o, M* m) { fn_00ab6c68(t); t->nm = n; t->o = o; fn_00c5f384(t); t->mg = 0x636f6e64; A at; at.n[0] = 0; ns(at.n, n); %sint r = fn_0105b1e8(&t->c, %s, &at); %s}'%(q,mm if l<2 else '&m->m',e))
# 5ec set priority; 7ac start
XP='extern "C" { int fn_0105b008(u64*); int fn_0105af68(u64*, void*, u64, int, u64, u64, const char*); void fn_TH(u64); }\nstruct PT { int a[7]; int p[5]; }; extern PT pt __asm__("lbl_PR");\nstruct PQ { int a[7]; int p[5]; u32 st[5]; }; extern PQ pq __asm__("lbl_PR");\n'
G5='extern "C" { static __attribute__((noinline)) int fn_00adf518() { int r; __asm__("" : "=r"(r)); stub_any(); return r; } }\n'
ID='u64 id; int r = fn_0105b008(&id); '
for ty in ('u32','int'):
 for k in range(3):
  L1='fn_00adea8c(%s, r, fn_00bcdd90(r)); '%cs(0x1209260); L2='fn_00adea8c(%s, r, fn_00bcdd90(r)); '%cs(0x1209288) 
  lm=['if (likely((u32)p <= 4)) { ','if (unlikely((u32)p > 4)) return o; { ','if (likely((u32)p < 5)) { '][k]
  for sm in ('r = sc2(id, pt.p[p], 47); if (unlikely(r != 0)) %s'%L2,'int r2 = sc2(id, pt.p[p], 47); if (unlikely(r2 != 0)) fn_00adea8c(%s, r2, fn_00bcdd90(r2)); '%cs(0x1209288)):
    C('00adf5ec',{'u32':'j','int':'i'}[ty],H()+XP+G5+'int f(%s p) { int o = fn_00adf518(); %s%sif (likely(r == 0)) { %s} else %s} return o; }'%(ty,lm,ID,sm,L1))
if __name__=='__main__':
    print(repr(cs(0x1209288)))
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],80); print([(x[0],x[2][-7:-4]) for x in r][:4])
