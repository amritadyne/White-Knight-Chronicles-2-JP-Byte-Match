from k3 import *
print('-----')
P0='''struct K { u32 a, b, c; };
extern "C" void fn_0002b8ec(K, void*, u32);
%s
extern "C" void @(void* q, K k, T* p) throw() { p->T::~T(); fn_0002b8ec(k, q, 0); }
'''
CM='// Destroys an object and frees its block (one template of the engine\'s allocator).\n'
def Q(a,ts,**kw):
    ts=[t.replace('struct T : Z {','struct T : Z { typedef Z ZB;') for t in ts]
    for fl in (['-O2','-fno-strict-aliasing'],['-O3']): G(a,[P0%t for t in ts],fl=fl)
    KS=['struct K { u32 a, b, c; };','struct K { u32 a, b, c; K(int); K() {} };','struct K { void* a; u32 b, c; };','struct K { u32 a; void* b; u32 c; };','struct K { u32 a, b; void* c; };','struct K { void* a; void* b; u32 c; };','struct K { void* a; void* b; void* c; };','struct K { u32 a, b, c; K(const K& o) : a(o.a), b(o.b), c(o.c) {} };','struct K { int a, b, c; };','struct K { float* a; int b; char* c; };','struct K { u8 a[4]; u32 b, c; };']
    r=go(a,[W+(P0%t).replace(KS[0],k) for t in ts for k in KS],out=S+'/h_%s.cpp'%a,**kw)
    if r[0]==0: open(S+'/q3/sg_%s.cpp'%a,'w').write(CM+r[3])
    return r
t0='extern "C" long fn_01057b68(long);\nstruct T { int h; bool isOpen() const { return h > 0; } ~T() { if (isOpen()) { fn_01057b68(h); h = 0; } } };'
Q('00be792c',[t0,t0.replace('bool is','int is')]); Q('00be7b04',[t0,t0.replace('bool is','int is')])
ts=[]
for b,ex,iso,o in itertools.product(('int r = F(h); if (r < 0) fail(r); else fail(0x8002a109);','int r = F(h); if (r < 0) { fail(r); return; } fail(0x8002a109);','int r = F(h); if (r >= 0) r = 0x8002a109; fail(r);'),('st = 2; err = e;','err = e; st = 2;'),('st == 1','isOpen()'),(0,1)):
    ts.append('extern "C" { int fn_01057ae8(long); int fn_01057e68(long); }\nstruct T { int st; int h; u32 z; int err; bool isOpen() const { return st == 1; } void fail(int e) { %s } void stop() { if (%s) { %s } } ~T() { stop(); fn_01057e68(h); h = 0; } };'%(ex,iso,b.replace('F(','fn_01057ae8(') if 'return' not in b else b.replace('F(','fn_01057ae8(')))
Q('00be7824',ts,D=30)
ts=[]
for b,ex,iso,o in itertools.product(('int r = F(h); if (r < 0) fail(r); else { @; }','int r = F(h); if (r < 0) { fail(r); return; } @;'),('st = 2; err = e;','err = e; st = 2;'),('st == 1','isOpen()'),('n = 0; fail(0x8002a109)','fail(0x8002a109); n = 0','st = 2; n = 0; err = 0x8002a109')):
    ts.append('extern "C" { int fn_01057fa8(long); int fn_01057fc8(long); }\nstruct T { int st; int n; int h; u32 z[123]; int err; bool isOpen() const { return st == 1; } void fail(int e) { %s } void stop() { if (%s) { %s } } ~T() { stop(); fn_01057fc8(h); h = 0; } };'%(ex,iso,b.replace('F(','fn_01057fa8(').replace('@',o)))
Q('00be79f4',ts,D=30)
ts=['extern "C" void fn_00bc6db0(void*);\nstruct Tb { u32 a, b, c; ~Tb() { %s } };\nstruct T : Tb { ~T() { fn_00bc6db0(%s); } };'%(z,x) for z in ('a = 0; b = 0; c = 0;','c = 0; a = 0; b = 0;','a = b = c = 0;','c = b = a = 0;') for x in ('this','(void*)(u32)this')]
Q('00c245b4',ts,D=30)
ts=['extern "C" void fn_006a8444(void*);\nstruct Tb { u32 a[95]; ~Tb() __asm__("fn_0004b3a4"); };\nstruct T : Tb { u32 x, y; ~T() { %s fn_006a8444(this); } };'%z for z in ('x = 0; y = 0;','y = 0; x = 0;')]
Q('00c2cee8',ts,D=30)
Z='extern "C" void fn_000bf800(void*);\nstruct Zb { ~Zb() __asm__("fn_000bf80c"); };\nstruct Z%s { virtual void k(); virtual ~Z%s() { fn_000bf800(this); } };\n'
M='struct M%d { char c[%d]; ~M%d() __asm__("%s"); };\n'
def zz(kind):
    return ['extern "C" void fn_000bf800(void*);\nstruct Zv { virtual void k(); virtual ~Zv() __asm__("fn_000bf80c"); };\n','extern "C" void fn_000bf800(void*);\nstruct Zv { virtual void k(); ~Zv() __asm__("fn_000bf80c"); };\n'][kind]
ts=[]
for kd,e in itertools.product((0,1),(0,1)):
    s=zz(kd)+'struct Z : Zv { virtual ~Z() { fn_000bf800(this); } };\n'
    body='char p0[4888]; M1 a; M2 b; M3 c;'
    s+=M%(1,164,1,'fn_00032978')+M%(2,116,2,'fn_00bd12d0')+M%(3,16,3,'fn_00032978')
    s+='struct T : Z { %s%s };'%(body,' virtual ~T() { }' if e else '')
    ts.append(s)
Q('00bda418',ts,D=40)
ts=[]
b1=13*65536+4064; b2=9*65536-11640; b3=8*65536+464; b0=13*65536+9256
for kd,e in itertools.product((0,1),(0,1)):
    s=zz(kd)+'struct Z : Zv { virtual ~Z() { fn_000bf800(this); } };\n'
    s+=M%(1,b3-280,1,'fn_0003297c')+M%(2,b2-b3,2,'fn_0003297c')+M%(3,b1-b2,3,'fn_00032978')+M%(4,16,4,'fn_0001754c')
    s+='struct Zm : Z { char q[%d]; };\nstruct T : Z { char p0[276]; M1 a; M2 b; M3 c; Zm d; M4 f;%s };'%(b0-b1-4,' virtual ~T() { }' if e else '')
    ts.append(s)
Q('00bda1dc',ts,D=40)
