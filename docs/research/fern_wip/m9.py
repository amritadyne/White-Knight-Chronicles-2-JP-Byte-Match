from k3 import *
print('-----')
fs=[]
E=['r = 15; n = 0; my()[0] = 0;','r = 15; my()[n = 0] = 0;','r = 15; u.b[0] = 0; n = 0;','r = 15; eos(0);','r = 15; eos(0u); ','r = 15; char z = 0; my()[n = 0] = z;']
F_=['if (16 <= r) operator delete(u.p);','if (r > 15) operator delete(u.p);','if (16 <= r) { char* p = u.p; operator delete(p); }','if (16 <= r) al.de(u.p, r + 1);','if (16 <= r) { char* p = u.p; al.de(p, r + 1); }']
for t,e,f in itertools.product((0,1,2,3),E,F_):
    body='%s %s'%(f,e)
    d={0:'~St() { %s }'%body,1:'void tidy() { %s } ~St() { tidy(); }'%body,2:'void tidy(bool b, u32 k) { if (!b) ; else %s %s } ~St() { tidy(true, 0); }'%(f,e.replace('(0)','(k)')),3:'~St() { %s } '%body}[t]
    dc='~T();' if t!=3 else ''
    fs.append('void operator delete(void* p) throw() __asm__("fn_01056574");\nstruct Al { char c; void de(char* p, u32) { operator delete(p); } };\nstruct St { Al al; union { char b[16]; char* p; } u; u32 n, r; char* my() { return 16 <= r ? u.p : u.b; } void eos(u32 k) { my()[n = k] = char(); } %s };\nstruct T { St a, b, c, d, e, f; char p[152]; St g, h; %s };\n%s'%(d,dc,'T::~T() { }\n' if dc else 'void @(T* t) { t->~T(); }\n'))
for ex in ([],['-fno-exceptions']):
  G('00c16388',[x.replace('T::~T() { }','T::~T() { }') for x in fs if '@' in x],fl=['-O2']+ex)
  r=go('00c16388',[W+x for x in fs if '@' not in x],fl=['-O2']+ex,D=30,sym='_ZN1TD1Ev',out=S+'/h_00c16388.cpp')
