from alt import *
s=open(S+'/rtok/near_00a65ee8.cpp').read() if os.path.exists(S+'/rtok/near_00a65ee8.cpp') else src('00a65ee8')
E=['(void**)((u32)&p & ~15)','(void**)((u32)&p & 0xfffffff0)','(void**)((u64)&p & ~15)','(void**)((u32)&p & ~15u)','(void**)((u32)&p / 16 * 16)']
V=[]
for d in ('void* p;','void* p __attribute__((aligned(16)));'):
  for e in E:
    V.append(s.replace('void* p __attribute__((aligned(16)));',d).replace('stub_00a3fdbc(&p','stub_00a3fdbc('+e))
V.append(s.replace('void* p __attribute__((aligned(16))); stub_00a3fdbc(&p, 16); Rs* r = (Rs*)p;','int k = 1; void* p[k]; stub_00a3fdbc(p, 16); Rs* r = (Rs*)p[0];'))
V.append(s.replace('void* p __attribute__((aligned(16))); stub_00a3fdbc(&p, 16); Rs* r = (Rs*)p;','void** p = (void**)__builtin_alloca(4); stub_00a3fdbc(p, 16); Rs* r = (Rs*)*p;'))
run('00a65ee8',V,900)
s=src('00a61ba4'); V=[]
for d in ('void* x;',):
  for e in ('(void**)((u32)&x & ~15)',): V.append(re.sub(r'void\* x[^;]*;',d,s).replace('stub_00a40024(&x','stub_00a40024('+e))
run('00a61ba4',V,1100)
