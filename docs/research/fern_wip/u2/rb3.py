s=open(__import__('os').environ['S']+'/u2/rb2.py').read(); i=s.index('V=[]\nfor cx'); j=s.index("hb=open"); exec(s[:i]+s[j:s.index("V=[]; random.seed(3)")])
random.seed(7); best=None; cur=[([0,8,48,10,56,28,16,20,36,12,30])]; pool=[]
SV=['u32 m_12, m_16, m_20; u32 m_24; u16 m_28, m_30; u32 m_32, m_36;','int m_12, m_16, m_20; u32 m_24; u16 m_28, m_30; u32 m_32; int m_36;','void* m_12; u32 m_16, m_20; u32 m_24; u16 m_28, m_30; u32 m_32; void* m_36;','u32 m_12; u32 m_16, m_20; u32 m_24; s16 m_28, m_30; u32 m_32; u32 m_36;','u32 m_12; u32 m_16, m_20; u32 m_24; struct { u16 m_28, m_30; }; u32 m_32; u32 m_36;']
def mk(o,sv):
  hh=re.sub(r'u32 m_12, m_16, m_20;.*?m_36;',lambda m:SV[sv],H); x=' '.join(A[k] for k in o)
  if sv==2: x=x.replace('m_12 = 0','m_12 = (void*)0').replace('m_36 = 0','m_36 = (void*)0')
  return hh+x+' }\n// as ._Z1fP2Jbjj 00b3290c\n'
cur=[(99,cur[0],0)]; seen=set()
import time; t0=time.time()
while time.time()-t0<85 and cur[0][0]>0:
  C=[]
  for z in range(160):
    _,o,sv=random.choice(cur); o=o[:]
    for q in range(random.randint(1,3)):
      x=o.pop(random.randrange(11)); o.insert(random.randrange(11),x)
    if random.random()<.25: sv=random.randrange(5)
    k=(tuple(o),sv)
    if k in seen: continue
    seen.add(k); C.append((o,sv))
  r,D=bat.score('00b3290c',[mk(*c) for c in C],fl=['-O2'])
  cur=sorted(cur+[(x,o,sv) for x,(o,sv) in zip(r,C)],key=lambda x:x[0])[:12]
print(cur[:3]); V=[mk(cur[0][1],cur[0][2])]; go('00b3290c',V)
