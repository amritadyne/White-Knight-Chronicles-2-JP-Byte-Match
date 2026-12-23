import sys
def go(d,pre,cands):
    for k,v in cands.items():
        for i,b in enumerate(v): open(f'build/try/{d}/{k}_{i}.cpp','w').write('#include "wkc2.h"\n'+pre+b+'\n')
def stub(a,ret,*ps):
    n='stub_'+a
    ar=', '.join(f'{p} p{i}' for i,p in enumerate(ps)); 
    inp=', '.join(f'"{"f" if p in ("float","double") else "r"}"(p{i})' for i,p in enumerate(ps))
    if ret=='void': return f'static void __attribute__((noinline)) {n}({ar}) {{ __asm__ volatile ("" : : {inp}); }}\n'
    return f'static {ret} __attribute__((noinline)) {n}({ar}) {{ {ret} r; __asm__ volatile ("" : "={"f" if ret=="float" else "r"}"(r) : {inp}); return r; }}\n'
