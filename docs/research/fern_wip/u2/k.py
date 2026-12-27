import os,bat,itertools
exec(open(os.environ['S']+'/u2/i.py').read().split('# record writers')[0])
def rec(a,body,pre=''):
    O=[]
    for rt,ft in itertools.product(['int','long long','bool','void'],['void','long long','bool','int']):
        R=rt if rt!='void' else 'void'
        h='struct Rg { u32 p; u32 n; };\nextern "C" { %s fn_00a4163c(int, void*); %s fn_00a4189c(int, void*); %s fn_00a41278(int, void*, int); %s fn_00a413ac(int, int); }\n'%(R,R,R,R)
        for t in ('7338c','6cacc','6d5f8','6d524'): h+='static %s __attribute__((noinline)) stub_00a%s(int, Rg*) { __asm__ volatile ("" : : : "memory"); %s}\n'%(R,t,'' if R=='void' else 'return 0; ')
        b=body
        if ft!='void':
            if rt=='void': continue
            i=b.rstrip('; ').rindex(';')+1; b=b[:i]+' return '+b[i:]
        for rg in ('Rg r; r.p = (u32)p; r.n = ZZ;','@Rg r; r.p = (u32)*q; r.n = ZZ; char* p = *q;','@Rg r; r.p = (u32)*q; char* p = (char*)r.p; r.n = ZZ;'):
            O.append(h+'%s f(int o, char** q) { %s %s }\n// as ._Z1fiPPc %s\n'%(ft,(rg[1:] if rg[0]=='@' else 'char* p = *q; '+rg).replace('ZZ','176' if '6d524' in b else '172'),b,a))
    go(a,O)
A,B,C,D='fn_00a4163c(o, p + %d); ','fn_00a4189c(o, p + %d); ','fn_00a41278(o, p + %d, %d); ','fn_00a413ac(o, %d); '
s1='stub_00a7338c(o, &r); '
0 and rec('00a75ffc',s1+A%172+C%(176,21)+B%197+D%2)
0 and rec('00a73e54',s1+C%(172,256)+A%428+C%(432,21)+B%453+D%2)
rec('00a76094',s1+'r.p = (u32)p + 172; r.n = 312; stub_00a6cacc(o, &r); '+A%484+C%(488,21)+B%509+D%2)
0 and rec('00a743b4',s1+D%4+A%176+C%(180,21))
rec('00a73f04','stub_00a6d524(o, &r); r.p = (u32)p + 176; r.n = 312; stub_00a6cacc(o, &r); '+A%488+A%492+A%496)
rec('00a73d20',s1+'r.p = (u32)p + 172; r.n = 276; stub_00a6d5f8(o, &r); '+A%448+C%(452,21)+D%3)
