import os,bat,itertools,re
S=os.environ['S']
def go(a,O):
    r=[];
    for i in range(0,len(O),40): x,D=bat.score(a,O[i:i+40]); r+=x
    if min(r) and len(O)>1:
        for i in range(len(O)):
            if len(O)<=30 and re.search(r'\n(?!extern|static|typedef|return|struct)[\w*]+ g_\w+;',O[i]): r[i]=bat.score(a,[O[i]])[0][0]
    k=min(range(len(r)),key=lambda i:r[i]); print('==',a,r[:24],'best',k,r[k],getattr(bat.comp,'err','')[:200] if r[k]>900 else '')
    if r[k] and r[k]<900:
        kf=S+'/keep/hj_%s.cpp'%a; sf=S+'/keep/score_%s'%a
        if not os.path.exists(sf) or int(open(sf).read())>r[k]: open(kf,'w').write('#include "wkc2.h"\n'+O[k]); open(sf,'w').write(str(r[k]))
    if r[k]: 
        x,D=bat.score(a,[O[k]]); print(O[k][-330:]); bat.show(a,D[0],700)
    else: open(S+'/gm/u2_%s.cpp'%a,'w').write('#include "wkc2.h"\n'+O[k])
# record writers
H='struct Rg { char* p; u32 n; };\nstatic void __attribute__((noinline)) st$(void*, Rg*) { __asm__ volatile ("" : : : "memory"); }\nextern "C" { %s }\n'
P1='void fn_00a4163c(%s, void*); void fn_00a4189c(%s, void*); void fn_00a41278(%s, void*, int); void fn_00a413ac(%s, int);'
def rec(a,body):
    O=[]
    for o,(rg),pp in itertools.product(['void*','char*','int'],['Rg r; r.p = p; r.n = 172;','Rg r = { p, 172 };'],['char*','u32']):
        h=(H%(P1%(o,o,o,o))).replace('st$(void*','st$('+o)
        if pp=='u32': h=h.replace('void*)','u32)').replace('void*, int','u32, int').replace('char* p;','u32 p;')
        for q in range(2):
            b=body if q==0 else body.replace('B1','char* z = p + %s; '%('172' if a=='00a75ffc' else '428'))
            O.append((h+'void f(%s o, %s* q) { %s p = *q; %s st$(o, &r); %s }\n'%(o,pp,pp,rg,b.replace('B1',''))).replace('char* z',pp+' z').replace('st$','stub_00a7338c')+'// as ._Z1f%sP%s %s\n'%({'void*':'Pv','char*':'Pc','int':'i'}[o],{'char*':('S_' if o=='char*' else 'Pc'),'u32':'j'}[pp],a))
    go(a,O)
rec('00a75ffc','B1fn_00a4163c(o, p + 172); fn_00a41278(o, p + 176, 21); fn_00a4189c(o, p + 197); fn_00a413ac(o, 2);')
rec('00a73e54','B1fn_00a41278(o, p + 172, 256); fn_00a4163c(o, p + 428); fn_00a41278(o, p + 432, 21); fn_00a4189c(o, p + 453); fn_00a413ac(o, 2);')
