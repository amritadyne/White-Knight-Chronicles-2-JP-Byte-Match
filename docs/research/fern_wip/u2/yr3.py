from alt import *
import itertools
s=src('00acc3c0'); V=[];N=[]
i=s.index('\nint f(')
def mk(sig,body,ext='void*, Fd*, void*, void*, void*',ct=None):
  t=s[:i].replace('void*, Fd*, void*, void*, void*',ext)
  if ct: t=re.sub(r'Op\(\) \{.*?\} \};',lambda m:ct+' };',t)
  V.append(t+'\nint f(%s) { %s }\n// as ._Z1fPvP2FdS_S_S_S_ 00acc3c0\n'%(sig,body))
B='Op o; o.m_8 = (u32)d; o.m_16.st(g_0153d210_); o.m_0 = 8; o.m_12 = stub_00aceee0((u32)d); %s'
SG='void* p, Fd* f, void* b, void* c, void* d, void* e'
C1='Op() { __builtin_memset(this, 0, 80); m_8 = 0; m_80 = 0; m_84 = 0; m_12 = stub_00aceee0(0); }'
for t in ('o.m_80 = e; Op* s = f->m_36; f->m_36 = &o; fn_00acc2d0(p, f, b, c, d); f->m_36 = s; return o.m_4;','Op* s = f->m_36; o.m_80 = e; f->m_36 = &o; fn_00acc2d0(p, f, b, c, (void*)o.m_8); f->m_36 = s; return o.m_4;'):
  mk(SG,B%t); mk(SG,B.replace('(u32)d);','o.m_8);')%t); mk(SG.replace('void* d','u32 d'),(B%t).replace('c, d)','c, (void*)d)'))
  mk(SG.replace('void* d','u32 d'),(B%t).replace('c, d)','c, d)'),'void*, Fd*, void*, void*, u32')
  mk(SG.replace('void* d','s64 d'),(B%t).replace('c, d)','c, d)').replace('(u32)d);','d);'),'void*, Fd*, void*, void*, s64')
  mk(SG,'Op o; u32 k = (u32)d; o.m_8 = k; o.m_16.st(g_0153d210_); o.m_0 = 8; o.m_12 = stub_00aceee0(k); '+t.replace('c, d)','c, (void*)k)'))
  mk(SG,'Op o; o.sk(8, (u32)d); '+t,ct=C1+' void sk(int k, u32 n) { m_0 = k; m_8 = n; m_16.st(g_0153d210_); m_12 = stub_00aceee0(n); }')
  mk(SG,'Op o(8, (u32)d, g_0153d210_); '+t,ct='Op(int k, u32 n, const At& a) { __builtin_memset(this, 0, 80); m_80 = 0; m_84 = 0; m_8 = 0; m_12 = stub_00aceee0(0); m_8 = n; m_0 = k; m_16.st(a); m_12 = stub_00aceee0(n); }')
  mk(SG,'Op o; o.m_12 = stub_00aceee0(0); '+B[6:]%t,ct='Op() { m_80 = 0; m_84 = 0; __builtin_memset(this, 0, 80); m_8 = 0; }')
V=[v.replace('struct Op {','extern At g_0153d210_; struct Op {',1).replace('extern At g_0153d210_; ','extern "C" { extern At g_0153d210_; } ',1) for v in V]
run('00acc3c0',V,1100)
