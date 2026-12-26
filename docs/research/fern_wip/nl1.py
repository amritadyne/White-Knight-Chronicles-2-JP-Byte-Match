import sys,os,itertools
import ng5; from ng5 import *
from nd6 import SC
F.clear()
from mam import main
P=[]
# 00b850ac
for t in ('u8*','u32'):
 for y in ('int','u32'):
  for idx in ('tb[(y & 1) * 64 + x * 4 + k]','tb[y & 1][x * 4 + k]','q[k]','q[x * 4 + k]'):
   for bd in ('for (int x = 0; x < 16; x++) { %s for (int k = 0; k < 4; k++) *(u8*)(d + IDX) = s[k]; s += 4; }','for (int x = 0; x < 16; x++) for (int k = 0; k < 4; k++) *(u8*)(d + IDX) = s[x * 4 + k];','for (int x = 0; x < 16; x++) { %s u32 a = IDX0, b = IDX1, c = IDX2, e = IDX3; ((u8*)d)[a] = s[0]; ((u8*)d)[b] = s[1]; ((u8*)d)[c] = s[2]; ((u8*)d)[e] = s[3]; s += 4; }','for (int x = 0; x < 16; x++) { %s *(u8*)(d + IDX0) = s[0]; *(u8*)(d + IDX1) = s[1]; *(u8*)(d + IDX2) = s[2]; *(u8*)(d + IDX3) = s[3]; s += 4; }'):
    for st in ('d += 64;','s += 64; d += 64;'):
     b=bd
     decl='extern const u32 tb[2][64] __asm__("lbl_tb");' if 'tb[y' in idx else 'extern const u32 tb[128] __asm__("lbl_tb");'
     pre=''
     if idx=='q[k]': pre=' const u32* q = tb + (y & 1) * 64 + x * 4;'
     if idx=='q[x * 4 + k]': pre=' const u32* q = tb + (y & 1) * 64;'
     if '%s' in b: b=b%pre
     elif idx=='q[k]': continue
     else: b=pre+' '+b
     for k in range(4): b=b.replace('IDX%d'%k,idx.replace('+ k','+ %d'%k).replace('[k]','[%d]'%k))
     b=b.replace('IDX',idx)
     if 's += 4' in b and st[0]=='s': continue
     if 's[x' in b and st[0]!='s': continue
     P.append((t,SA+decl+'\nint f(const u8* s, %s d) { for (%s y = 0; y < 4; y++) { %s %s } return 0; }'%(t,y,b,st)))
     P.append((t,P[-1][1].replace('y < 4; y++','; ').replace(st+' }','if (++y == 4) break; '+st+' }').replace('y < 4','')))
C('00b850ac','PKhPh',*[s for t,s in P if t=='u8*']);C('00b850ac','PKhj',*[s for t,s in P if t!='u8*'])
P=[]
for ty in ('u32','u8','int'):
 for r in ('u32','u8','int'):
  for b in ('return f == 134 ? 8 : f == 135 ? 16 : f == 136 ? 16 : 0;','if (f == 134) return 8; if (f == 135) return 16; if (f == 136) return 16; return 0;','switch (f) { case 134: return 8; case 135: return 16; case 136: return 16; } return 0;','return f == 134 ? 8 : (f == 135 || f == 136) ? 16 : 0;','u32 r = 0; if (f == 134) r = 8; else if (f == 135) r = 16; else if (f == 136) r = 16; return r;'):
   P.append((ty,'typedef unsigned char u8;\n'+SA+'%s f(%s f) { %s }'%(r,ty,b)))
for t,m in (('u32','j'),('u8','h'),('int','i')): C('00b76ca0',m,*[s for a,s in P if a==t])
P=[]
for b in ('sc1(p->b, 101); sc1(p->a, 106);',):
 P.append(SA+SC+'struct Pt { u32 a, b; };\nvoid f(Pt* p) { %s }'%b)
C('00b78fec','P2Pt',*P);C('00b79024','P2Pt',*P)
P=[]
for c in ('t->x.b4 = s->b4; t->x.b5 = s->b5; t->x.w8 = s->w8; t->x.w12 = s->w12; t->x.h16 = s->h16; t->x.h18 = s->h18; t->x.b20 = s->b20; t->x.b21 = s->b21;','t->x.b4 = s->b4; t->x.b5 = s->b5; t->x.h18 = s->h18; t->x.b20 = s->b20; t->x.w8 = s->w8; t->x.w12 = s->w12; t->x.b21 = s->b21; t->x.h16 = s->h16;','t->x.cp(*s);','t->x.b4 = s->b4; t->x.b20 = s->b20; t->x.b21 = s->b21; t->x.b5 = s->b5; t->x.w8 = s->w8; t->x.w12 = s->w12; t->x.h16 = s->h16; t->x.h18 = s->h18;','t->x.b21 = s->b21; t->x.b4 = s->b4; t->x.b5 = s->b5; t->x.b20 = s->b20; t->x.w8 = s->w8; t->x.w12 = s->w12; t->x.h16 = s->h16; t->x.h18 = s->h18;','t->x = *s;'):
 for a in ('if (s) { @ t->a->p = &t->x; } else t->a->p = 0;','if (s) { @ s = &t->x; } t->a->p = s;','if (!s) { t->a->p = 0; return; } @ t->a->p = &t->x;','if (s) { @ t->a->p = &t->x; } else t->a->p = s;','if (s) { Tg* q = &t->x; @ t->a->p = q; } else t->a->p = s;','if (s) { Tg* q = &t->x; @ s = q; } t->a->p = s;'):
  for v in ('','virtual void v();'):
   w=a.replace('@',c)
   if ' q = ' in w: w=w.replace('t->x.','q->').replace('t->x = ','*q = ')
   P.append(SA+'struct Tg { %s %su8 b4, b5; u32 w8, w12; u16 h16, h18; u8 b20, b21; inline void cp(const Tg& o) { b4 = o.b4; b5 = o.b5; h18 = o.h18; b20 = o.b20; w8 = o.w8; w12 = o.w12; b21 = o.b21; h16 = o.h16; } };\nstruct P3 { u32 z[30]; Tg* p; }; struct T { u32 z[23]; P3* a; u32 z2[102]; Tg x; };\nvoid f(T* t, Tg* s) { %s }'%(v,'' if v else 'u32 z; ',w))
C('00b78d88','P1TP2Tg',*P)
P=[]
for i in ('int r = fn_01057a28(67); if (r == (int)0x80012003) return 0x8076000f; if (r == 0) fn_0105a008(&tv); return r;','int r = fn_01057a28(67); if (r != (int)0x80012003) { if (r == 0) fn_0105a008(&tv); } else r = 0x8076000f; return r;','int r = fn_01057a28(67); if (r == (int)0x80012003) r = 0x8076000f; else if (!r) fn_0105a008(&tv); return r;'):
 for n in ('static __thread int tp[2]; static __thread int tv;','static __thread int tv;'):
  P.append(SA+'extern "C" { int fn_01057a28(int); void fn_0105a008(int*); }\n%s\nint f() { %s }'%(n,i))
C('00b8b2c8','v',*P)
if __name__=='__main__': main()
