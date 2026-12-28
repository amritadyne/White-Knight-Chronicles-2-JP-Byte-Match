"""ty.py OUTDIR LIST: near misses that want another integer/pointer type somewhere.
Tries the other types at every declaration (return type, parameters, locals, members,
callee prototypes) and every cast, one at a time, greedily. MX = highest score."""
import sys,re,os,time; sys.path[:0]=['build/heron','tools','tools/research','tools/research/menu']; import vary
from multiprocessing import Pool
ALT={'int':['u32','void*','s64','bool'],'s32':['u32'],'u32':['int','void*','u64'],'void*':['u32','int'],'u16':['short','int'],'short':['u16','int'],'s16':['u16','int'],
 'u8':['char','bool','int','s8'],'char':['u8','int'],'s8':['u8','int'],'bool':['u8','int'],'s64':['int','u64'],'u64':['u32','s64'],'float':['double'],'char*':['u32','void*'],'const char*':['u32'],'const void*':['u32']}
T=re.compile(r'(?<![\w>.])((?:const )?(?:void|char)\*|int|s32|u32|u16|short|s16|u8|s8|char|bool|s64|u64)(?=(?: \w+(?:@A\w*)?(?:\[\w+\])* *[;,)=(:]|\)|,))')
def w(f):
    try:
        a=os.path.basename(f)[:8]
        if os.path.exists('build/try/ti/done/%s.cpp'%a): return
        s=vary.resolve(open(f).read()); z0=z=vary.score(s)[0]
        if z==0 or z>float(os.environ.get('MX','0.12')): return
        t0=time.time(); LIM=float(os.environ.get('LIM','45')); st=s.index('#include'); go=True
        while go and z>0 and time.time()-t0<LIM:
            go=False; k=st
            while True:
                m=T.search(s,k)
                if not m or time.time()-t0>LIM: break
                k=m.end()
                if s[max(0,m.start()-9):m.start()].endswith('__asm__ '): continue
                b=None
                for n in (['bool','u32'] if re.match(r' \w* ?: 1;',s[m.end():m.end()+12]) else ALT.get(m.group(1),[])):
                    t=s[:m.start()]+n+s[m.end():]; y=vary.score(t)[0]
                    if y<z-1e-9 and (b is None or y<b[0]): b=(y,t)
                    if y==0: break
                if b: z,s=b; go=True
                if z==0: break
        if z<z0:
            open('build/try/ti/done/%s.cpp'%a if z==0 else sys.argv[1]+'/%s.cpp'%a,'w').write(s)
            return a,round(z0,3),round(z,3),'EXACT' if z==0 else ''
    except Exception as e: return f,repr(e)[:80]
if __name__=='__main__':
    F=[l.split()[-1] for l in open(sys.argv[2]) if l.strip()]
    with Pool(int(os.environ.get('J','3'))) as p:
        for r in p.imap_unordered(w,F,1):
            if r: print(*r,flush=True)
