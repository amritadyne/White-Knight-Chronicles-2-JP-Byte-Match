from rr3 import *
from wrapg import forms
H='#include "wkc2.h"\ntypedef unsigned long long u64;\nstruct Ad { u32 t; u8 d[16]; u32 v; };\nextern "C" { void fn_00a3cfac(void*, const void*); void fn_00a3cf08(void*, u64); void fn_00a3cec0(void*, u64); }\n'
def exp(b):
    # b uses OK / BAD markers: return 0 / fallthrough
    return b
def go(a,sym,sig,chk,pos,P,c1,c2,c3,w=700):
    V=[]
    for p in P:
      for R in ('u32','int'):
        sw=lambda ok,bad:'switch (t) { case 1: case 2: case 3: %s %s case 4: case 5: %s %s case 6: case 7: %s %s default: %s }'%(c1,ok,c2,ok,c3,ok,bad)
        B=['if (%s) { %s %s } return 3;'%(pos,p,sw('return 0;','break;')),
           'if (%s) { %s %s } return 3;'%(pos,p,sw('return 0;','return 3;')),
           '%s r = 3; if (%s) { %s %s } return r;'%(R,pos,p,sw('r = 0; break;','break;')),
           '%s r = 3; if (%s) { %s r = 0; %s } return r;'%(R,pos,p,sw('break;','r = 3; break;')),
           '%s r = 0; if (%s) { %s %s } else r = 3; return r;'%(R,pos,p,sw('break;','r = 3; break;')),
           '%s r; if (%s) { %s %s return 0; } return 3;'%(R,pos,p,sw('break;','return 3;')),
           'if (%s) goto bad; %s %s return 0; bad: return 3;'%(chk,p,sw('break;','goto bad;')),
           '%s r = 0; if (%s) r = 3; else { %s %s } return r;'%(R,chk,p,sw('break;','r = 3; break;')),
           '%s r = 0; if (%s) return 3; %s %s return r;'%(R,chk,p,sw('break;','r = 3; break;')),
           '%s r; if (%s) return 3; %s %s return r;'%(R,chk,p,sw('r = 0; break;','r = 3; break;'))]
        for b in B: V.append(H+'%s f(%s) { %s }\n// as %s %s\n'%(R,sig,b,sym,a))
    V=list(dict.fromkeys(V)); go2(a,V,['-O2'],'u2',w)
P1=['a->t = t; ((u32*)a)[1] = 0; ((u32*)a)[2] = 0; ((u32*)a)[3] = 0; ((u32*)a)[4] = 0; a->v = p;','a->t = t; u32* w = (u32*)a->d; w[0] = 0; w[1] = 0; w[2] = 0; w[3] = 0; a->v = p;']
C=lambda n,d,s:'__builtin_memcpy(%s, %s, %d);'%(d,s,n)
go('00a2d7e4','._Z1fP2AdjPKhtj','Ad* a, u32 t, const u8* s, u16 p, u32 q','!a || !s','a && s',P1,C(16,'a->d','s'),'{ u64 v; fn_00a3cfac(&v, s); '+C(8,'a->d','&v')+' }','{ u64 v; fn_00a3cfac(&v, s); '+C(8,'a->d','&v')+' a->v = p | q << 16; }')
go('00a2da24','._Z1fP2AdjPKhtj','Ad* a, u32 t, const u8* s, u16 p, u32 q','!a || !s','a && s',P1,'{ u64 v; '+C(8,'&v','s')+' fn_00a3cf08(a->d, v); }',C(16,'a->d','s'),C(16,'a->d','s')+' a->v = p | q << 16;')
b8=C(8,'o','a->d')
go('00a2d648','._Z1fPK2AdPjPhPtS4_','const Ad* a, u32* o_t, u8* o, u16* p, u16* q','!a || !o_t || !o || !p || !q','a && o_t && o && p && q',['u32 t = a->t; *p = a->v; *o_t = t; *q = 0;'],'{ u64 v; fn_00a3cfac(&v, a->d); '+C(8,'o','&v')+' }',b8+' return 0; case 8: '+b8,b8+' *q = a->v >> 16;')
go('00a2d648','._Z1fPK2AdPjPhPtS4_','const Ad* a, u32* o_t, u8* o, u16* p, u16* q','!a || !o_t || !o || !p || !q','a && o_t && o && p && q',['u32 t = a->t; *p = a->v; *o_t = t; *q = 0;'],'{ struct { int a, b; } v; fn_00a3cfac(&v, a->d); *(u64*)o = *(u64*)&v; }',b8+' return 0; case 8: '+b8,b8+' *q = a->v >> 16;')
go('00a2d648','._Z1fPK2AdPjPhPtS4_','const Ad* a, u32* o_t, u8* o, u16* p, u16* q','!a || !o_t || !o || !p || !q','a && o_t && o && p && q',['u32 t = a->t; *p = a->v; *o_t = t; *q = 0;'],'{ struct Vv { int a, b; } v; fn_00a3cfac(&v, a->d); *(Vv*)o = v; }',b8+' return 0; case 8: '+b8,b8+' *q = a->v >> 16;')
