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

if __name__=='__main__':
    h=open(S+'/q3/sg_00be7824.cpp').read(); b=h[h.index('extern "C" { int fn_'):h.index('extern "C" void fn_00be7824')]
    ts=[]
    b=b.replace('fn_01057ae8','fn_01057fa8').replace('fn_01057e68','fn_01057fc8').replace(' st; ',' st; int n; ',1).replace('u32 z; ','u32 z[123]; ')
    import re
    f=re.search(r'void fail\((.*?)\) \{ (.*?) \}',b); print(f[0])
    a1,a2=f[2].split(';')[0]+';',f[2].split(';')[1]+';'
    for alt in ('else { %s n = 0; err = 0x8002a109; }'%a1,'else timeout(); } void timeout() { %s n = 0; err = 0x8002a109;'%a1,'else fail(0x8002a109, 0);'):
        t=b.replace('else fail(0x8002a109);',alt)
        if ', 0)' in alt: t=t.replace('void fail(','void fail(int e, int m) { %s n = m; err = e; } void fail('%a1)
        ts.append(t)
    Q('00be79f4',ts,D=14)
    ts=[]
    for d,z in itertools.product(('u32 x, y;','union { u32 x; void* x_; }; union { u32 y; void* y_; };','volatile u32 x, y;','struct { u32 x, y; } __attribute__((packed));','u32 x_[2];','struct P { union { u32 u; void* p; }; } x_, y_;'),('x = 0; y = 0;','y = 0; x = 0;','x_ = 0; y_ = 0;','y_ = 0; x_ = 0;','x_[0] = 0; x_[1] = 0;','*(char**)&x = 0; *(u32*)(char*)&y = 0;','x_.u = 0; y_.u = 0;','x_.p = 0; y_.p = 0;','for (int i = 0; i < 2; i++) x_[i] = 0;')):
        for b in ('u32 a[95];','char a[380];'):
            ts.append('extern "C" void fn_006a8444(void*);\nstruct Tb { %s ~Tb() __asm__("fn_0004b3a4"); };\nstruct T : Tb { %s ~T() { %s fn_006a8444(this); } };'%(b,d,z)); ts.append(ts[-1].replace('struct Tb { %s ~Tb() __asm__("fn_0004b3a4"); };\nstruct T : Tb {'%b,'struct Tb { ~Tb() __asm__("fn_0004b3a4"); };\nstruct T : Tb { %s'%b))
    Q('00c2cee8',ts,D=20)
