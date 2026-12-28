from il4 import *
b=open(S+'/hp/il5.cpp').read(); init('00cc5700',b)
i0='d = 0; n = 0; c = 0x80000000;'; sz=re.search(r'  void sz\(int k\) \{.*?n = k; \} \};\n',b,re.S).group(0); assert i0 in sz and 'A3* const nd = d;' in sz
cx=re.search(r'X::X\(int c, int w, int h\) \{.*?\n',b).group(0); print(cx,sz)
NI=['new (this) Ar<A3>;','((Pq*)this)->d = 0; ((Pq*)this)->n = 0; ((Pq*)this)->c = 0x80000000;','((Pq*)this)->i();']
S1=[sz.replace('A3* const nd = d;','A3* const nd = (A3*)((const Pq*)this)->d;')]
S1+=[S1[0].replace(i0,x) for x in NI]+[sz.replace(i0,x) for x in NI]
S1+=[x.replace(i0,'c = 0x80000000; n = 0; d = 0;') for x in S1]
b=b.replace('int cap() const { return c & 0x3fffffff; } };\nstruct AA','int cap() const { return c & 0x3fffffff; } void i() { d = 0; n = 0; c = 0x80000000; } };\nstruct AA')
cxs=[base%(x,y,z) for x in A for y in B[:2] for z in C]
rs='void rs(int n, int s) __asm__("fn_00c86700");'
s=cds('00cc5700',b,[('sz',sz,S1),('cx',cx,cxs),('rs',rs,RS)],secs=95,out='hp/il6'); show(s,w=150); raw(s,n=0,m=20)
