import os,re,subprocess,itertools,sys
import fam
S=os.environ['S']
base=open('build/try/ke/002b5e4c.cpp').read()
off={}
for a in ('002b60e4','002b5e4c','002b681c','002b6ab4','002b6d4c','002b6fe4','002b727c'):
    d=subprocess.run(['python3',S+'/dasm.py',a],capture_output=True,text=True).stdout
    off[a]=int(re.search(r'addi\s+r28,r29,(\d+)',d)[1]) if re.search(r'addi\s+r28,r29,(\d+)',d) else 0
print(off)
b=re.sub(r'u32 fn_00bc2f00.*?u32\);\n(?=\})','typedef __SIZE_TYPE__ sz;\nsz strlen(const char*) __asm__("fn_00bc2f00");\nvoid* memcpy(void*, const void*, sz) __asm__("fn_00bc2ee0");\nvoid* memmove(void*, const void*, sz) __asm__("fn_00bc2ef0");\n',base,flags=re.S)
b=b.replace('fn_00bc2f00(q)','strlen(q)').replace('fn_00bc2ee0(my','memcpy(my').replace('fn_00bc2ef0(my','memmove(my')
import pickle
def mk(a,x=b): return re.sub(r'char p\[\d+\]',f'char p[{off[a]}]' if off[a] else 'char p[0]',x).replace('fn_002b5e4c','fn_'+a)
if __name__=='__main__':
    for a in off:
        open(f'build/try/ke/{a}.cpp','w').write(mk(a))
        r=subprocess.run(['python3','tools/try.py',f'build/try/ke/{a}.cpp'],capture_output=True,text=True).stdout
        print(a,re.findall(r'[\d.]+%|error.*',r)[:3])
