import oe9; from oe9 import *
F.clear()
import random
HH='''struct Nm { const char* s; u32 h; NMX };
struct At { u32 z[5]; u32 fl; u32 z6, z7, cb; };
struct V { u32 a, b, c; u64 d; u32 e; EQ VSET }; extern const V nv __asm__("lbl_NV");
struct T; struct S_ { u32 z[2]; T* t; u32 z3; V v; Nm nm; u32 z4[6]; u32 fl; V gv() const { return v; } };
struct Op { u32 z[7]; u32 fl; u32 z1[8]; int ty; int er; Nm nm; V v; u64 a112, a120, a128; u64 a136; const void* a144; u32 z3[3]; S_* a160; u64 a168; u64 z4; u64 a184; S_* a192; u32 z5[3]; u32 st; };
extern "C" bool fn_00c5f30c(void*);
'''+stf('Op*','fn_00acf5e4',['T*','At*'])+stf('Op*','fn_00ad20bc',['T*','Op*'])+stf('Op*','fn_00ad2178',['T*','Op*'])+stf('void','fn_00ad3ea4',['T*','S_*'])+'static inline Op* fail(T* t, Op* o, int e) { o->er = e; return fn_00ad20bc(t, o); }\n'
EQS=['bool operator==(const V& o) const { return a == o.a && b == o.b && c == o.c && d == o.d && e == o.e; }','bool operator==(const V& o) const { return o.a == a && o.b == b && o.c == c && o.d == d && o.e == e; }']
VS=['','V& operator=(const V& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; }','V& operator=(const V& o) { a = o.a; e = o.e; c = o.c; b = o.b; d = o.d; return *this; }']
NM=['','Nm& operator=(const Nm& o) { s = *o.s ? o.s : 0; h = o.h; return *this; }','Nm& operator=(const Nm& o) { s = o.s[0] != 0 ? o.s : 0; h = o.h; return *this; }','Nm& operator=(const Nm& o) { const char* q = 0; if (*o.s) q = o.s; s = q; h = o.h; return *this; }','Nm& operator=(const Nm& o) { const char* q = o.s; if (!*q) q = 0; s = q; h = o.h; return *this; }','void set(const char* a, u32 b) { s = *a ? a : 0; h = b; }']
def mk(a,rnd):
  rc=rnd.choice
  eq,vs,nm=rc(EQS),rc(VS),rc(NM[1:])
  neq=rc(['v == nv','nv == v'])
  un=rc(['unlikely(%s)','%s','!likely(!(%s))'])
  st=['o->ty = %d; '%(13 if a=='00ad404c' else 12),'o->st = %d; '%(8 if a=='00ad404c' else 1),'o->nm = s->nm; ' if 'set(' not in nm else 'o->nm.set(s->nm.s, s->nm.h); ','o->a160 = s; ','o->v = v; ']
  if a=='00ad404c': st.append('o->a192 = s; ')
  rnd.shuffle(st) if rc((0,1,1)) else None
  ck=rc(['if (!fn_00c5f30c(s)) return fail(t, o, 0x80010706); if (s->t != t) return fail(t, o, 0x80010706); ','if (!fn_00c5f30c(s) || unlikely(s->t != t)) return fail(t, o, 0x80010706); ','if (unlikely(!fn_00c5f30c(s)) || unlikely(s->t != t)) return fail(t, o, 0x80010706); ','if (!(likely(fn_00c5f30c(s)) && likely(s->t == t))) return fail(t, o, 0x80010706); '])
  vd=rc(['V v = s->v; ','const V v = s->v; ','V v; v = s->v; ','V v(s->v); ','V v = s->gv(); '])
  if a=='00ad404c': m='if ('+rc(['s->fl & 0x200','unlikely(s->fl & 0x200)','(s->fl & 0x200) != 0'])+') o->fl |= 0x2000; '+vd+'if (%s) { fn_00ad3ea4(t, s); return fn_00ad20bc(t, o); } '%neq
  else: m=vd+'if (%s) return fail(t, o, 0); if (!(s->fl & 2)) return fail(t, o, 0x80010706); '%neq
  b='Op* o = fn_00acf5e4(t, at); if (%s) return 0; '%(un%'o == 0')+ck+m+''.join(st)+'return fn_00ad2178(t, o); '
  return z+HH.replace('NMX',nm).replace('EQ',eq).replace('VSET',vs)+'Op* f(T* t, At* at, S_* s) { %s }'%b
for a in ('00ad404c','00ad27d4'):
  rnd=random.Random(5)
  for s in sorted(set(mk(a,rnd) for _ in range(200))): C(a,'P1TP2AtP2S_',s)
if __name__=='__main__':
  for a in sys.argv[1:] or F:
    r=par(a,F[a],700); q=sorted([(x[0],int(re.search(r'_(\d+)\.cpp',x[2])[1])) for x in r]); print(q[:10])
