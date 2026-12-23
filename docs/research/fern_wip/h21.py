import hdr; from hdr import *
fl=P.flags_at(0xe609b4); print(fl)
x=open('build/try/ke/e10.cpp').read()
def E2(x,fs,a=0xe609b4):
    r=compile_texts({f'{i}':x for i in range(len(fs))},{f'{i}':fs[i] for i in range(len(fs))})
    for i,f in enumerate(fs):
        q=r[str(i)]
        if isinstance(q,str) or q is None: print(f,'ERR',(q or '')[-200:]); continue
        ob=Object(q)
        for n,sec,st,sz in ob.functions():
            if n==f'.fn_{a:08x}':
                s=R_.score(ob.section_bytes(sec)[st:st+sz],o.read(a,F[a]),reloc_masks(ob,sec,st,sz)); print(f,sz,F[a],0 if s[2] else s[0])
if __name__=='__main__':
    E2(x,[fl]+[(fl+' '+e if isinstance(fl,str) else list(fl)+[e]) for e in ('-mno-sched-prolog','-fno-schedule-insns','-fexceptions','-g','-fno-omit-frame-pointer','-fnon-call-exceptions')])
