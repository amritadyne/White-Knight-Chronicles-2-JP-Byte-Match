import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n592 import *
J=[]
for sw,nt,ct,(inn,ic),(csn,cs),nz,ct2 in itertools.product('AB0',('int','u32'),('u32','int'),INC.items(),CS.items(),(0,1),('','int k','u32 k')):
  if ct=='u32' and ct2=='': continue
  t=mk(0,'0',sw,'return d;').replace('@N',nt).replace('int n; E w; for',nt+' n; E w; for').replace('u32 c; Bs<char> s;',ct+' c; Bs<char> s;')
  t=t.replace('const char* p = s.my();','const char* p; --c; p = s.my(); ++p;').replace('for (++p, --c;','for (;').replace('p += n, c -= n)',ic+')').replace('if (w == 0) n = sl_(p) + 1;',cs)
  if nz: t=t.replace('for (; 0 < c;','for (; c != 0;')
  if ct2:
    i=t.index('const char* p; --c;'); u=t[i:].replace('--c;',ct2+' = c - 1;',1); u=re.sub(r'\bc\b','k',u); u=u.replace('= k - 1;','= c - 1;'); t=t[:i]+u
  J.append((t,'_'.join((sw,nt[-2:],ct[-2:],inn,csn,str(nz),ct2[:1]))))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print(len(J),[x[:2] for x in r][:16]); print(r[-1]); open(S+'/tw.cpp','w').write(J[r[0][2]][0])
