import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n481; from n481 import *
b=open(S+'/w80.cpp').read()
nd=[l for l in b.split('\n') if 'Nd {' in l][0]
rest=nd[nd.index('bool leaf()') if 'bool leaf()' in nd else nd.index('};')+2:]
i=b.index(nd); j=b.index('struct Pr {'); old=b[i:j]; k=old.index('extern const'); ext=old[k:]; 
meth='bool leaf() const { return (int)W >= 0; } bool empty() const { return W == 0x7fffffff; } int axis() const { return W & 3; } u32 off() const { return W & 0x7ffffffc; } '
def spf(sx): return 'float sp(int k, int a, const V4& e, const V4& o) const { return o(a) + e(a) * (%s / 65535.0f); } '%sx
N={}
N['cast1']='struct __attribute__((aligned(8))) Nd { u32 w; u16 s[2]; u32 C() const { return *(const u32*)&s[0]; } '+meth.replace('W','w')+spf('s[k]')+'};\n'
N['cast2']='struct __attribute__((aligned(8))) Nd { u32 w; u32 c; const u16* s_() const { return (const u16*)&c; } u32 C() const { return c; } '+meth.replace('W','w')+spf('s_()[k]')+'};\n'
N['raw']='struct Nd { u64 raw; const u32* p() const { return (const u32*)&raw; } u32 C() const { return p()[1]; } '+meth.replace('W','p()[0]')+spf('((const u16*)&raw)[k + 2]')+'};\n'
N['raw4']='struct Nd { u32 z[2]; u32 C() const { return z[1]; } '+meth.replace('W','z[0]')+spf('((const u16*)z)[k + 2]')+'};\n'
N['raw8']='struct Nd { u8 z[8]; u32 C() const { return *(u32*)(z + 4); } '+meth.replace('W','*(const u32*)z')+spf('((const u16*)z)[k + 2]')+'};\n'
N['bf']='struct __attribute__((aligned(8))) Nd { u32 w; struct { u16 a, b; } s; u32 C() const { return *(const u32*)&s; } '+meth.replace('W','w')+spf('(k ? s.b : s.a)')+'};\n'
G={'c':'Nd n = *nd;','r':'Nd n; n = *nd;'}
J=[]
for (nn,nv),(gn,gv) in itertools.product(N.items(),G.items()):
  t=b.replace(old,nv+ext).replace('Nd n = *nd;',gv).replace('n.cnt','n.C()').replace('n.w','n.W()').replace('struct Nd {','struct Nd {')
  w={'raw':'p()[0]','raw4':'z[0]','raw8':'*(const u32*)z'}.get(nn,'w')
  t=t.replace(' u32 C() const',' u32 W() const { return %s; } u32 C() const'%w)
  J.append((t,nn+gn))
if __name__=='__main__':
  r=run('01022dc8',SY,J,HK); print([(z[0],J[z[2]][1],z[1][:300] if z[0]>9000 else '') for z in r][:30]); open(S+'/w81.cpp','w').write(J[r[0][2]][0])
