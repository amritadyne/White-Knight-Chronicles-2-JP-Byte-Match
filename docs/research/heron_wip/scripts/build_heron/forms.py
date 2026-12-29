# forms.py FORM ADDR..: best of a permute form
import sys,os,re; sys.path.insert(0,'tools'); sys.path.insert(0,'tools/research')
os.environ['WKC2_PERM_ONLY']=sys.argv[1]
import permute, tpl
from pathlib import Path
permute._worker_init()
for a in sys.argv[2:]:
    ad=int(a,16); _,_,F=permute._forms((ad,False)); T={k:permute.file_text([],c,[(ad,d,v)]) for k,(d,v,c) in enumerate(F)}
    T=dict((v,k) for k,v in T.items()); T={k:v for v,k in T.items()}
    R=tpl.compile_texts(T,['-O2']); L=[]
    for k,r in R.items():
        if isinstance(r,str): L.append((9,k,r[:300])); continue
        L.append((tpl.score(tpl.Object(r),ad,tpl.aliases(T[k]))[2],k,''))
    L.sort(); print(a,len(L),[(round(x[0],3),x[1]) for x in L[:6]], L[-1][2])
    Path('build/heron/best_%s.cpp'%a).write_text('// for: %s\n//BODY\n// game\n'%a+T[L[0][1]])
