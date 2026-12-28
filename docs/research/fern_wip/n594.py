import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n592 import *
J=[]
PRE='const char* p; --c; p = s.my(); ++p; '
CALL='m2w_A(&w, p, c, &st, cv)'
BOD={
'a':'for (; 0 < c; ) { @V E w; switch (n = @C) { case -2: case -1: return d; case 0: if (w == 0) n = sl_(p) + 1; default: *d++ = w; } @I }',
'b':'for (; 0 < c; ) { @V E w; switch (n = @C) { case -2: case -1: return d; case 0: if (w == 0) n = sl_(p) + 1; default: *d++ = w; @I } }',
'c':'for (; 0 < c; ) { @V E w; switch (n = @C) { case -2: case -1: return d; case 0: if (w == 0) n = sl_(p) + 1; } *d++ = w; @I }',
'd':'for (; 0 < c; ) { @V E w; n = @C; if (n == -2 || n == -1) return d; if (n == 0 && w == 0) n = sl_(p) + 1; *d++ = w; @I }',
'e':'for (; 0 < c; ) { @V E w; switch (n = @C) { case -2: case -1: return d; case 0: if (w == 0) n = sl_(p) + 1; default: *d++ = w; break; } @I }',
'f':'while (0 < c) { @V E w; switch (n = @C) { case -2: case -1: return d; case 0: if (w == 0) n = m = sl_(p) + 1; default: *d++ = w; } @I }',
'g':'while (0 < c) { @V E w; switch (n = m = @C) { case -2: case -1: return d; case 0: if (w == 0) n = m = sl_(p) + 1; default: *d++ = w; } @I }'}
IN={'0':'p += n; c -= n;','1':'c -= n; p += n;','2':'p += m; c -= n;','3':'p += n; c -= m;','4':'u32 k = n; p += k; c -= k;','5':'p = p + (u32)n; c = c - (u32)n;','6':'c -= (u32)n; p += (int)n;','7':'p += (u32)n; c = (int)c - (int)n;','8':'c = (int)c - (int)n; p = (const char*)((int)p + n);'}
for (bn,b_),(inn,i_),nt,ct,mt in itertools.product(BOD.items(),IN.items(),('int','u32','long',Z),('u32','int',Z),('int','u32')):
  if (bn in 'fg')!=(inn in '23') and not(bn=='a' and 0): continue
  if mt=='u32' and bn not in 'fg': continue
  v=nt+' n;'+(' %s m;'%mt if bn in 'fg' else '')
  if bn=='f': v=v; b1=b_.replace('case 0:','case 0: m = n;') 
  else: b1=b_
  l=PRE+b1.replace('@V',v).replace('@C',CALL).replace('@I',i_)+' return d;'
  t=T.replace('@D','%s c; Bs<char> s;'%ct).replace('@L','Mb st; '+l).replace('@S',sy).replace('_A','_'+a)
  J.append((t,'_'.join((bn,inn,nt[-2:],ct[-2:],mt))))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print(len(J),[x[:2] for x in r][:16]); print(r[-1]); open(S+'/tw.cpp','w').write(J[r[0][2]][0])
