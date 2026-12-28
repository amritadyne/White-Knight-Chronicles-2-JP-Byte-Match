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
ts=['extern "C" void fn_00bc6db0(void*);\nstruct Tb { u32 a, b, c; ~Tb() { a = 0; b = 0; c = 0; } };\nstruct T : Tb { ~T() { fn_00bc6db0(this); } };']
Q('00c245b4',ts,D=10)
ts=[]
for st,h,e,iso in itertools.product(('int','u32','enum E','void*','bool','u8'),('int','long','u32'),('int','u32','enum E'),('isOpen()','st == 1')):
    x='extern "C" { int fn_01057ae8(long); int fn_01057e68(long); }\nenum E { E0, E1, E2, E3 = 0x7fffffff, E4 = -1 };\nstruct T { %s st; %s h; u32 z; %s err; bool isOpen() const { return st == @1; } void fail(int e) { st = @2; err = (%s)e; } void stop() { if (%s) { int r = fn_01057ae8(h); if (r < 0) fail(r); else fail(0x8002a109); } } ~T() { stop(); fn_01057e68(h); h = 0; } };'%(st,h.replace('long','int'),e,e,iso.replace('== 1','== @1'))
    c={'enum E':('E1','E2'),'void*':('(void*)1','(void*)2'),'bool':('1','2')}.get(st,('1','2'))
    ts.append(x.replace('@1',c[0]).replace('@2',c[1]))
Q('00be7824',ts,D=14)
Q('00be79f4',[t.replace('fn_01057ae8','fn_01057fa8').replace('fn_01057e68','fn_01057fc8').replace(' st; ',' st; int n; ',1).replace('u32 z; ','u32 z[123]; ').replace('else fail(0x8002a109);','else { n = 0; fail(0x8002a109); }') for t in ts],D=14)
ts=['extern "C" void fn_006a8444(void*);\nstruct Tb { u32 a[95]; ~Tb() __asm__("fn_0004b3a4"); };\nstruct T : Tb { %s x; %s y; ~T() { %s fn_006a8444(this); } };'%(t1,t2,z) for z in ('x = 0; y = 0;','y = 0; x = 0;') for t1 in ('u32','void*','float*') for t2 in ('u32','void*','float*')]
Q('00c2cee8',ts,D=20)
M='struct M%d { char c[%d]; ~M%d() __asm__("%s"); };\n'
Z='extern "C" void fn_000bf800(void*);\nextern void* g_vt[];\nstruct Zv { void** vt; ~Zv() __asm__("fn_000bf80c"); };\nstruct Z : Zv { ~Z() { vt = g_vt; fn_000bf800(this); } };\n'
s=M%(1,164,1,'fn_00032978')+M%(2,116,2,'fn_00bd12d0')+M%(3,16,3,'fn_00032978')
Q('00bda418',[Z+s+'struct T : Z { char p0[4888]; M1 a; M2 b; M3 c; };',Z+s+'struct T { Z z; char p0[4888]; M1 a; M2 b; M3 c; };',Z.replace('vt = g_vt;','*(void***)this = g_vt;')+s+'struct T : Z { char p0[4888]; M1 a; M2 b; M3 c; };'],D=20)
b1=13*65536+4064; b2=9*65536-11640; b3=8*65536+464; b0=13*65536+9256
s=M%(1,b3-280,1,'fn_0003297c')+M%(2,b2-b3,2,'fn_0003297c')+M%(3,b1-b2,3,'fn_00032978')+M%(4,16,4,'fn_0001754c')+'struct Zm : Z { char q[%d]; };\n'%(b0-b1-4)
Q('00bda1dc',[Z+s+'struct T : Z { char p0[276]; M1 a; M2 b; M3 c; Zm d; M4 f; };'],D=40)
