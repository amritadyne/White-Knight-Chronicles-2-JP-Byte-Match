import os
from og1 import HH,z
A=os.environ.get('OPW','404c'); K=A=='404c'
EQ=['bool operator==(const V& o) const { return a == o.a && b == o.b && c == o.c && d == o.d && e == o.e; }','bool operator==(const V& o) const { return o.a == a && o.b == b && o.c == c && o.d == d && o.e == e; }','bool operator==(const V& o) const { if (a != o.a) return false; if (b != o.b) return false; if (c != o.c) return false; if (d != o.d) return false; return e == o.e; }']
VS=['','V& operator=(const V& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; }']
NM=['void set(const char* a, u32 b) { NB2 }','void set(const char* const& a, const u32& b) { NB2 }','Nm& operator=(const Nm& o) { BODY return *this; }','void set(const Nm& o) { BODY }']
NB=['u32 q = 0; if (*o.s) q = (u32)o.s; s = (const char*)q; h = o.h;','u32 q = 0; if (*o.s) q = (u32)o.s; h = o.h; s = (const char*)q;','u32 q = *o.s ? (u32)o.s : 0; s = (const char*)q; h = o.h;','u32 q = 0; const char* p = o.s; if (*p) q = (u32)p; s = (const char*)q; h = o.h;','u32 p = (u32)o.s; u32 q = 0; if (*(const char*)p) q = p; s = (const char*)q; h = o.h;','u32 q = 0; if (*o.s) q = (u32)o.s; u32 k = o.h; s = (const char*)q; h = k;','int q = 0; if (*o.s) q = (int)o.s; s = (const char*)q; h = o.h;','u64 q = 0; if (*o.s) q = (u32)o.s; s = (const char*)q; h = o.h;','u32 q; if (*o.s) q = (u32)o.s; else q = 0; s = (const char*)q; h = o.h;','u32 q; if (*o.s == 0) q = 0; else q = (u32)o.s; h = o.h; s = (const char*)q;','s = (const char*)nz(o.s); h = o.h;','h = o.h; s = (const char*)nz(o.s);']
def gen(g):
  rc=g.rc
  nm=rc(NM); nb=rc(NB); nm2=nm.replace('BODY',nb).replace('NB2',nb.replace('o.s','a').replace('o.h','b'))
  nz=rc(['static inline u32 nz(const char* p) { return *p ? (u32)p : 0; }\n','static inline u32 nz(const char* p) { u32 q = 0; if (*p) q = (u32)p; return q; }\n','static inline u32 nz(const char* const& p) { return *p ? (u32)p : 0; }\n','static inline u32 nz(const char* p) { if (*p) return (u32)p; return 0; }\n'])
  st={'t':'o->ty = %d; '%(13 if K else 12),'s':'o->st = %d; '%(8 if K else 1),'n':'o->nm = s->nm; ' if 'set(' not in nm else ('o->nm.set(s->nm); ' if 'BODY' in nm else 'o->nm.set(s->nm.s, s->nm.h); '),'a':'o->a160 = s; ','v':'o->v = v; '}
  if K: st['b']='o->a192 = s; '
  left=sorted(st); out=''
  while left: k=rc(left); left.remove(k); out+=st[k]
  neq=rc(['v == nv','nv == v'])
  un=rc(['unlikely(o == 0)','o == 0'])
  F7='fail(t, o, 0x80010706)'
  ck=rc(['if (!fn_00c5f30c(s)) return F; if (s->t != t) return F; ','if (!fn_00c5f30c(s) || unlikely(s->t != t)) return F; ','if (unlikely(!fn_00c5f30c(s)) || unlikely(s->t != t)) return F; ','if (!(likely(fn_00c5f30c(s)) && likely(s->t == t))) return F; ','if (unlikely(!fn_00c5f30c(s) || s->t != t)) return F; ']).replace('F',F7) if 0 else rc(['if (!fn_00c5f30c(s)) return @; if (s->t != t) return @; ','if (!fn_00c5f30c(s) || unlikely(s->t != t)) return @; ','if (unlikely(!fn_00c5f30c(s)) || unlikely(s->t != t)) return @; ','if (!(likely(fn_00c5f30c(s)) && likely(s->t == t))) return @; ','if (unlikely(!fn_00c5f30c(s) || s->t != t)) return @; ']).replace('@',F7)
  vd='V v; v = s->v; '
  if K:
    fl=rc(['if (s->fl & 0x200) o->orf(0x2000); ','if (s->has(0x200)) o->orf(0x2000); ','if (s->fl & 0x200) o->fl |= 0x2000; ','if ((s->fl & 0x200) != 0) o->fl |= 0x2000; ','if (unlikely(s->fl & 0x200)) o->fl |= 0x2000; ','if (s->fl & 0x200) { u32 f = o->fl; o->fl = f | 0x2000; } '])
    m=rc([fl+vd,fl+vd,vd+fl])+'if (%s) { fn_00ad3ea4(t, s); return fn_00ad20bc(t, o); } '%neq
  else:
    a='if (%s) return fail(t, o, 0); '%neq
    m=vd+rc([a+'if (!(s->fl & 2)) return fail(t, o, 0x80010706); ','if (%s) { return fail(t, o, 0); } else if ((s->fl & 2) == 0) { return fail(t, o, 0x80010706); } '%neq,a+'if (s->fl & 2) { X } return fail(t, o, 0x80010706); ','if (!(%s)) { if (s->fl & 2) { X } return fail(t, o, 0x80010706); } return fail(t, o, 0); '%neq])
  tail=out+'return fn_00ad2178(t, o); '
  body='Op* o = fn_00acf5e4(t, at); if (%s) return 0; '%un+ck+(m.replace('X',tail) if ' X ' in m else m+tail)
  H2=HH.replace('u32 z5[3]; u32 st; }','u32 z5[3]; u32 st; void orf(u32 m) { fl |= m; } }').replace('u32 z4[6]; u32 fl; }','u32 z4[6]; u32 fl; bool has(u32 m) const { return (fl & m) != 0; } }')
  return z+nz+H2.replace('NMX',nm2).replace('EQ',rc(EQ[:2])).replace('VSET',VS[1])+'Op* f(T* t, At* at, S_* s) { %s }'%body
