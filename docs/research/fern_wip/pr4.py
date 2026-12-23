exec(open(__import__('os').environ['S']+'/pr2.py').read().split('P=iter')[0])
import re,os,itertools
s=rd(0x4958d4); T={'0':s}
decl=re.search(r'struct Rec \{.*?\};',s)[0]
for bits in itertools.product((0,1),repeat=6):
    u=s.replace(decl,'struct Rec { '+' '.join(f'{"Any" if b else ("char*" if i==0 else "int")} {n};' for i,(n,b) in enumerate(zip('abcdef',bits)))+' };')
    for n,b in zip('abcdef',bits):
        if not b: u=re.sub(rf'r->{n}\.[is]\b',f'r->{n}',u)
    T[''.join(map(str,bits))]=u
fam.sv(0x4958d4,T,2)
s=rd(0x490294); T={}
d=re.search(r'struct M_ \{.*?\};',s)[0]
T['0']=s; T['k']=s.replace(d,d.replace('u16 k; char p[38];','int k; char p[36];')); T['k2']=T['k'].replace('Rec* r = &M->recs[M->cur++];','Rec* r = &M->recs[M->cur]; M->cur++;')
T['k3']=T['k'].replace('Rec* r = &M->recs[M->cur++];','int i = M->cur++; Rec* r = &M->recs[i];'); T['k4']=T['k'].replace('Rec* r = &M->recs[M->cur++];','Rec* r = M->recs + M->cur; M->cur = M->cur + 1;')
print(d); fam.sv(0x490294,T,2)
s=rd(0x495a68); al(0x495a68,'r->c = y; r->b = x;',['r->b = x; r->c = y;'])
al(0x495a68,'u16 b; u16 c;',['u16 b; short c;','short b; u16 c;'])
al(0x495a68,'int x = fn_00041b4c(a++); int y = fn_00041b4c(a++);',['u16 x = fn_00041b4c(a++); u16 y = fn_00041b4c(a++);','u32 x = fn_00041b4c(a++); int y = fn_00041b4c(a++);'])
