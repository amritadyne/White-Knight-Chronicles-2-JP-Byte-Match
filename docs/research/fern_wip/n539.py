import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
S='/tmp/claude-0/s/551377546439/scratchpad'; a='01031774'; sy='_Z11fn_%sPK11Co_%sPKtS3_S3_S3_'%(a,a)
b=open(S+'/z8.cpp').read()
C=re.search(r'    if \(n1 <= n \|\| n2 <= n\) (return[^\n]*)\n([^\n]*) \}\n',b); R=C.group(1); adv=C.group(2); print(R,adv)
A={'0':C.group(0),'1':'    if (n < n1 && n < n2) {%s } else %s }\n'%(adv,R),'2':'    if (n1 <= n) %s if (n2 <= n) %s\n%s }\n'%(R,R,adv),'3':'    if (!(n < n1 && n < n2)) %s\n%s }\n'%(R,adv),'4':'    if (!(n < n1) || !(n < n2)) %s\n%s }\n'%(R,adv),'5':'    if (n2 <= n || n1 <= n) %s\n%s }\n'%(R,adv),'6':'    if (mle(n1, n) || mle(n2, n)) %s\n%s }\n'%(R,adv),'7':'    if (n1 <= n) goto e; if (n2 <= n) goto e;\n%s }\n'%(adv),'8':'    if (n1 <= n || n >= n2) %s\n%s }\n'%(R,adv)}
A['7']='    if (n1 <= n) { e: %s }\n if (n2 <= n) goto e; %s }\n'%(R,adv)
N={'0':[],'1':[('n = Tr<E>::len(f1) + 1;','n = Tr<E>::len(f1); ++n;')],'2':[('n = Tr<E>::len(f1) + 1;','u32 n_ = Tr<E>::len(f1) + 1; n = n_;')],'3':[('n = Tr<E>::len(f1) + 1;','n = 1 + Tr<E>::len(f1);')],'4':[('int a; u32 n; for','int a; for'),('n = Tr<E>::len(f1) + 1;','const u32 n = Tr<E>::len(f1) + 1;')]}
D={'0':[],'1':[('f1 += n; f2 += n; n1 -= n; n2 -= n;','n1 -= n; n2 -= n; f1 += n; f2 += n;')],'2':[('f1 += n; f2 += n; n1 -= n; n2 -= n;','f1 += n; n1 -= n; f2 += n; n2 -= n;')]}
J=[]
for (an,x),(nn,ns),(dn,ds) in itertools.product(A.items(),N.items(),D.items()):
  t=b.replace(C.group(0),x).replace('static inline int cr(','static inline bool mle(const u32& p, const u32& q) { return p <= q; }\nstatic inline int cr(',1)
  for p,q in ns+ds: t=t.replace(p,q)
  J.append((t,an+nn+dn))
r=run(a,sy,J,['-O2']); print([(z[0],z[1][:300] if z[0]>9000 else J[z[2]][1]) for z in r][:14]); open(S+'/z9.cpp','w').write(J[r[0][2]][0])
