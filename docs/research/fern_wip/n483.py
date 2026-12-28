import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n481; from n481 import *
b=open(S+'/w80.cpp').read()
nd=re.search(r'struct __attribute__\(\(aligned\(8\)\)\) Nd \{.*?\};\n?.*?\} \};',b,re.S).group(0) if 0 else [l for l in b.split('\n') if 'Nd {' in l][0]
print(nd)
N={'b':nd,
 'un':nd.replace('struct __attribute__((aligned(8))) Nd { u32 w; union { u32 cnt; u16 s[2]; };','union Nd { u64 raw; struct { u32 w; union { u32 cnt; u16 s[2]; }; };'),
 'un4':nd.replace('struct __attribute__((aligned(8))) Nd { u32 w; union { u32 cnt; u16 s[2]; };','union Nd { struct { u32 w; u32 cnt; }; struct { u32 w_; u16 s[2]; };'),
 'nst':nd.replace('struct __attribute__((aligned(8))) Nd { u32 w; union { u32 cnt; u16 s[2]; };','struct Nd { union { struct { u32 w; union { u32 cnt; u16 s[2]; }; }; u64 raw; };'),
 'al':nd.replace('__attribute__((aligned(8)))',''),
 'arr':nd.replace('struct __attribute__((aligned(8))) Nd { u32 w; union { u32 cnt; u16 s[2]; };','struct Nd { u32 w; union { u32 cnt; u16 s[2]; u8 z[4]; }; u32 q[0];'),
 }
G={'c':'Nd n = *nd;','r':'Nd n; n = *nd;','s':'Nd n; *(u64*)&n = *(const u64*)nd;','v':'Nd n(*nd);'}
K=[('n',[]),('var',[]),]
J=[]
for (nn,nv),(gn,gv) in itertools.product(N.items(),G.items()):
  t=b.replace(nd,nv).replace('Nd n = *nd;',gv)
  J.append((t,nn+gn)); 
  J.append((t.replace('(n.s[0] / 65535.0f)','(n.s[z0] / 65535.0f)').replace('n.leaf()','((const Nd*)&n)->leaf()'),nn+gn+'p'))
if __name__=='__main__':
  r=run('01022dc8',SY,J,HK); print([(z[0],J[z[2]][1],z[1][:100] if z[0]>9000 else '') for z in r][:30]); open(S+'/w81.cpp','w').write(J[r[0][2]][0])
