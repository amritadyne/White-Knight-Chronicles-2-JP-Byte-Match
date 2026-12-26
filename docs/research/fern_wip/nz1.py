import re,itertools,os,sys; from ng5 import *
from np7 import sc
from par import par
from stl import stf
import classgen
_o=classgen.Original()
def cs(a): return '"'+_o.read(a,300).split(b'\0')[0].decode('latin1').replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')+'"'
F.clear()
z='#include "wkc2.h"\n#define likely(x) __builtin_expect(!!(x), 1)\n#define unlikely(x) __builtin_expect(!!(x), 0)\n'
VL='extern "C" { static __attribute__((noinline)) void fn_00adea8c(const char* a, ...) { __asm__ volatile("" : : "r"(a) : "memory"); stub_any(); } }\n'
EX='extern "C" { char* fn_00bcdd90(int); void fn_00ab6d6c(void*); void fn_00ab6c68(void*); int fn_0105af48(void*); int fn_0105b1c8(void*); int fn_0105b228(void*); int fn_0105b268(void*); int fn_0105af28(void*); int fn_0105af08(void*, u64); int fn_0105b1e8(void*, void*, void*); int fn_0105afe8(void*, void*); void fn_00c5f384(void*); void fn_00c5f3ac(void*); void fn_00ac7a50(char*, const char*, u64); }\n'
TY='''struct Cd { u32 a, b; }; struct Mt { u64 x; u32 y, y2; u64 w; }; struct Iv { Cd c; Mt m; }; IVX Iv iv __asm__("lbl_IV");
'''
def H(ex='',own='extern'): return z+SCS+VL+EX+TY.replace('IVX',own)+ex
SCS=sc(1)+sc(2)
FAIL='if (unlikely(r != 0)) fn_00adea8c(%s, t->nm, r, fn_00bcdd90(r)); '
OP={ # addr: (type member, valid test, call, invalid string)
'00adead4':('u32 id;','t->id != 0','sc1(t->id, 127)',0x1208e30,0x1208e78,''),
'00adeb80':('u32 id;','t->id != 0','sc2(t->id, 0, 125)',0x1208ea0,0x1208ee8,''),
'00adec30':('u32 id;','t->id != 0','sc1(t->id, 124)',0x1208f10,0x1208f58,''),
'00adecdc':('u32 id;','t->id != 0','sc2(t->id, 0, 122)',0x1208f80,0x1208fc8,''),
'00adee20':('u32 id;','t->id != 0','sc1(t->id, 121)',0x1209028,0x1209070,'fn_00ab6d6c(t); '),
'00adfc28':('u32 z1; Cd c;','t->c.a != 0','fn_0105b228(&t->c)',0x12092f0,0x1209328,''),
'00adfcd8':('u32 z1; Cd c;','t->c.a != 0','fn_0105b268(&t->c)',0x1209348,0x1209380,''),
'00adfd88':('u32 z1; Mt m;','t->m.y != iv.m.y','fn_0105af28(&t->m)',0x12093a0,0x12093d8,''),
'00adfe40':('u32 z1; Mt m;','t->m.y != iv.m.y','fn_0105af08(&t->m, 0)',0x1209400,0x1209430,''),
'00adf258':('u32 z1; Mt m;','t->m.y != iv.m.y','fn_0105b1c8(&t->m)',0x1209188,0x12091d0,'fn_00ab6d6c(t); '),
}
OP['00adfefc']=OP['00adf258']
STR={}
import subprocess
for a,(mem,v,c,m1,m2,post) in OP.items():
  for own in ('extern',''):
    for vv in (v,' != '.join(reversed(v.split(' != ')))):
      for k in range(2):
        inv='fn_00adea8c(%s, t->nm); '%cs(m2)
        b=['if (likely(%s)) { int r = %s; %s} else %s%s'%(vv,c,FAIL%cs(m1),inv,post),'if (unlikely(%s)) %selse { int r = %s; %s} %s'%(vv.replace('!=','=='),inv,c,FAIL%cs(m1),post)][k]
        C(a,'P1T',H(own=own)+'struct T { u32 z0, mg; const char* nm; %s };\nvoid f(T* t) { %s }'%(mem,b))
