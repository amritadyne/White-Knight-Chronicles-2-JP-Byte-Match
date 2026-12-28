"wide time_get::do_get_time 0102f0a0"
import os,sys,re,itertools; S=os.environ['S']; sys.path.insert(0,S); from kp import run; from sh import shape
a='0102f0a0'; sy='_ZNK11Tg_0102f0a011do_get_timeE11Ii_0102f0a0S0_PvPiS2_'
t0=open('build/try/sg_0104e08c.cpp').read().replace('0104e08c',a).replace('typedef char E;','typedef u16 E;').replace('fn_0104beb8','fn_0102dda8').replace('(unsigned char)c','c')
t0=t0.replace('struct Tg_'+a+' { void* v; u32 r;','struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };\nextern "C" int m2w_%s(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");\n@M\nstruct Tg_%s { void* v; u32 r; void* p8[3]; void* cv;'%(a,a))
MK={'0':'static inline u16 mk(char c, void* cv) { u16 w = 0; Mb s; m2w_A(&w, &c, 1, &s, cv); return w; }','1':'static inline u16 mk(char c, void* const& cv) { u16 w = 0; Mb s; m2w_A(&w, &c, 1, &s, cv); return w; }','2':'static inline u16 mk(char c, void* cv) { u16 w; Mb s; w = 0; m2w_A(&w, &c, 1, &s, cv); return w; }'}
J=[]
i=t0.index('const {\n'); print(t0[i:])
for m,mm in MK.items():
  for cn,ct in (('E','E'),('i','int'),('c','const E')):
    for od in (0,1,2):
      t=t0.replace('@M',mm.replace('_A','_'+a)).replace('const {\n  ','const {\n  %s co = mk(\':\', cv);\n  '%ct)
      if od==0: t=t.replace("*f == ':'",'*f == co')
      if od==1: t=t.replace("*f == ':'",'co == *f')
      if od==2: t=t.replace("*f == ':'",'co == *f',1).replace("*f == ':'",'*f == co',1)
      J.append((t,m+cn+str(od)))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:12]); print(run(a,sy,J,['-O2'])[:4]); open('build/try/sg_0102f0a0.cpp','w').write(J[r[0][2]][0])
