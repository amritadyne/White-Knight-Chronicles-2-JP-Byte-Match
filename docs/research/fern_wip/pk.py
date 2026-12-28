# finished drafts of ty/ (score 0) -> gm/, one helper name per file
import glob,os,re,shutil
S=os.environ['S']; done=set(open(S+'/m_now.txt').read().split())
for f in sorted(glob.glob(S+'/ty/*_000.cpp')):
    a=os.path.basename(f)[:8]; s=open(f).read()
    if a in done or glob.glob(S+'/q*/*%s*'%a): continue
    fl=re.match(r'// flags: (.*)\n',s); fl=fl[1] if fl else '-O2'; s=re.sub(r'^// flags: .*\n','',s)
    pre={'-O2':'u2_','-O2 -fno-exceptions':'x2_','-O3':'o3_','-O2 -fno-strict-aliasing':'sn_','-O3 -fno-strict-aliasing -fno-exceptions':'hk3_'}[fl]
    L=sorted(set(re.findall(r'\bh__|\bh\d+_\b',s)))
    for k,x in enumerate(L): s=re.sub(r'\b%s\b'%x,'h%d'%(k+1) if len(L)>1 else 'h',s) if not re.search(r'\bh\b',s) else s
    if not s.startswith('#include "wkc2'): s='#include "wkc2.h"\n'+s if '#include' not in s else s
    if '// as ' not in s: print('no symbol line',a); continue
    open(S+'/gm/%s%s.cpp'%(pre,a),'w').write(s); print(a,pre)
