exec(open('/tmp/claude-0/s/551377546439/scratchpad/pr2.py').read().split('P=iter')[0])
import re,itertools
s=rd(0x523bb0); T={'0':s}
i=s.index('static inline void rgb'); j=s.index('\n',s.index('static inline void xyz'))
R={'a':'for (int i = 0; i < 3; i++) { c[i] = @; }','b':'for (int i = 0; i < 3; i++) { c[i] = #; a++; }','c':'int i = 0; for (; i < 3; i++) { c[i] = @; }','d':'for (int i = 0; i < 3; ++i, ++a) { c[i] = #; }','e':'for (int i = 0; i < 3; i++) c[i] = $;','f':'for (int i = 0; i != 3; i++) { Value* b = a; a++; c[i] = ^; }','g':'Value* b = a; for (int i = 0; i < 3; i++) { c[i] = ~; }','h':'for (u32 i = 0; i < 3; i++) { c[i] = @; }','i':'for (int i = 0; i < 3; i++) { *(c + i) = @; }'}
def g(r,f,x):
    r=R[r]
    for k,v in {'@':'a++','#':'a','$':'a[i]','^':'b','~':'b++'}.items(): r=r.replace(k,f'{f}({v}){x}')
    return r
for u,v in itertools.product(R,R):
  for sg in ('float* c, Value* a','Value* a, float* c'):
    h=f'static inline void rgb({sg}) {{ {g(u,"fn_00041b4c"," / 255.0f")} }}\nstatic inline void xyz({sg}) {{ {g(v,"fn_00041b94","")} }}'
    t=s[:i]+h+s[j:]
    if sg[0]=='V': t=t.replace('xyz(p, a);','xyz(a, p);').replace('rgb(c, a + 3);','rgb(a + 3, c);')
    T[u+v+sg[0]]=t
fam.sv(0x523bb0,T,4)
