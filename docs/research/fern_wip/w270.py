import re,os,sys
from gg import *
x=g('00d15af8'); print("DBG",x[:0],file=sys.stderr)
x=re.sub(r'extern "C" void \w+_00d156d8\(Rs\*, void\*\)( __attribute__\(\(visibility\("hidden"\)\)\))?;','extern "C" { static void __attribute__((noinline)) stub_00d156d8(void* a, void* b) { __asm__ volatile ("" : : "r"(a), "r"(b)); } }',x).replace('fn_00d156d8(','stub_00d156d8(')
print(x)
x=g('00d522b0')
i=x.index("if (s.st != 16)"); j=x.index("}',",i)
m=re.match(r"if \(s\.st != 16\) \{ (.*) \} else \{ (.*) \} $",x[i:j])
x=x[:i]+"@{iv} "+x[j:]
I,E=m.group(1),m.group(2)
print(x[:-1]+",iv=%r)"%['if (s.st == 16) { '+E+' } '+I,'if (s.st == 16) { '+E+' } else { '+I+' }','if (s.st == 16) return fn_00d45638((*m_8 = b, m_8), s.v, s.n, 0, 0); '+I])
x=g('00ddbfe8').replace('struct Ms { u32 z[4]; Ct m_16; };','struct S0 { virtual void s0(); u32 z[3]; }; struct Ms : S0, Ct { };').replace('m_32->m_16, m_36[i]','*m_32, m_36[i]').replace('const Ct& k = m_32->m_16; const Sh* s = k.cs(m_36[i], bf);','const Sh* s = m_32->cs(m_36[i], bf);')
print(x)
x=g('00cca938').replace('; ~X() { for',"; ~X(); static void operator delete(void* p) { tls_m->rel((ND*)p, 5, 28); } };\\nX::~X() { for").replace(" static void operator delete(void* p) { tls_m->rel((ND*)p, 5, 28); } };\\nvoid zz(X* x) { x->~X(); }',cl","',cl")
print(x)
