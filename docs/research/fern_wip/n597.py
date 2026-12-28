import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n594 import *
J=[]
B2={
'a':'case 0: if (w == 0) n = sl_(p) + 1; default: m = n; *d++ = w; } @I',
'b':'case 0: if (w == 0) n = sl_(p) + 1; default: *d++ = w; m = n; } @I',
'c':'case 0: m = n; if (w == 0) n = m = sl_(p) + 1; *d++ = w; break; default: m = n; *d++ = w; } @I',
'd':'case 0: m = n; if (w == 0) n = m = sl_(p) + 1; goto o_; default: m = n; o_: *d++ = w; } @I',
'e':'default: m = n; if (0) case 0: { m = n; if (w == 0) n = m = sl_(p) + 1; } *d++ = w; } @I',
'f':'case 0: m = 0; if (w == 0) n = m = sl_(p) + 1; goto o_; default: m = n; o_: *d++ = w; } @I',
'g':'default: m = n; o_: *d++ = w; break; case 0: m = n; if (w == 0) n = m = sl_(p) + 1; goto o_; } @I',
'h':'case 0: if (w == 0) { m = sl_(p) + 1; n = m; } else m = n; goto o_; default: m = n; o_: *d++ = w; } @I'}
for (bn,b_),i_,nt,ct,mt,h in itertools.product(B2.items(),('p += m; c -= n;','p += n; c -= m;','c -= n; p += m;','c -= m; p += n;'),('long',Z,'int'),('u32',Z),('int','u32','long',Z),(0,1)):
  l=PRE+'while (0 < c) { @V E w; switch (n = @C) { case -2: case -1: return d; '.replace('@V',nt+' n; '+mt+' m;' if h==0 else mt+' m; '+nt+' n;').replace('@C',CALL)+b_.replace('@I',i_)+' } return d;'
  t=T.replace('@D','%s c; Bs<char> s;'%ct).replace('@L','Mb st; '+l).replace('@S',sy).replace('_A','_'+a)
  J.append((t,'_'.join((bn,i_,nt[-2:],ct[-2:],mt,str(h)))))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print(len(J),[x[:2] for x in r][:10]); print(r[-1]); open(S+'/tw.cpp','w').write(J[r[0][2]][0])
  print(run(a,sy,[J[x[2]] for x in r[:60]],['-O2'])[:3])
