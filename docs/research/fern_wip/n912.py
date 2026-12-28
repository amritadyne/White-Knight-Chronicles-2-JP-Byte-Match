import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n911 import *
TH={'':rp(),'u':rp(('void unlock_(int n) __asm__','void unlock_(int n) throw() __asm__')),'lu':rp(('void unlock_(int n) __asm__','void unlock_(int n) throw() __asm__'),('void lock_(int n) __asm__','void lock_(int n) throw() __asm__')),'l':rp(('void lock_(int n) __asm__','void lock_(int n) throw() __asm__')),
'd':rp(('~Lk() { unlock_(0); }','~Lk() throw() { unlock_(0); }')),'dc':rp(('Fb* dec() {','Fb* dec() throw() {'),),'ic':rp(('void inc() {','void inc() throw() {')),'gf':rp(('id) __asm__("x")','')) if 0 else rp(('extern "C" const Fb* fn_00bb0b1c(const void* l, u32 id);','extern "C" const Fb* fn_00bb0b1c(const void* l, u32 id) throw();')),
'rg':rp(('extern "C" void fn_00bb0aa8(const void* f);','extern "C" void fn_00bb0aa8(const void* f) throw();'))}
if __name__=='__main__':
  J=[(base(TH[x],TH[y],RR[a]),a+x+'.'+y) for a in ('0','mp') for x in ('','u','lu','l') for y in ('','d','dc','ic','gf','rg')]
  grp(ev(J,top=2,out='w_th')); 
