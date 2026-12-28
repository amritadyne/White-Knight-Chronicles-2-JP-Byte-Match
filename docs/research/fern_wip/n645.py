import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n640,aisr,n632,n633; from n633 import *
DTX='  ~Bs() { u32 k_ = m_r; k_++; tidy(true); }'
JD=n640.JD; D=dict((n,x) for x,n in JD)
JJ=[(aisr.app(D[v].replace('  ~Bs() { tidy(true); }',DTX),(),'',n),v+'_%d'%n) for v in D if v[0]=='j' for n in (638,642,646)]
sy2=n640.sy
if __name__=='__main__':
  r=run('01042770',sy2,JJ,['-O2']); print(r[:4]); open(S+'/mp_01042770.cpp','w').write(JJ[r[0][2]][0])
  J=[]
  for ks in ('','z','za','zae','zaepcn'):
    n632.DT={'0':ai(H2.replace(TD,DTX),ks)}
    for l in 'bh':
      t,sy=mb(l,'u32','0')
      for n in range(560,860,12): J.append((aisr.app(t,(),'',n),'_'.join((ks,l,str(n)))))
  r=shape('01055770',sy,J,['-O2']); print(len(J),[x[:2] for x in r][:14]); open(S+'/mp_01055770.cpp','w').write(J[r[0][2]][0])
