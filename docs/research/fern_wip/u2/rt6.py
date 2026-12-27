from rr3 import *
s=open(S+'/u2/rt2.py').read().split("V={")[0]; exec(s)
import collections
def structs(I,c1,c2,c3):
  # yields (prefix, body)
  sg='Ad* a, u32 t, const u8* s, u16 p, u32 q'; ar='a, t, s, p, q'
  sws=[('switch (t) { case 1: case 2: case 3: %s RET0 case 4: case 5: %s RET0 case 6: case 7: %s RET0 default: RET3 }'%(c1,c2,c3))]
  sws.append(sws[0].replace('default: RET3 }','}'))
  for w in sws:
   ok=w.replace('RET0','return 0;').replace('RET3','return 3;')
   br=w.replace('RET0','break;').replace('RET3','return 3;')
   rr=w.replace('RET0','r = 0; break;').replace('RET3','r = 3; break;')
   rz=w.replace('RET0','break;').replace('RET3','r = 3; break;')
   gg=w.replace('RET0','return 0;').replace('RET3','goto bad;')
   nd=ok if 'default' in ok else ok+' return 3;'
   def T(b): return '',b
   yield T('if (!a) return 3; if (s) { %s } return 3;'%(I+ok))
   yield T('if (a) { if (!s) return 3; %s } return 3;'%(I+ok))
   yield T('u32 r = 3; if (!a) return r; if (s) { %s } return r;'%(I+rr))
   yield T('u32 r = 3; if (!a || !s) return r; %s return r;'%(I+rr))
   yield T('u32 r; if (!a) r = 3; else if (!s) r = 3; else { %s } return r;'%(I+'r = 0; '+rz))
   yield T('u32 r = 0; if (!a || !s) r = 3; if (!r) { %s } return r;'%(I+rz))
   yield T('u32 r = 0; if (!a || !s) { r = 3; goto e; } %s e: return r;'%(I+rz))
   yield T('if (!a || !s) goto bad; %s bad: return 3;'%(I+gg))
   yield T('if (!a) goto bad; if (!s) goto bad; %s bad: return 3;'%(I+gg))
   yield T('do { if (!a || !s) break; %s } while (0); return 3;'%(I+ok))
   yield T('if (!a || !s || t > 7) return 3; %s'%(I+nd))
   yield T('if (a == 0 || s == 0) { return 3; } else { %s }'%(I+nd))
   for G in ('static inline u32 g(%s) { if (!s) return 3; %s }\n'%(sg,I+nd),'static inline u32 g(%s) { if (s) { %s } return 3; }\n'%(sg,I+nd),'static inline u32 g(%s) { u32 r = 3; if (s) { %s } return r; }\n'%(sg,I+rr)):
    yield G,'if (!a) return 3; return g(%s);'%ar
    yield G,'u32 r = 3; if (a) r = g(%s); return r;'%ar
    yield G,'return a ? g(%s) : 3;'%ar
   G='static inline u32 st(%s) { if (!a || !s) return 3; %s return 0; }\n'%(sg,I); 
   yield G,'u32 r = st(%s); if (r) return r; %s'%(ar,nd)
   yield G,'if (st(%s)) return 3; %s'%(ar,nd)
   yield G,'u32 r = st(%s); if (r == 0) { %s } return r;'%(ar,rz)
   yield 'static inline bool ck(const void* a, const void* b) { return a && b; }\n','if (!ck(a, s)) return 3; %s'%(I+nd)
   yield 'static inline bool ck(const void* a, const void* b) { if (!a) return false; if (!b) return false; return true; }\n','if (!ck(a, s)) return 3; %s'%(I+nd)
if __name__=='__main__':
 for a in ('00a2d7e4','00a2da24'):
  V=[]
  h16='static inline void h16(u8* d, const void* s) { __builtin_memcpy(d, s, 16); }\n'
  h8a='static inline void h8(u8* d, const void* s) { u64 v; fn_00a3cfac(&v, s); __builtin_memcpy(d, &v, 8); }\n'
  h8b='static inline void h8(u8* d, const void* s) { u64 v; __builtin_memcpy(&v, s, 8); fn_00a3cf08(d, v); }\n'
  k8,k16='h8(a->d, s);','h16(a->d, s);'
  for II in (I,I.replace('a->v = p; ','')+' a->v = p; '):
   for pr,b in structs(II,*((k16,k8,k8+' a->v = p | q << 16;') if a=='00a2d7e4' else (k8,k16,k16+' a->v = p | q << 16;'))):
    V.append(H+h16+(h8a if a=='00a2d7e4' else h8b)+pr+'u32 f(Ad* a, u32 t, const u8* s, u16 p, u32 q) { %s }\n// as ._Z1fP2AdjPKhtj %s\n'%(b,a))
  r,D=bat.score(a,V,fl=['-O2']); m=sorted(range(len(V)),key=lambda i:r[i]); print(a,r[:60]); bat.show(a,D[m[0]],500)
  open(S+'/u2/last_%s.cpp'%a,'w').write(V[m[0]]); print(V[m[0]][-600:])
  if r[m[0]]==0: open(S+'/gm/u2_%s.cpp'%a,'w').write(V[m[0]]); print('MATCH')
