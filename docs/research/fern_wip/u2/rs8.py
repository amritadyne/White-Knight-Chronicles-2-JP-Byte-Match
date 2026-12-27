from rr3 import *
from wrapg import forms
import sys
H='#include "wkc2.h"\ntypedef unsigned long long u64;\nextern "C" void *memset(void*, int, unsigned long);\nstruct Ad { u32 t; u8 d[16]; u32 v; }; struct B8 { u8 b[8]; }; struct B16 { u8 b[16]; };\nextern "C" { void fn_00a3cfac(void*, const void*); void fn_00a3cf08(void*, u64); void fn_00a3cec0(void*, u64); }\n'
def run(a,sym,sig,chk,pre,c1,c2,c3,ex=''):
    EX=ex; ex=''
    V=[]
    for R in ('u32','u64'):
     for cp in (0,1):
      for tmp in ('u64 v;','B8 v;','u8 v[8];'):
       for p in pre:
        def fx(s):
            s=s.replace('TMP',tmp)
            if tmp!='u64 v;': s=s.replace('(VAL)','(*(u64*)&v)')
            else: s=s.replace('(VAL)','v')
            if cp: s=re.sub(r'CP(8|16)\(([^,]+), ([^)]+)\)',r'*(B\1*)(\2) = *(const B\1*)(\3)',s)
            else: s=re.sub(r'CP(8|16)\(([^,]+), ([^)]+)\)',r'__builtin_memcpy(\2, \3, \1)',s)
            return s
        l4,l5='case 4: case 5:','case 6: case 7:'
        d='if (%s) return 3; %s switch (T) { case 1: case 2: case 3: %s break; case 4: case 5: %s %s break; case 6: case 7: %s break; default: return 3; } return 0;'%(chk,p,c1,ex,c2,c3)
        e='u32 r = 3; if (!(%s)) { %s switch (T) { case 1: case 2: case 3: %s r = 0; break; case 4: case 5: %s %s r = 0; break; case 6: case 7: %s r = 0; break; } } return r;'%(chk,p,c1,ex,c2,c3)
        T='t' if p[-5:]=='/*T*/' or a in('00a2d7e4','00a2da24') else 'a->t'
        for b in (d,e,d.replace(' break;',' return 0;').replace('} return 0;','}')):
            z=H+'%s f(%s) { %s }\n// as %s %s\n'%(R,sig,fx(b).replace('(T)','(%s)'%T),sym,a); V.append(z); V+=[q for q in forms(z) if 'u32 g(' in q or 'int g(' in q][:4]
    V=[v.replace('case 4: case 5:','case 4: case 5: case 8:') if EX else v for v in V]; V=list(dict.fromkeys(V)); go2(a,V,['-O2'],'u2',900)

P1=['a->t = t; ((u32*)a)[1] = 0; ((u32*)a)[2] = 0; ((u32*)a)[3] = 0; ((u32*)a)[4] = 0; a->v = p;','a->t = t; ((u32*)a)[4] = 0; ((u32*)a)[1] = 0; ((u32*)a)[2] = 0; ((u32*)a)[3] = 0; a->v = p;','a->t = t; ((u32*)a)[1] = ((u32*)a)[2] = ((u32*)a)[3] = ((u32*)a)[4] = 0; a->v = p;','a->t = t; ((u32*)a->d)[0] = 0; ((u32*)a->d)[1] = 0; ((u32*)a->d)[2] = 0; ((u32*)a->d)[3] = 0; a->v = p;']
NC=['__builtin_expect(!a, 0) || !s','!a || !s']
for c in NC:
  run('00a2d7e4','._Z1fP2AdjPKhtj','Ad* a, u32 t, const u8* s, u16 p, u32 q',c,P1,'CP16(a->d, s);','{ TMP fn_00a3cfac(&v, s); CP8(a->d, &v); }','{ TMP fn_00a3cfac(&v, s); CP8(a->d, &v); a->v = p | q << 16; }')
  run('00a2da24','._Z1fP2AdjPKhtj','Ad* a, u32 t, const u8* s, u16 p, u32 q',c,P1,'{ TMP CP8(&v, s); fn_00a3cf08(a->d, (VAL)); }','CP16(a->d, s);','CP16(a->d, s); a->v = p | q << 16;')
P2=['u32 t = a->t; *p = a->v; *o_t = t; *q = 0;','u32 t = a->t; *o_t = t; *p = a->v; *q = 0;','u32 t = a->t; u32 v = a->v; *p = v; *o_t = t; *q = 0;','u32 t = *o_t = a->t; *p = a->v; *q = 0;']
P2=[x+' /*T*/' for x in P2]
run('00a2d414','._Z1fPK2AdPjPhjPtS4_','const Ad* a, u32* o_t, u8* o, u32 n, u16* p, u16* q','!a || !o_t || !o || !p || !q || n < 16',P2,'CP16(o, a->d);','{ TMP CP8(&v, a->d); fn_00a3cec0(o, (VAL)); }','{ TMP CP8(&v, a->d); fn_00a3cec0(o, (VAL)); *q = a->v >> 16; }')
run('00a2d648','._Z1fPK2AdPjPhPtS4_','const Ad* a, u32* o_t, u8* o, u16* p, u16* q','!a || !o_t || !o || !p || !q',P2,'{ TMP fn_00a3cfac(&v, a->d); *(u64*)o = (VAL); }','CP8(o, a->d);','CP8(o, a->d); *q = a->v >> 16;','} if (0) {')
