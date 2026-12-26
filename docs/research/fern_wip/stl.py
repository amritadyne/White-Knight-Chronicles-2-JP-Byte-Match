def stf(ret,n,ps,nm='fn_'):
    "same-file callee stand-in: static noinline with the right prototype"
    a=', '.join('%s a%d'%(t,i) for i,t in enumerate(ps)); u=', '.join('"r"(a%d)'%i for i in range(len(ps)))
    if ret=='void': return 'extern "C" { static __attribute__((noinline)) void %s(%s) { __asm__ volatile("" : : %s : "memory"); stub_any(); } }\n'%(n,a,u)
    return 'extern "C" { static __attribute__((noinline)) %s %s(%s) { %s r; __asm__("" : "=r"(r) : %s); stub_any(); return r; } }\n'%(ret,n,a,ret,u)
