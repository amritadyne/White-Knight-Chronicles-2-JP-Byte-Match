import sys,re; sys.path.insert(0,'build/heron'); from nsc import *
s=open('build/heron/uk/0010f794.cpp').read(); print(ns(s))
i=s.index('int j = 0; n: {'); e=s.index('} m: if (++j != 16) goto n;')
body=s[i+len('int j = 0; n: {'):e]; pre=s[:i]; post=s[e+len('} m: if (++j != 16) goto n;'):]
F={'for':('for (int j = 0; j < 16; j++) {','m:; }'),'fors':('for (s64 j = 0; j < 16; j++) {','m:; }'),
'while':('int j = 0; while (j < 16) {','m: j++; }'),'swi':('int j = 0; n: if (j < 16) {','m: j++; goto n; }'),
'EM':('struct Em { ~Em() {} }; for (int j = 0; j < 16; j++) { Em em;','m:; }'),
'EM2':('for (int j = 0; j < 16; j++) { Em em;','m:; }'),
'call':('for (int j = 0; j < 16; j++) { if (!st(s, u, k, d, m, fl, j)) ;','m:; }')}
for a,(x,y) in F.items():
    for cont in (0,1):
        b=body.replace('goto m;','continue;') if cont else body
        for em in (0,1):
            p=pre
            if 'Em em' in x and 'struct Em' not in x: p=p.replace('extern "C" void fn_0010f794','struct Em { ~Em() {} };\nextern "C" void fn_0010f794')
            if em: 
                b2=re.sub(r'continue;|goto m;',lambda m:m[0],b); b2=b2.replace('if (!x || !x->f31()) ','if (!x) goto m; if (!x->f31()) ')
            else: b2=b
            print(a,cont,em,ns(p+x+b2+y+post))
