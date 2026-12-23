from dt75 import *
if __name__=='__main__':
  a='00be0fa0'; it=[]
  src=open('build/try/sw/00be0fa0_0.cpp').read().replace('extern "C" void stub_any();\n','',1)
  for bl in range(6):
    B=['struct Eb { ~Eb() {} };\nstruct El : Eb { int k; RefArr a; };\n','struct El { int k; RefArr a; };\n','struct Eb {};\nstruct El : Eb { int k; RefArr a; };\n','struct Eb { int k; RefArr a; };\nstruct El : Eb {};\n','struct Eb { int k; RefArr a; ~Eb() {} };\nstruct El : Eb {};\n','struct Eb { int k; RefArr a; };\nstruct El { Eb b; ~El() {} };\n'][bl]
    for base in ('',' : RefBase'):
     for rel in ('--*(volatile int*)&n; return *(volatile int*)&n;','ref_dec(&n); return ref_get(&n);'):
      for fr in ('if (p->release() == 0) delete p; p = 0;','if (!p->release()) { delete p; } p = 0;'):
       T='struct Bk%s { int n; El e[2]; void operator delete(void* p) { fn_000f3500(0, p, 20); } int release() { %s } };\n'%(base,rel)
       T+='typedef volatile int __attribute__((may_alias)) vai2;\nstruct Rk { Bk* p; Rk(Bk* q) { p = q; if (p) { vai2* n = (vai2*)&p->n; ++*n; *n; } } ~Rk() { free(); } void free() { if (p) { '+fr+' } } };\n'
       it.append((f'{bl}{base}{rel[:5]}{fr[:22]}',R+B+T+src[src.index('struct RefI2'):].replace('struct Rk : ','struct Rkx : ').replace('Rk(RefBlock<2>* q)','Rkx(RefBlock<2>* q)').replace('(RefI2*)r.p->e','(RefI2*)&r.p->e').replace('RefBlock<2>* fn_00be','Bk* fn_00be')))
  r=sweep(a,it,3)