# thread
for b in ('if (likely(t->id != 0)) { u64 e; int r = sc2(t->id, (u64)&e, 44); %st->id = 0; }','if (likely(t->id != 0)) { u64 e; int r = sc2(t->id, (u64)&e, 44); %s} t->id = 0;'):
    C('00aded8c','P1T',H()+'struct T { u32 z0, mg; const char* nm; u32 z[5]; u64 id; };\nvoid f(T* t) { %s }'%(b%(FAIL%cs(0x1208ff0))))
for a in ('00adeec4','00adef28'):
    C(a,'P1T',H()+'struct T { u32 z0, mg; const char* nm; u32 z[5]; u64 id; };\nvoid f(T* t) { if (unlikely(t->id != 0)) { fn_00adea8c(%s, t->nm); t->id = 0; } fn_00ab6d6c(t); }'%cs(0x1209090))
for a in ('00adf080','00adfb74'):
  for own in ('extern',''):
   for k in ('t->c = iv.c; ','t->c.a = iv.c.a; t->c.b = iv.c.b; '):
    C(a,'P1T',H(own=own)+'struct T { u32 z0, mg; const char* nm; u32 z1; Cd c; };\nvoid f(T* t) { if (likely(t->c.a != 0)) { int r = fn_0105af48(&t->c); %s%s} fn_00ab6d6c(t); }'%(FAIL%cs(0x1209118),k))
# rwlock ctor
C('00adef8c','P1TPKc',H().replace('struct Iv','struct Iv')+'extern "C" void fn_00c5f35c(void*);\nstruct RA { u32 proto, shr; u64 key; int fl; int pd; char nm[8]; };\nstruct T { u32 z0, mg; const char* nm; u32 a, b, c; };\nvoid f(T* t, const char* n) { fn_00ab6c68(t); t->nm = n; t->a = 0; t->b = 0; t->c = 0; fn_00c5f35c(t); t->mg = 0x72776c6b; RA ra; ra.proto = 2; ra.shr = 512; ra.key = 0; t->a = 0; ra.fl = 0; ra.nm[0] = 0; int r = sc2((u32)&t->a, (u32)&ra, 120); %s}'%(FAIL%cs(0x012090d8)))
# mutex / cond ctors
for own in ('extern',''):
 for k in ('t->m = iv.m; ',):
  for o in ('A at; at.p = 2; at.r = 16; at.n[0] = 0; fn_00ac7a50(at.n, n, 8); ','A at = { 2, 16, "" }; fn_00ac7a50(at.n, n, 8); ','A at; at.n[0] = 0; at.p = 2; at.r = 16; fn_00ac7a50(at.n, n, 8); '):
   for w in range(3):
    b=[o+k,k+o,o.replace('fn_00ac7a50',k+'fn_00ac7a50')][w]
    for a in ('00adf308','00adf410'):
     C(a,'P1TPKc',H(own=own)+'struct A { u32 p, r; char n[8]; };\nstruct T { u32 z0, mg; const char* nm; u32 z1; Mt m; };\nvoid f(T* t, const char* n) { fn_00ab6c68(t); t->nm = n; fn_00c5f3ac(t); t->mg = 0x6d757478; %sint r = fn_0105afe8(&t->m, &at); %s}'%(b,FAIL%cs(0x12091f0)))
 for k in range(3):
  for a in ('00adf134','00adffac'):
   s='char an[8]; an[0] = 0; fn_00ac7a50(an, n, 8); '
   e=FAIL.replace('fn_00adea8c(','{ fn_00adea8c(')%cs(0x1209150)+'t->c = iv.c; } '
   b=[s+'t->c = iv.c; ','t->c = iv.c; '+s,s+'Cd x = iv.c; t->c = x; '][k]
   ee=e if k<2 else e.replace('t->c = iv.c','t->c = x')
   C(a,'P1TPKcP1NP1M',H(own=own)+'struct M { u32 z[4]; Mt m; }; struct N;\nstruct T { u32 z0, mg; const char* nm; N* o; Cd c; };\nvoid f(T* t, const char* n, N* o, M* m) { fn_00ab6c68(t); t->nm = n; t->o = o; fn_00c5f384(t); t->mg = 0x636f6e64; %sint r = fn_0105b1e8(&t->c, &m->m, an); %s}'%(b,ee))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],8)
