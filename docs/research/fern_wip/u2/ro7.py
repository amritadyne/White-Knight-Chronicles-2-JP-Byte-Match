import subprocess,os; S=os.environ['S']
H='''typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16;
typedef unsigned int u32; typedef unsigned long long u64;
struct S0 { %s f_0[1]; };
%s fn_00a26bb8(struct S0* a0, u32 a1)
{
    %s l52; %s l48;
    l52 = 1; l48 = (a1 >> 5); a1 = (a1 - (l48 << 5)); l52 = (l52 << a1);
    return %s;
}
'''
import itertools
for A,R,T,L,E in itertools.product(('u32','int'),('int','u32','u8','s16'),('u32','int'),('u32','int'),('(a0->f_0[l48] & l52) != 0','(a0->f_0[l48] & l52) ? 1 : 0','(l52 & a0->f_0[l48]) != 0','!!(a0->f_0[l48] & l52)')):
    p='build/try/qx_o0.c'; open(p,'w').write(H%(A,R,T,L,E))
    o=subprocess.run(['python3','tools/try.py',p,'-O0','-d'],capture_output=True,text=True).stdout
    n=sum(1 for l in o.split('\n') if l[:1] in '+-' and l[:3] not in('---','+++')); 
    if 'MATCH' in o and '100.00%' in o: print('MATCH',A,R,T,L,E); open(S+'/gm/oz_00a26bb8.c','w').write(H%(A,R,T,L,E)); break
    print(n,end=' ')
