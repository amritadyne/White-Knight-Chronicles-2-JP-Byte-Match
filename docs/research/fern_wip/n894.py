import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from kp import run
AP='01040308'; YK='_ZNK11Np_010403084fputE11Oi_01040308R3IostPKcjjjj'
b=open(S+'/near_01040308_002.cpp').read()
m=re.search(r'pad_\(u32 x\) \{([^}]*)\}',b); print(m.group(1))
def padn(k): return ' '.join(['P8_']*(k//8)+['P1_']*(k%8))
N=len(re.findall('P1_',m.group(1)))+8*len(re.findall('P8_',m.group(1)))
def mk(base,k): # base pad size and dn_ pad size
  t=b.replace(m.group(0),'pad_(u32 x) {'+padn(base)+'}'); i=t.index('static inline __attribute__((always_inline)) void pad_')
  return t[:i]+'static inline __attribute__((always_inline)) void dn_(u32 x) { %s }\n'%padn(k)+t[i:]
L=b.split('\n'); f=[k for k,l in enumerate(L) if '::fput(' in l and l.endswith('{')][0]; e=[k for k,l in enumerate(L) if k>f and l=='}'][0]
pos=[k for k in range(f+2,e) if L[k-1].rstrip().endswith((';','{','}')) and 'pad_' not in L[k] and not L[k].strip().startswith('else')]
if __name__=='__main__':
  J=[]
  for k in (1,2,3,5):
    for p in pos:
      for a in ('n','be'):
        t=mk(N-k,k).split('\n'); d=len(t)-len(L); t.insert(p+d,'    dn_(%s);'%a); J.append(('\n'.join(t),'%d,%d,%s'%(k,p-f,a)))
  print(len(J)); r=run(AP,YK,J[:340],['-O2']); print([x[:2] for x in r][:12])
  if r[0][0]<2: open(S+'/w_n4.cpp','w').write(J[r[0][2]][0])
