import os, sys,re,itertools; sys.path.insert(0,'tools/research/menu'); import vary
from concurrent.futures import ThreadPoolExecutor
def go(a,O):
    with ThreadPoolExecutor(3) as ex: R=sorted(zip(ex.map(lambda o:vary.score(o[1])[0],O),O),key=lambda q:q[0])
    for z,(n,t) in R[:3]: print(a,z,n)
    if R[0][0]==0: open('build/try/ti/done/%s.cpp'%a,'w').write(R[0][1][1])
    else: open('build/menu/uk/%s.cpp'%a,'w').write(R[0][1][1])
s=vary.resolve(open('build/menu/uv/0090cab0.cpp').read()); print(re.search(r'struct S \{.*?\};',s,re.S)[0][:400]); print(s[s.index('extern "C"'):s.index('fn_@A(')][:700])
i=s.index('fn_@A(')
O=[]
b='''S* s, W* w, short a2) { %s v = w->v; WW* d = (WW*)w; for (LT i = 0; i < s->a1708; i++) { fn_00bc8660(d, v, (u32)(fn_00bc8c70(d, 51, (u32)(s->a1716)) + IX(i)), 0, (u32)(%s), 268435968); %s } }
}
'''
for lt in ('int','s64'):
  for nm in ('((char*)s + 46 + i * 96)','((char(*)[96])((char*)s + 46))[i]','((NM*)s)->n[i]','(char*)&((NN*)s)->n[i]'):
    for eq in ('fn_00bc8110(d, v, (u32)(fn_00bc8c70(d, 37, (u32)(s->a1716)) + IX(i)), 1, %s);',):
      for e in ('i == a2','a2 == i','(int)i == a2','a2 == (int)i','(short)i == a2'):
        for pad in (0,1):
          t=s[:i+6]+b.replace('LT',lt)%('void*',nm,eq%e); 
          h=re.search(r'(?m)^(extern "C" )?\w+\*? fn_@A\(',t); t=t[:h.start()]+'struct NM { char z[46]; char n[8][96]; }; struct NB { char a[96]; }; struct NN { char z[46]; NB n[8]; };\n'+t[h.start():]
          if pad: t=re.sub(r'\bchar (z\w*\[)',r'bool \1',t)
          O.append(((lt,nm,e,pad),t))
go('0090cab0',O)
