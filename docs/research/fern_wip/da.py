import sys,subprocess,tempfile,glob,os
from common import *
o=Original();F=load_functions()
od=[f for f in glob.glob('tools/ppu-gcc/**/*objdump*',recursive=True) if os.access(f,os.X_OK) and '/man' not in f]
for x in sys.argv[1:]:
    a=int(x,16)
    f='/tmp/claude-0/s/551377546439/scratchpad/da.bin'; open(f,'wb').write(o.read(a,F[a]))
    r=subprocess.run([od[0],'-D','-b','binary','-m','powerpc:common64','-Maltivec','-EB',f'--adjust-vma={a:#x}',f],capture_output=True,text=True).stdout
    print('==',x)
    for l in r.split('\n')[7:]: 
        p=l.split('\t'); 
        if len(p)>2: print(p[0].strip()[-5:],' '.join(p[2:]))
