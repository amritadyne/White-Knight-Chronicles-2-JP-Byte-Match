import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n591 import *
J=[]
INC={'0':'p += n, c -= n','1':'c -= n, p += n','2':'p += (u32)n, c -= n','3':'c -= n, p = &p[n]','4':'p = (const char*)((u32)p + n), c -= n','5':'p += (long)n, c -= (u32)n','6':'p += (int)n, c -= n'}
CS={'0':'if (w == 0) n = sl_(p) + 1;','1':'if (w == 0) n = (int)sl_(p) + 1;','2':'if (w == 0) { u32 z = sl_(p) + 1; n = z; }'}
for sw,nt,ct,(inn,ic),(csn,cs) in itertools.product('AB0',('int','u32',Z,'long'),('u32',Z,'int','long'),INC.items(),CS.items()):
  t=mk(0,'0',sw,'return d;').replace('@N',nt).replace('int n; E w; for',nt+' n; E w; for').replace('u32 c; Bs<char> s;',ct+' c; Bs<char> s;')
  t=t.replace('const char* p = s.my();','const char* p; --c; p = s.my(); ++p;').replace('for (++p, --c;','for (;').replace('p += n, c -= n)',ic+')').replace('if (w == 0) n = sl_(p) + 1;',cs)
  J.append((t,'_'.join((sw,nt[-2:],ct[-2:],inn,csn))))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print(len(J),[x[:2] for x in r][:16]); print(r[-1]); open(S+'/tw.cpp','w').write(J[r[0][2]][0])
