import os,sys,re
S=os.environ['S']
sys.path.insert(0,S+'/u2')
from rp1 import *
H='''#include "wkc2.h"
typedef unsigned long long u64;
extern "C" { extern char size_[]; extern char bin_[]; extern char g_01550c80_[]; }
struct C { u8 b0, b1; u16 x2; u32 y[3]; char* a16; u16 h20, h22; char* a24; char* a28; u16 h32, h34, h36, h38, h40, h42, h44, h46, h48, h50, h52, h54; u32 w56; char* a60; u32 w64, w68; u32 z[10]; u32 w112; u32 w116; char* a120; };
struct Hd { u64 bin; u16 sz; u16 dl; u32 w12, w16, w20, w24; u16 h28, h30; u32 w32, w36; u32 p[2]; u64 l[19]; u64 u200, u208, u216, u224; };
'''
E1='static inline u64 E(u32 p, u32 n) { return (u64)p | ((u64)n << 32); }\n'
E2='static inline u64 E(u32 p, u32 n) { return ((u64)n << 32) | (u64)p; }\n'
E3='struct Le { u64 v; void set(u32 p, u32 n) { v = ((u64)n << 32) | (u64)p; } };\n'
def body(k):
 g={0:'if (c->%s) { u32 p = (u32)c->%s + o; ',1:'u32 q = (u32)c->%s; if (q) { u32 p = q + o; '}
 def blk(m,sets,n0):
  t='if (c->%s) { u32 p = (u32)c->%s + o; %s } else { %s }'%(m,m,sets,' '.join('l[%d] = 0;'%x for x in n0)); return t
 return ' '.join([
 'l[0] = 0;',blk('a16','l[1] = E(p, c->h20); l[2] = E(p + c->h20, c->h22);',(1,2)),
 'l[3] = E(c->h44, c->h48); l[4] = E(c->h46, c->h50);',
 blk('a60','l[5] = E(p, c->h52); l[6] = E(p + c->h52, c->h54);',(5,6)),'l[7] = 0;',
 blk('a24','l[8] = E(p, c->h32); l[9] = E(p + c->h32, c->h34); l[10] = E(p + c->h32 + c->h34, c->h36);',(8,9,10)),
 blk('a28','l[11] = E(p, c->h38); l[12] = E(p + c->h38, c->h40); l[13] = E(p + c->h38 + c->h40, c->h42);',(11,12,13)),
 'l[14] = 0; l[15] = 0; l[16] = E((u32)c, 16);',
 blk('a120','l[17] = E(p, c->w112);',(17,)),'l[18] = 0;'])
def tail(k):
 a='d->u200 = u; d->u208 = c->b1 << 4; d->u216 = 0; d->u224 = (u32)g_01550c80_;'
 b='d->bin = (u32)bin_; d->sz = ((u32)size_ + 15) >> 4; d->w12 = 0; d->w16 = 1; d->w20 = c->w64; d->w32 = 0; d->w24 = 0; d->dl = 152; d->w20 += 1024; d->h30 = c->w68; d->h28 = 0; d->w36 = 0;'
 return [a+' '+b,b+' '+a][k]
V=[]
for e in (E1,E2):
 for k in (0,1):
  for pt in ('u64* l = d->l;','volatile u64* l = d->l;'):
   for sg in ('Hd* d, u32 u, const C* c, u32 o','Hd* d, void* u_, C* c, u32 o'):
     V.append(H+e+'void f(%s) { %s%s %s %s }\n// as ._Z1fP2Hd%s 00b37c68\n'%(sg,'u32 u = (u32)u_; ' if 'u_' in sg else '',pt,body(0),tail(k),'jPK1Cj' if 'const' in sg else 'PvP1Cj'))
go('00b37c68',V)
print('=====')
W=V; V=[]
z=W[4]
X=[]
for e in ('static inline u64 E(u32 p, u32 n) { u64 v = n; v <<= 32; v |= p; return v; }\n','static inline u64 E(u32 p, u64 n) { return (n << 32) | p; }\n','static inline u64 E(u32 p, int n) { return ((u64)(u32)n << 32) | p; }\n','static inline u64 E(u32 p, u16 n) { return ((u64)n << 32) | p; }\n','static inline u64 E(u64 p, u32 n) { return ((u64)n << 32) | p; }\n','static inline u64 E(void* p, u32 n) { return ((u64)n << 32) | (u32)p; }\n','static inline u64 E(u32 p, u32 n) { return p | ((u64)n << 32); }\n','static inline u64 E(u32 p, u32 n) { return ((u64)n << 32) + p; }\n'):
 for q in ('u32 p = (u32)(c->\\1 + o);','char* q = c->\\1; u32 p = (u32)q + o;','u32 q = (u32)c->\\1; u32 p = q + o;'):
  for pc in (0,1):
   v=z.replace(E1,e) if E1 in z else z.replace(E2,e)
   v=re.sub(r'u32 p = \(u32\)c->(\w+) \+ o;',q,v)
   if pc: v=v.replace('volatile u64* l','u64* l') if 'volatile u64* l' in v else v.replace('u64* l = d->l;','volatile u64* l = d->l;')
   if 'void* p' in e: v=re.sub(r'E\((?!void|u32\))([^,]+),',r'E((void*)(\1),',v)
   V.append(v)
import tryd
r=tryd.score('00b37c68',V,['-O3']); print([x[0] for x in r]); m=min(range(len(V)),key=lambda i:r[i][0]); print('; '.join(r[m][1])[:1800]); open(S+'/u2/last_00b37c68.cpp','w').write(V[m]); print(m)
