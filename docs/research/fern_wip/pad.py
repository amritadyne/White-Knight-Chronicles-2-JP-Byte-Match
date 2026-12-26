"""pad.py ADDR=FILE...: unused declarations before the function (DECL_UID phase) until the real check says 0"""
import os,re,sys,bat,sweep
from concurrent.futures import ThreadPoolExecutor
S=os.environ['S']
def pads(s,ks=range(0,60),kinds=('d','f')):
    m=re.search(r'(?m)^(struct|template|static|inline|class|union|typedef|extern "C") ',s[s.rfind('#include'):] if '#include' in s else s)
    i=(s.rfind('#include') if '#include' in s else 0)+(m.start() if m else 0)
    out=[]
    for kd in kinds:
        for k in ks:
            if k==0 and kd!='d': continue
            p=' '.join(('extern int pad%d_;' if kd=='d' else 'static inline int pad%d_(int a) { return a; }')%j for j in range(k))
            out.append(s[:i]+(p+'\n' if p else '')+s[i:])
    return out
def fixas(a,s,fl):
    if '#include "wkc2.h"' not in s: s='#include "wkc2.h"\n'+('#include <ppu_intrinsics.h>\n' if '__lwarx' in s else '')+s
    import subprocess
    if not re.search(r'// as \._Z',s) and '// as' in s: return s
    f='build/try/fx_%s'%a; open(f+'.cpp','w').write(s if 'stub_any();\n' in s else sweep.EX+s); B='tools/ppu-gcc/'
    subprocess.run([B+'bin/ppu-lv2-g++','-B'+B+'libexec/gcc/ppu-lv2/4.1.1/','-B'+B+'bin/ppu-lv2-','-Iinclude']+fl+['-c','-o',f+'.o',f+'.cpp'],capture_output=True)
    n=re.findall(r'(\._Z1f\w+)',subprocess.run([B+'bin/ppu-lv2-nm',f+'.o'],capture_output=True,text=True).stdout)
    if not n: return s
    s=re.sub(r'\n*// as .*\n?','',s).rstrip('\n'); return s+'\n// as %s %s\n'%(n[0],a)
def solve(a,s,ks=range(0,60),kinds=('d','f'),fl=None,quiet=False):
    fl=fl or (["-O2","-fno-optimize-sibling-calls"] if "00ae0000"<=a<"00ae8300" else None) or os.environ.get('FL','-O2').split(); s=fixas(a,s,fl); sweep.flags(fl); T=bat.target(a); L=pads(s,ks,kinds)
    with ThreadPoolExecutor(4) as p: R=list(p.map(lambda x:(lambda D:bat.sc(T,D[0]) if 0 in D else 999)(bat.comp([(0,x)],fl)),L))
    b=min(R); 
    if not quiet: print(a,'pad best',b,'at',[i for i,r in enumerate(R) if r==b][:6],'from',R[0])
    if b==0:
        for i,r in enumerate(R):
            if r==0:
                s2=L[i] if 'stub_any();\n' in L[i] else sweep.EX+L[i]
                x=sweep.one((a,860,'',re.sub(r'^'+re.escape(sweep.EX),'',s2)))
                if x[0]<1:
                    if x[0]==0: open(S+'/hkok/%s.cpp'%a,'w').write(s2); print('KEPT',a,flush=True)
                    else: open(S+'/keep/pad_%s.cpp'%a,'w').write(s2); print(a,'only nops',x[0])
                    return True
        print(a,'full',x[0])
    return False
if __name__=='__main__':
    for x in sys.argv[1:]:
        a,f=x.split('='); solve(a,open(f).read())
