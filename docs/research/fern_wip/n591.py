import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n590 import *
Z='__SIZE_TYPE__'
J=[]
SWT='switch (n = m2w_A(&w, p, @c, &st, cv)) { case -2: case -1: return d; case 0: if (w == 0) n = sl_(p) + 1; default: *d++ = w; }'
SW['A']='switch (n = m2w_A(&w, p, c, &st, cv)) { case (@N)-2: case (@N)-1: @X case 0: if (w == 0) n = sl_(p) + 1; default: *d++ = w; }'
SW['B']='int q_ = m2w_A(&w, p, c, &st, cv); n = q_; switch (q_) { case -2: case -1: @X case 0: if (w == 0) n = sl_(p) + 1; default: *d++ = w; }'
SW['C']='n = m2w_A(&w, p, c, &st, cv); switch ((int)n) { case -2: case -1: @X case 0: if (w == 0) n = sl_(p) + 1; default: *d++ = w; }'
for sw,nt,ct,l,st in itertools.product('ABC',('int','u32',Z,'long'),('u32',Z,'int'),'01',(0,1,2)):
  t=mk(0,l,sw,'return d;').replace('@N',nt).replace('int n; E w; for',nt+' n; E w; for').replace('const char* p = s.my(); int n;','const char* p = s.my(); %s n;'%nt).replace('u32 c; Bs<char> s;',ct+' c; Bs<char> s;')
  if st==1: t=t.replace('const char* p = s.my();','const char* p = s.my() + 1;').replace('++p, --c;','--c;').replace('--c, ++p;','--c;')
  if st==2: t=t.replace('const char* p = s.my();','const char* p; --c; p = s.my(); ++p;').replace('for (++p, --c;','for (;').replace('for (--c, ++p;','for (;')
  J.append((t,sw+nt[-2:]+ct[-2:]+l+str(st)))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:16]); print(r[-1]); open(S+'/tw.cpp','w').write(J[r[0][2]][0])
