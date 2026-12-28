"""random search over which string members are always_inline, the destructor form and dead-code padding.
aisr.py NAME SECS PROCS: NAME.py in $S gives a, sy, VAR (list of (src with the header inlined, note)); writes $S/ais_ADDR.cpp on a better shape"""
import os,sys,re,random,time,importlib; S=os.environ['S']; sys.path.insert(0,S)
from sh import shape; import mkpad
AI='__attribute__((always_inline)) '
def cands(t):
  i0=t.index('template <class E> struct Al'); i1=t.index('typedef Bs<u16> Ws;')
  o=[]
  for m in re.finditer(r'^  (?!static \w+\*? ?tidy)[^\n]*\) *(const )?\{',t[i0:i1],re.M):
    l=m.group(0)
    if '__asm__' in l or 'always_inline' in l or l.startswith('   '): continue
    o.append(l)
  return sorted(set(o))
def app(t,ks,dt,n):
  for k in ks: t=t.replace('\n'+k,'\n  '+AI+k[2:])
  if dt: t=re.sub(r'  ~Bs\(\) \{[^\n]*\}','  '+(AI if dt in 'ik' else '')+('~Bs() { u32 k_ = m_r; k_++; tidy(true); }' if dt in 'kx' else '~Bs() { tidy(true); }'),t)
  if n:
    j=t.index('struct Oi_'); t=t[:j]+mkpad.pad(0,0)+'static inline '+AI+'void pad_(u32 x) { %s }\n'%mkpad.stm(n)+t[j:]
    k=t.rindex('const {\n'); t=t[:k]+'const {\n  pad_((u32)io);\n'+t[k+8:]
  return t
if __name__=='__main__':
  M=importlib.import_module(sys.argv[1]); a,sy=M.a,M.sy; T0=time.time(); SECS=float(sys.argv[2]); R=random.Random(int(sys.argv[3]))
  C=[cands(v[0]) for v in M.VAR]; pop=[(9999,(R.randrange(len(M.VAR)),(),"",0))]+[(9000,(v,tuple(k for k in C[v] if re.search(r"assignz\(|assigni\(|Bspop=[(9999,(R.randrange(len(M.VAR)),(),'',0))] erase\(|Bs\(const E\* q, u32 n",k)),"j",585)) for v in range(len(M.VAR))][:20]
  seen=set(); best=9999
  while time.time()-T0<SECS and best>0:
    B=[]
    while len(B)<32:
      if R.random()<.25: v,ks,dt,n=R.randrange(len(M.VAR)),(),R.choice(['','i','j','x','x','k']),R.choice([0,600,640,680])
      else: v,ks,dt,n=R.choice(pop)[1]
      ks=set(ks)
      for _ in range(R.choice([0,1,1,2,4,8])): ks^={R.choice(C[v])}
      r=R.random()
      if r<.3: n=R.choice([0,0,R.randrange(500,760),max(0,n+R.randrange(-40,41))])
      elif r<.6: n=max(0,n+R.randrange(-12,13))
      if R.random()<.15: dt=R.choice(['','i','j','x','x','k'])
      if R.random()<.1: v=R.randrange(len(M.VAR))
      ks=tuple(sorted(k for k in ks if k in C[v])); g=(v,ks,dt,n)
      if g in seen: 
        n+=R.randrange(1,20); g=(v,ks,dt,n)
      seen.add(g); B.append(g)
    J=[(app(M.VAR[g[0]][0],*g[1:]),str(i)) for i,g in enumerate(B)]
    for d,nn,i in shape(a,sy,J,M.flags):
      if d<9000: pop.append((d,B[i]))
      if d<best:
        best=d; open(S+'/ais_%s_%s.cpp'%(a,sys.argv[3]),'w').write(J[i][0]); print(int(time.time()-T0),d,M.VAR[B[i][0]][1],B[i][2:],len(B[i][1]),flush=True)
    pop=sorted(pop,key=lambda x:x[0])[:24]
  print('done',best,len(seen))
