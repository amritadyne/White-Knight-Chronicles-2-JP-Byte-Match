from rr3 import *
def vs(z):
    O=[]
    base=z
    m=re.search(r'static Cn\* __attribute__\(\(noinline\)\) stub_00a4957c\(u32\) \{ Cn\* r;',z)
    cm=re.search(r'struct Cm \{.*\};\n',z)
    for ty in ('Cm*','u32','void*'):
        y=z.replace(cm[0],'').replace(m[0],m[0].replace('Cn*',ty)); y=y.replace('extern "C" { static',cm[0]+'extern "C" { static',1)
        if ty=='Cm*': L=['Cm* c = stub_00a4957c(h);','Cm* c = stub_00a4957c(h); Cm* c0 = c;']
        elif ty=='u32': L=['Cm* c = (Cm*)stub_00a4957c(h);','u32 k = stub_00a4957c(h); Cm* c = (Cm*)k;']
        else: L=['Cm* c = (Cm*)stub_00a4957c(h);','void* k = stub_00a4957c(h); Cm* c = (Cm*)k;']
        for l in L:
            x=y.replace('Cm* c = (Cm*)stub_00a4957c(h);',l); O.append(x)
            O.append(x.replace('c->m_168(c, ','c->m_168(k, ' if ' k = ' in l and 'void' in l else 'c->m_168((void*)k, ' if ' k = ' in l else 'c->m_168((char*)c, '))
            if ' k = ' in l or 'c0' in l:
                n='k' if ' k = ' in l else 'c0'
                O.append(x.replace('if (c) {','if (%s) {'%n).replace('if (c && q','if (%s && q'%n)); O.append(O[-1].replace('c->m_176(c, ','c->m_176((void*)%s, '%n).replace('c->m_168(c, ','c->m_168((void*)%s, '%n))
    P=[]
    for x in O:
        P.append(x)
        if 'r = 52013;' in x: P.append(x.replace('u32 r = 2;','u32 r;').replace('if (c) {','r = 2; if (c) {')); P.append(x.replace('r = 52013; if (c->m_8 == 8) {','if (c->m_8 != 8) r = 52013; else {')); P.append(x.replace('r = 52013; if (c->m_8 == 8) {','bool ok = c->m_8 == 8; r = 52013; if (ok) {'));P.append(x.replace('r = 52013; if (c->m_8 == 8) {','int st = c->m_8; r = 52013; if (st == 8) {'))
    return P
for a in ('00a4ac80','00a4b704','00a4ba44','00a4bd8c'):
    go2(a,vs(open(S+'/u2/last_%s.cpp'%a).read()),['-O2'],'u2',500)
