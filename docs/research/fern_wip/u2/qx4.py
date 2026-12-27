exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
import itertools
O=[]
F={0:'(u16)0',2:'(u16)0',4:'(u16)4096',6:'(u16)4096',8:'0u',12:'1.0f',16:'2048.0f',20:'2048.0f',24:'0u',28:'1.0f',32:'2048.0f',36:'2048.0f',40:'0u',44:'1.0f',48:'(u16)0',50:'(u16)0',52:'(u16)4096',54:'(u16)4096',56:'0',60:'0xffffff00',64:'0',68:'0',72:'0',76:'0'}
S0=[28,16,12,50,54,60,76,24,0,2,4,6,8,48,52,56,64,68,72,36,32,20,40,44]
def ty(o,fz):
  v=F[o]
  if 'u16' in v: return 'u16'
  if 'f' in v and 'x' not in v: return 'float'
  if o in (8,24,40): return fz
  return 'u32'
for fz in ('float','int','u32'):
  h='struct Tt { %s };\n'%' '.join('%s m_%d;'%(ty(o,fz),o) for o in sorted(F))
  def a(o): return 't->m_%d = %s;'%(o,('0.0f' if fz=='float' and o in (8,24,40) else F[o].replace('0u','0')))
  for od in (S0,sorted(F)): O.append((h,' '.join(a(o) for o in od)))
  V3='struct Vp { u16 x, y, w, h; %s mn; float mx; float s; float o; };'%fz
A('00b82d90','Tt* t','P2Tt',O,'void',900)
A('00b82e10','Tt* t','P2Tt',O,'void',300)
O=[]
for ta in ('int','u32'):
 h='struct Bt { u32 z[4]; u32 m_16; u32 y[5]; u32 m_40; };\nstatic inline u32 al(u32 v, u32 a) { return (v + a - 1) & ~(a - 1); }\nstatic inline u32 al2(u32 v, u32 a) { return (v + a - 1) & -a; }\nstatic inline u32 al3(u32 v, u32 a) { return (a + v - 1) & -a; }\n'
 for f in ('al','al2','al3','(a + v - 1) & -a'):
  for b in ('if (!t->m_40) t->m_40 = t->m_16; u32 r = X(t->m_40, a); t->m_40 = r + n; return (void*)r;','u32 r = t->m_40; if (!r) { r = t->m_16; t->m_40 = r; } r = X(r, a); t->m_40 = r + n; return (void*)r;','if (t->m_40 == 0) t->m_40 = t->m_16; void* r = (void*)X(t->m_40, a); t->m_40 = (u32)r + n; return r;'):
   O.append((h,b.replace('X(r, a)','((a + r - 1) & -a)').replace('X(t->m_40, a)','((a + t->m_40 - 1) & -a)') if '&' in f else b.replace('X(',f+'(')))
A('00b6b5d0','Bt* t, u32 n, u32 a','P2Btjj',O,'void*',500)
