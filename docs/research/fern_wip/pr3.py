exec(open(__import__('os').environ['S']+'/pr2.py').read().split('P=iter')[0])
import re,os,itertools
b=rd(0x522c6c)
for a in (0x522894,0x52298c,0x522a84,0x522658,0x522b7c,0x522c6c):
    f=f'build/try/ke/{a:08x}.cpp'
    if not os.path.exists(f): print('none',f); continue
    s=rd(a); s2=re.sub(r'c\[i\] = fn_00041b4c\(a\+\+\) / 255\.0f;','{ c[i] = fn_00041b4c(a) / 255.0f; a++; }',s)
    s2=re.sub(r'\bu8 (?=on\b)','bool ',s2)
    fam.sv(a,{'0':s,'1':s2,'v':re.sub(r'(float c\[3\];) (V4 v;)',r'\2 \1',s2)},1)
al(0x495dd4,'int n = fn_00041b4c(a); u32 s = n * 24; if (n) { M->list = (It24*)fn_00031c3c(h, s, 16, 0); M->cur = 0; M->n = n; fn_00bc2f30(M->list, 0, s); }',[f'{t} n = fn_00041b4c(a); if (n) {{ {x} M->list = (It24*)fn_00031c3c(h, {y}, 16, 0); {o} fn_00bc2f30(M->list, 0, {y}); }}' for t in ('int','u32') for x,y in (('u32 s = n * 24;','s'),('','n * 24'),('int s = n * 24;','s')) for o in ('M->n = n; M->cur = 0;','M->cur = 0; M->n = n;','M->n = n;')])
s=rd(0x4309ac); fam.sv(0x4309ac,{f'{n}':s.replace('extern "C"',''.join(f'extern int zq{i};\n' for i in range(n))+'extern "C"',1) for n in range(120)},1)
