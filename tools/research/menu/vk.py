"""vk.py OUTDIR LIST: near misses with library calls as GCC's renamed builtins, and callees pure or throw(), one at a time (greedy).
MODE=b (builtins), p (pure), t (throw), any mix; J, LIM, MX as vi.py."""
import sys,re,os,time; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu']; import vary
from multiprocessing import Pool
B={'fn_00bc2f30':'ms','fn_00bc80a0':'ms','fn_00bc6940':'ms','fn_00bc2ee0':'mc','fn_00bc2ef0':'mc','fn_00bc8580':'mc','fn_00bc2f00':'sl','fn_00bc8710':'sl','fn_00bc2fc0':'sc','fn_00bc97a0':'sc','fn_00bc2fd0':'mp','fn_00bc31f0':'sy','fn_00bc87a0':'sy','fn_00bc3200':'sa','fn_00bc36d0':'sn','fn_00bc2f10':'sq','fn_00bc8af0':'sq'}
D={'ms':('void* memset(void*, int, __SIZE_TYPE__)','memset((void*)(a), (int)(b), (__SIZE_TYPE__)(c))','a, b, c'),'mc':('void* memcpy(void*, const void*, __SIZE_TYPE__)','memcpy((void*)(a), (const void*)(b), (__SIZE_TYPE__)(c))','a, b, c'),
 'sl':('__SIZE_TYPE__ strlen(const char*)','strlen((const char*)(a))','a'),'sc':('int strcmp(const char*, const char*)','strcmp((const char*)(a), (const char*)(b))','a, b'),'mp':('int memcmp(const void*, const void*, __SIZE_TYPE__)','memcmp((const void*)(a), (const void*)(b), (__SIZE_TYPE__)(c))','a, b, c'),
 'sy':('char* strcpy(char*, const char*)','strcpy((char*)(a), (const char*)(b))','a, b'),'sa':('char* strcat(char*, const char*)','strcat((char*)(a), (const char*)(b))','a, b'),'sn':('int strncmp(const char*, const char*, __SIZE_TYPE__)','strncmp((const char*)(a), (const char*)(b), (__SIZE_TYPE__)(c))','a, b, c'),'sq':('char* strncpy(char*, const char*, __SIZE_TYPE__)','strncpy((char*)(a), (const char*)(b), (__SIZE_TYPE__)(c))','a, b, c')}
DEC=re.compile(r'(?<=[;{}\s])((?:const )?\w+\s*\**)\s*(fn_[0-9a-f]{8})(\((?:[^(){};]|\([^()]*\))*\))\s*;')
MODE=os.environ.get('MODE','bpt')
def alts(s):
    eh='~' in s or 'new ' in s
    for m in list(DEC.finditer(s)):
        r,f,a=m[1],m[2],m[3]
        if r.split()[0] in ('return','else','new','delete'): continue
        if f+'(' not in s[m.end():]: continue
        if 'b' in MODE and f in B:
            d,c,p=D[B[f]]; n=d.split('(')[0].split()[-1]
            if 'extern "C" '+d not in s:
                t=s[:m.start()]+' '+s[m.end():]
                i=t.find('#include "wkc2.h"')
                if i>0:
                    i=t.find('\n',i)+1 if t.find('\n',i)>0 else len(t)
                    yield t[:i]+'extern "C" %s __asm__("%s");\n#define %s(%s) %s\n'%(d,f,f,p,c)+t[i:]
        if 'p' in MODE and not re.match(r'void$',r.strip()): yield s[:m.end()-1]+' __attribute__((pure));'+s[m.end():]
        if 't' in MODE and eh: yield s[:m.end()-1]+' throw();'+s[m.end():]
def w(f):
    try:
        a=os.path.basename(f)[:8]
        if os.path.exists('build/try/ti/done/%s.cpp'%a): return
        s=vary.resolve(open(f).read())
        if not next(alts(s),None): return
        z0=z=vary.score(s)[0]
        if z==0 or z>float(os.environ.get('MX','0.45')): return
        t0=time.time(); LIM=float(os.environ.get('LIM','40')); go=True
        while go and z>0 and time.time()-t0<LIM:
            go=False
            for t in alts(s):
                y=vary.score(t)[0]
                if y<z-1e-9: z,s,go=y,t,True; break
                if time.time()-t0>LIM: break
        if z<z0:
            open('build/try/ti/done/%s.cpp'%a if z==0 else sys.argv[1]+'/%s.cpp'%a,'w').write(s)
            return a,round(z0,3),round(z,3),'EXACT' if z==0 else ''
    except Exception as e: return f,repr(e)[:80]
if __name__=='__main__':
    F=[l.split()[-1] for l in open(sys.argv[2]) if l.strip()]
    with Pool(int(os.environ.get('J','3'))) as p:
        for r in p.imap_unordered(w,F,1):
            if r: print(*r,flush=True)
