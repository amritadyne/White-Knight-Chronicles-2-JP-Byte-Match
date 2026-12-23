# asm.py FILE: compile with game flags, print the code of every function
import sys,subprocess; sys.path.insert(0,'tools')
from beam import *
r=compile_texts({'t':Path(sys.argv[1]).read_text()},{'t':sys.argv[2:] or P.flags_at(0x9aa65c)})['t']
if isinstance(r,str): print(r[-1500:]); sys.exit()
Path('/tmp/asm.o').write_bytes(r)
o=subprocess.run(['tools/ppu-gcc/bin/ppu-lv2-objdump','-dr','/tmp/asm.o'],capture_output=True,text=True).stdout
for l in o.split('\n'):
    q=l.split('\t')
    if len(q)>2: print('   ',' '.join(q[2:]).split('#')[0][:60])
    elif '>:' in l: print(l[17:])
    elif 'R_PPC' in l: print('        ',l.strip()[17:])
