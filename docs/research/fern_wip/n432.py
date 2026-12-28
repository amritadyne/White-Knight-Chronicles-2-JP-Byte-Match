import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n430,re; from n430 import *
def bw(x,c,pre='#define XS_FILL\n'):
  t=ew(x,c,pre); i=t.index('struct Sx'+x); j=t.index('\n',i); t=t[:i]+t[j+1:]
  return t.replace('Sx%s s(8, 0)'%x,'Bs<char> s(8, 0)').replace('s.bg()','s.my()').replace('s.appendi','s.appendx')
s='_ZN11Fb_010264c0IcE4endwEv'
if __name__=='__main__':
  J=[(bw('_010264c0','char'),'b')]; b=J[0][0]
  J.append((b.replace('&*s.my() + s.size()','&*s.my() + s.m_n'),'sz'))
  J.append((b.replace('case 1: { u32 n','case 1: { int n').replace('0 < n && n !=','0 < (u32)n && (u32)n !='),'int'))
  J.append((b.replace('if (n == 0) s.appendx(8, 0); break; }','if (n == 0) s.appendx(8, 0); } break;'),'br'))
  r=run('010264c0',s,J,['-O2']); print([(q[0],J[q[2]][1],q[1][:900] if q[0]>9000 else '') for q in r]); open(S+'/w51.cpp','w').write(J[r[0][2]][0])
