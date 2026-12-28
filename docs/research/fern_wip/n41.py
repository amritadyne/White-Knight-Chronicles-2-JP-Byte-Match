from k3 import *
import os
S=os.environ['S']
print('-----')
def GG(a,fs,fl,**k):
    k.setdefault('D',40); k.setdefault('th',4)
    return G(a,fs,fl=fl,**k)
# 1: register get/set
fs=[]
for v in range(6):
    L=['int c = reg_size[i]; void* p = r[i]; if (c == 4) *(u32*)p = v; else if (c == 8) *(U8*)p = v; else ab();','void* p = r[i]; int c = reg_size[i]; if (c == 4) *(u32*)p = v; else if (c == 8) *(U8*)p = v; else ab();','int c = reg_size[i]; void* p = r[i]; switch (c) { case 4: *(u32*)p = v; break; case 8: *(U8*)p = v; break; default: ab(); }','int c = reg_size[i]; void* p = r[i]; if (c == 4) { *(u32*)p = v; return; } if (c != 8) ab(); *(U8*)p = v;','int c = reg_size[i]; void* p = r[i]; if (c == 8) { *(U8*)p = v; return; } if (c == 4) { *(u32*)p = v; return; } ab();','int c = reg_size[i]; void* p = r[i]; if (c == 4) { *(u32*)p = v; return; } if (c == 8) { *(U8*)p = v; return; } ab();'][v]
    for t,e in (('int','if (i >= (int)sizeof(reg_size)) ab();'),('int','if (i > 145) ab();'),('u32','if (i > 145) ab();')):
        for x in ('i = i > 1200 ? i - 1200 + 113 : i;','if (i > 1200) i -= 1087;','if (i > 1200) i = i - 1200 + 113;'):
            fs.append('typedef unsigned long long U8;\nextern "C" void ab() __asm__("abort") __attribute__((noreturn));\nextern unsigned char* g_rs;\n#define reg_size g_rs\nextern "C" void @(void** r, %s i, U8 v) { %s %s %s }\n'%(t,x,e.replace('(int)sizeof(reg_size)','146'),L))
r=GG('00ba7f50',fs,['-O2'])
# 2: struct copy
