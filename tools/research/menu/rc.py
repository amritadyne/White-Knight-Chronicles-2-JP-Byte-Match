exec(open('/tmp/claude-0/head.py').read())
RC='''extern "C" { void fn_00032e9c(void*); void fn_00032f00(void*); }
template<class T> struct Pc { T* o; };
template<class T> struct Rc { Pc<T>* p; Rc() : p(0) {} Rc(const Rc& r) : p(r.p) { if (p) fn_00032e9c(p->o); } ~Rc() { if (p) { fn_00032f00(p->o); p = 0; } } Rc& operator=(const Rc& r) { if (this != &r) { if (p) { fn_00032f00(p->o); p = 0; } p = r.p; if (p) fn_00032e9c(p->o); } return *this; } T* operator->() const { return p->o; } T* get() const { return p->o; } bool ok() const throw() __asm__("fn_00be83ec"); bool ok2() const throw() __asm__("fn_00be8a08"); bool ok3() const throw() __asm__("fn_00be89ec"); bool nul2() const throw() __asm__("fn_00be89cc"); bool nul3() const throw() __asm__("fn_00be89ac"); bool nul4() const throw() __asm__("fn_00be8448"); bool ok4() const throw() __asm__("fn_00be83c4"); bool nul5() const throw() __asm__("fn_00be8428"); bool ok5() const throw() __asm__("fn_00beba10"); bool nul() const throw() __asm__("fn_00be8408"); };
template<class T> struct Lk { Pc<T>* p; Lk(const Rc<T>& r) : p(0) { if (r.p) { p = r.p; fn_00032e9c(p->o); } } ~Lk() { if (p) { fn_00032f00(p->o); p = 0; } } T* operator->() const { return p->o; } T* get() const { return p->o; } };
template<class T> struct Rp { u32 a; int* b; T* get() const { return (T*)(*b + a); } };
template<class T> struct Op { u32 z; Rp<T> r; T* get() const { return z ? r.get() : 0; } };
template<class T> struct Oq { Op<T>* o; bool nn() const { return o != 0; } T* gx() const { return nn() ? o->r.get() : 0; } T* get() const { return o ? o->r.get() : 0; } };
struct Ob { char p[157]; u8 b157; u8 b158; u8 b159; }; typedef Rc<Ob> R;
'''
def SR(a,args,ps):  # same-file callee returning R
    return 'extern "C" { R ext_%s(%s); static R __attribute__((noinline)) stub_%s(%s) { return ext_%s(%s); } }\n'%(a,args,a,args,a,ps)
def SV(a,ret,args,ps):
    return 'extern "C" { %s ext_%s(%s); static %s __attribute__((noinline)) stub_%s(%s) { %sext_%s(%s); } }\n'%(ret,a,args,ret,a,args,'' if ret=='void' else 'return ',a,ps)
def show(*l):
    import subprocess,os
    for a in l:
        if os.path.exists('build/try/ti/done/%s.cpp'%a): continue
        print('==',a); r=subprocess.run('timeout 9 python3 /tmp/claude-0/fd.py build/heron/uk/%s.cpp 9000 </dev/null| cut -c1-76 | grep "^\\*"|head -26'%a,shell=True,capture_output=True,text=True); print(r.stdout)
import vary
_t=t
def t(a,text,alts=[],**k):
    r=_t(a,text,alts,**k) if alts else _t(a,text,**k)
    return r
def err(a,text,alts=[]):
    for m,al in alts: text=text.replace(m,al[0])
    print(vary.score(text)[1][:900])

def dsh(a,text,n=26):
    import fast
    r=fast.run(text.replace('@A',a),True)
    print('--',a); print('\n'.join([l[:76] for l in r.split('\n') if l.startswith('*')][:n]))
import os
def t(a,text,alts=[],**k):
    p='build/heron/uk/%s.cpp'%a
    old=open(p).read() if os.path.exists(p) else None
    r=_t(a,text,alts,**k) if alts else _t(a,text,**k)
    if old and not os.path.exists('build/try/ti/done/%s.cpp'%a):
        o=vary.score(old)[0]; n=vary.score(open(p).read())[0]
        if o<n: open(p,'w').write(old); print('   kept',a,round(o,3))
    return r
