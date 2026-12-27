import glob,os,re; S=os.environ['S']
for p in glob.glob(S+'/hkok/*.cpp'):
    s=open(p).read()
    if '// as ._Z1f' not in s or re.search(r'(?m)^(?!struct|static|template|inline|extern)[^(\n]*\bf\(',s): continue
    L=[m for m in re.finditer(r'(?<=[;}] )((?:const )?\w+[*&]?(?: const\*)? f\()',s)]
    if L: m=L[-1]; open(p,'w').write(s[:m.start()]+'\n'+s[m.start():]); print(p[-12:])
    else: print('no f line',p)
