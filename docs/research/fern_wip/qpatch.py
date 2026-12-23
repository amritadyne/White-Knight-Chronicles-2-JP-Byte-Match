import sys,subprocess,shutil,os
S=os.environ['S']; q=sys.argv[1]; src='tools/ppu-gcc/libexec/gcc/ppu-lv2/4.1.1/cc1plus'; dst=S+'/q/ppu-gcc/libexec/gcc/ppu-lv2/4.1.1/cc1plus'
# link the object at the address, flat
subprocess.check_call(['ld','-Ttext=0x9e1700','-e','qsort','-o',S+'/q/x.elf',S+'/'+q+'.o'])
subprocess.check_call(['objcopy','-O','binary','-j','.text',S+'/q/x.elf',S+'/q/x.bin'])
import re
e=int([l.split()[0] for l in subprocess.check_output(['nm',S+'/q/x.elf'],text=True).splitlines() if l.endswith(' T qsort')][0],16)
code=open(S+'/q/x.bin','rb').read(); print(len(code),hex(e))
# entry must be at 0x9e1700: put a jmp first, code after
subprocess.check_call(['ld','-Ttext=0x9e1705','-e','qsort','-o',S+'/q/x.elf',S+'/'+q+'.o'])
