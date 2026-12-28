from jd6 import *
import random,time
t=open(S+'/hp/jd9.cpp').read(); init('00df32f0',t)
B0='m_164 = 0xffff; m_528 = 0; m_152 = 1.0f; m_208 = -1; m_205 = 0; m_156 = 0; m_200 = 0; m_220 = 0; m_148 = 0; m_160 = 0;'
st0=(B0+' m_528 = 0;')[:-1].split('; ')
random.seed(int(sys.argv[1])); E=time.time()+105
F=['m_528','m_200','m_220','m_148','m_160','m_156','m_205','m_208','m_164','m_152']
def V(f):
  if f=='m_152': return random.choice(['0.5f','0.4f','0.0f'])
  if f in('m_205','m_208','m_164'): return random.choice(['0','1','2','3','4','5','0xff','(u8)(u32)s','(u32)this','(u32)s'])
  return '(__typeof__(%s))%s'%(f,random.choice(['(u32)s','(u32)s','this','1','3','&m_224','&m_168','&m_512','&m_212','0','0x8000','(u32)&s','0x80000000','m_16','&m_16']))
import io,contextlib
B=[(2,8,st0,())]; seen=set(); best=(9,99); n=0
while time.time()<E:
  J=[];Q=[]
  for _ in range(48):
    b=random.choice(B[:12]); q=b[2][:]; ex=list(b[3])
    if ex and random.random()<.4: x=ex.pop(random.randrange(len(ex))); q.remove(x)
    if len(ex)<3:
      f=random.choice(F); x='%s = %s'%(f,V(f)); ex.append(x); i=min(k for k,y in enumerate(q) if y.startswith(f+' =')); q.insert(random.randint(0,max(k for k,y in enumerate(q) if y.startswith(f+' ='))),x)
    k='; '.join(q)
    if k in seen: continue
    seen.add(k); J.append((t.replace(B0,k+';'),len(Q))); Q.append((q,tuple(ex)))
  with contextlib.redirect_stdout(io.StringIO()): R=ev(J,out='hp/jdl%s'%sys.argv[1])
  n+=len(J)
  for r in R: B.append((r[0],r[1])+Q[r[2]])
  B.sort(key=lambda x:(x[1],x[0],len(x[3])))
  B=B[:60]
  if (B[0][1],B[0][0])<best: best=(B[0][1],B[0][0]); print(best,B[0][3],n,flush=True); open(S+'/hp/jdL%s.cpp'%sys.argv[1],'w').write(t.replace(B0,'; '.join(B[0][2])+';'))
  if best[0]==0: break
print(n)
