import tryd,os,re,itertools; S=os.environ['S']
s=open('/home/user/land/src/game/o3_00b23bcc.cpp').read().replace('_00b23bcc','').replace('extern "C" void stub_any();\n','')
i=s.index('struct Cv '); H=s[:i]
V=[];N=[]
F='int f36, f40, f44, f48, f52, f56;'
st=lambda L:' '.join('f%d = 0;'%x for x in L)
O=[36,56,40,44,48,52]
def add(*parts):
    ms='';b=''
    for i,(L,v) in enumerate(parts): ms+='void i%d() %s { %s } '%(i,'volatile' if v else '',st(L)); b+='i%d(); '%i
    V.append(H+'struct Cv : B0 { %s Cv(); virtual ~Cv(); %s };\nCv::Cv() { %s }\n// as ._ZN2CvC1Ev %s\n'%(F,ms,b,'00b23d9c')); N.append(parts)
for p in []: pass
for p in itertools.permutations([40,44,48,52]):
    add(([36],1),([56]+list(p),0)); add(([36,56],1),(list(p),0)); add(([36],1),(list(p)+[56],0))
for sub in itertools.product((0,1),repeat=6):
    parts=[]
    for f,v in zip(O,sub):
        if parts and parts[-1][1]==v: parts[-1][0].append(f)
        else: parts.append(([f],v))
    add(*parts)
r=tryd.score('00b23d9c',V,['-O3']); print(sorted(x[0] for x in r)[:12]); m=min(range(len(V)),key=lambda i:r[i][0]); print(N[m],'; '.join(r[m][1])[:400],flush=True)
if r[m][0]==0:
    for a in ('00b23d9c','00b23e40'): open(S+'/gm/o3_%s.cpp'%a,'w').write(V[m].replace('00b23d9c',a))
V=[];N=[]
for sub in itertools.product((0,1),repeat=6):
    if not sub[5]: continue
    parts=[]
    for f,v in zip(O,sub):
        if parts and parts[-1][1]==v: parts[-1][0].append(f)
        else: parts.append(([f],v))
    add(*parts)
B=V[:]
for ty in ('u32 f52;','float f52;','void* f52;','u32 f52 : 32;','int f52[1];'):
    V.append(H+'struct Cv : B0 { int f36, f40, f44, f48; %s int f56; Cv(); virtual ~Cv(); void i0() volatile { f36 = 0; } };\nCv::Cv() { i0(); f56 = 0; f40 = 0; f44 = 0; f48 = 0; f52%s = 0; }\n// as ._ZN2CvC1Ev 00b23d9c\n'%(ty,'[0]' if '[' in ty else '')); N.append(ty)
V.append(H+'struct Cv : B0 { int f36; int a[4]; int f56; Cv(); virtual ~Cv(); void i0() volatile { f36 = 0; } };\nCv::Cv() { i0(); f56 = 0; a[0] = 0; a[1] = 0; a[2] = 0; a[3] = 0; }\n// as ._ZN2CvC1Ev 00b23d9c\n'); N.append('arr')
V.append(H+'struct Cv : B0 { int f36; int a[4]; int f56; Cv(); virtual ~Cv(); void i0() volatile { f36 = 0; f56 = 0; } };\nCv::Cv() { i0(); for (int i = 0; i < 4; i++) a[i] = 0; }\n// as ._ZN2CvC1Ev 00b23d9c\n'); N.append('arrl')
V.append(H+'struct Q4 { int a, b, c, d; Q4() : a(0), b(0), c(0), d(0) {} }; struct Cv : B0 { int f36; Q4 a; int f56; Cv(); virtual ~Cv(); void i0() volatile { f36 = 0; f56 = 0; } };\nCv::Cv() { i0(); a = Q4(); }\n// as ._ZN2CvC1Ev 00b23d9c\n'); N.append('arrl')
r=tryd.score('00b23d9c',V,['-O3'])
for i in sorted(range(len(V)),key=lambda i:r[i][0])[:4]+list(range(len(V)-8,len(V))): print(r[i][0],N[i],'; '.join(r[i][1])[:260])
for i in range(len(V)):
    if r[i][0]==0:
        for a in ('00b23d9c','00b23e40'): open(S+'/gm/o3_%s.cpp'%a,'w').write(V[i].replace('00b23d9c',a))
