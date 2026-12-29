exec(open('/tmp/claude-0/rh.py').read())
i=RH.index('struct Rc0 {'); j=RH.index('struct OV {')
RH='#include "wkc2_ref.h"\n'+open('/tmp/claude-0/r38.h').read()+'\ntypedef Rf<2> R20; typedef Rf<1> R12;\nstruct Rn { int n; void add() { ref_inc(&n); ref_get(&n); } int dec() { return --*(volatile int*)&n; } };\n'+RH[j:].replace('Rc0 n;','Rn n;')
RH+='''extern "C" void fn_00032e9c(void*);
struct Rh { Pc* p; Rh() { p = 0; } Rh(const Rh& o) { p = o.p; if (p) fn_00032e9c(p->o); } void free() { if (p) { fn_00032f00(p->o); p = 0; } } ~Rh() { free(); } Rh& operator=(const Rh& o) { if (this != &o) { free(); p = o.p; if (p) fn_00032e9c(p->o); } return *this; } };
'''

RS='''struct Rz { void* p; Rz() { p = 0; } Rz(const Rz& o) { p = o.p; if (p) fn_00bc37a0(p); } void free() { if (p) { fn_00bc3740(p); p = 0; } } ~Rz() { free(); } Rz& operator=(const Rz& o) { if (this != &o) { free(); p = o.p; if (p) fn_00bc37a0(p); } return *this; } };
'''
def SV(ad,sig,n):
    s='extern "C" __attribute__((noinline)) void stub_%s(%s) { __asm__ __volatile__("" : : %s); }\n'
    ps=[x.strip() for x in sig.split(',')]
    ps2=['%s a%d'%(x,i) for i,x in enumerate(ps)]
    return s%(ad,', '.join(ps2),', '.join('"%s"(a%d)'%('f' if 'float' in x else 'r',i) for i,x in enumerate(ps)))

RH+=RS
def SR(ret,ad,sig,n):
    ps=[x.strip() for x in sig.split(',')]
    return 'extern "C" __attribute__((noinline)) %s stub_%s(%s) { %s r; __asm__ __volatile__("" : : %s); return r; }\n'%(ret,ad,', '.join('%s a%d'%(x,i) for i,x in enumerate(ps)),ret,', '.join('"%s"(a%d)'%('f' if 'float' in x else 'r',i) for i,x in enumerate(ps)))
RH=RH.replace('    ~Rf() { free(); }','    bool operator==(const Rf& o) const { return p == o.p; } bool operator!=(const Rf& o) const { return p != o.p; }\n    ~Rf() { free(); }')
RH+='struct Hb { void* h; Hb() { h = 0; } Hb(void* q) { h = q; } ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };\n'
RH+='extern "C" void fn_00bc3c80(void*);\n'
def SVT(ad,sig,n): return SV(ad,sig,n).replace('__asm__ __volatile__','fn_00bc3c80(0); __asm__ __volatile__')
def SRT(ret,ad,sig,n): return SR(ret,ad,sig,n).replace('__asm__ __volatile__','fn_00bc3c80(0); __asm__ __volatile__')

RH=RH.replace('    bool operator==(const Rf&','    bool ok() const { return p != 0; } void cl() { *this = Rf(); } void cl2() { if (p) *this = Rf(); }\n    bool operator==(const Rf&').replace('struct Rz { void* p; ','struct Rz { void* p; bool ok() const { return p != 0; } void cl() { *this = Rz(); } void cl2() { if (p) *this = Rz(); } ')
def SVT(ad,sig,n):
    s=SV(ad,sig,n).replace('__asm__ __volatile__','fn_00bc3c80(0); __asm__ __volatile__')
    for i,x in enumerate(sig.split(',')):
        if '&' in x or x.strip() in ('R20','R12','Rz'): s=s.replace('"r"(a%d)'%i,'"r"(&a%d)'%i)
    return s
