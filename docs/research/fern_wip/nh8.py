import sys,os,itertools,re
import ng5; from ng5 import *
F.clear()
from mam import main
W1='static inline void w1(Ct* c, u32 a, u32 b) { if (c->cur + 2 > c->end) { if (c->cb(c, 2) != 0) return; } u32* q = c->cur; q[0] = a; q[1] = b; c->cur += 2; }\n'
SC='static inline void sci(Ct* c, u16 x, u16 y, u16 w, u16 h) { if (c->cur + 3 > c->end) { if (c->cb(c, 3) != 0) return; } u32* q = c->cur; q[0] = 0x808c0; q[1] = x | (w << 16); q[2] = y | (h << 16); c->cur += 3; }\n'
HDR='union U { float f; u32 u; };\nstatic inline u32 fu(float f) { U u; u.f = f; return u.u; }\nstruct P3 { u32 z[5]; Ct* c; }; struct G { u32 z[23]; P3* a; }; extern G* g __asm__("lbl_g");\nstruct V { u16 x, y, w, h; float mn, mx; float sc[4]; float of[4]; u16 sx, sy, sw, sh; u32 w56, w60; u32 d64, d68, d72, d76; };\n'
VPs=[]
ld={0:'U o[4], s[4]; o[0].f = of[0]; o[1].f = of[1]; o[2].f = of[2]; o[3].f = of[3]; s[0].f = sc[0]; s[1].f = sc[1]; s[2].f = sc[2]; s[3].f = sc[3];',
 1:'U o[4], s[4]; for (int i = 0; i < 4; i++) o[i].f = of[i]; for (int i = 0; i < 4; i++) s[i].f = sc[i];',
 2:'U d[8]; d[0].f = of[0]; d[1].f = of[1]; d[2].f = of[2]; d[3].f = of[3]; d[4].f = sc[0]; d[5].f = sc[1]; d[6].f = sc[2]; d[7].f = sc[3];',
 3:'U o[4]; U s[4]; o[0].f = *of++; o[1].f = *of++; o[2].f = *of++; o[3].f = *of; s[0].f = *sc++; s[1].f = *sc++; s[2].f = *sc++; s[3].f = *sc;',
 4:'U o0, o1, o2, o3, s0, s1, s2, s3; o0.f = of[0]; o1.f = of[1]; o2.f = of[2]; o3.f = of[3]; s0.f = sc[0]; s1.f = sc[1]; s2.f = sc[2]; s3.f = sc[3];'}
def nm(k,i):
  return {2:'d[%d].u'%i,4:('o%d.u' if i<4 else 's%d.u')%(i%4)}.get(k,('o[%d].u' if i<4 else 's[%d].u')%(i%4))
def cm(k): return 'q = c->cur; q[0] = 0x200a20; '+' '.join('q[%d] = %s;'%(i+1,nm(k,i)) for i in range(8))+' c->cur += 9; '
for k in ld:
 for mm in ('u32 a = fu(mn), b = fu(mx);',''):
  for pos in (0,1):
   chk='if (c->cur + 24 > c->end) { if (c->cb(c, 24) != 0) return; }'
   a,b=('a','b') if mm else ('fu(mn)','fu(mx)')
   body_='u32* q = c->cur; q[0] = 0x80a00; q[1] = x | (w << 16); q[2] = y | (h << 16); c->cur += 3; %s q = c->cur; q[0] = 0x80394; q[1] = %s; q[2] = %s; c->cur += 3; '%('' ,a,b)+cm(k)*2
   VPs.append('static inline void vp(Ct* c, u16 x, u16 y, u16 w, u16 h, float mn, float mx, const float* sc, const float* of) { %s %s %s %s }\n'%(chk if pos else '',ld[k]+' '+mm,'' if pos else chk,body_))
P=[];Q=[]
for v in VPs:
 for ga in ('g->a->c','p->a->c'):
  pre='G* p = g; ' if ga[0]=='p' else ''
  a,b,c,d=['vp(%s, v->x, v->y, v->w, v->h, v->mn, v->mx, v->sc, v->of);'%ga,'sci(%s, v->sx, v->sy, v->sw, v->sh);'%ga,'w1(%s, 0x41d90, v->w56);'%ga,'w1(%s, 0x41d8c, v->w60);'%ga]
  h=SA+CT+W1+SC+HDR+v
  P.append(h+'void f(V* v) { %s%s %s %s %s }'%(pre,a,b,c,d))
  Q.append(h+'void f(V* v) { %sif (v->d72) { %s v->d72 = 0; } if (v->d76) { %s v->d76 = 0; } if (v->d64) { %s v->d64 = 0; } if (v->d68) { %s v->d68 = 0; } }'%(pre,a,b,c,d))
C('00b83b18','P1V',*P);C('00b835f8','P1V',*Q)
if __name__=='__main__': main()
