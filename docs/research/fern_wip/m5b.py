from k3 import *
print('-----')
KS=['struct K { void* a; u32 b, c; };','struct K { void* a; void* b; u32 c; };','struct K { void* a; void* b; void* c; };','struct K { u32 a, b, c; };']
P0='''@K
extern "C" void fn_0002b8ec(K, void*, u32);
%s
extern "C" void @(void* q, K k, T* p) throw() { p->~T(); fn_0002b8ec(k, q, 0); }
'''
CM='// Destroys an object and frees its block (one template of the engine\'s allocator).\n'
def Q(a,ts,**kw):
    r=go(a,[W+(P0%t).replace('@K',k) for t in ts for k in KS],out=S+'/h_%s.cpp'%a,**kw)
    if r[0]==0: open(S+'/q3/sg_%s.cpp'%a,'w').write(CM+r[3])
    return r

