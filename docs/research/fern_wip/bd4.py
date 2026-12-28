src=open(__import__('os').environ['S']+'/bd3.py').read(); src=src[:src.index('XS=[')]; exec(src)
XS=['struct X { B0 a; Mb m; B1 c; B2 d; ~X(); };\nX::~X() { fn_000845a8(this); }\n','struct X : B0 { Mb m; B1 c; B2 d; ~X(); };\nX::~X() { fn_000845a8(this); }\n',
'struct Y { B0 a; ~Y() { } }; struct X : Y { Mb m; B1 c; B2 d; ~X(); };\nX::~X() { fn_000845a8(this); }\n','struct Y { B0 a; }; struct X : Y { Mb m; B1 c; B2 d; ~X(); };\nX::~X() { fn_000845a8(this); }\n',
'struct Y : B0 { }; struct X : Y { Mb m; B1 c; B2 d; ~X(); };\nX::~X() { fn_000845a8(this); }\n','struct Y { B0 a; Mb m; }; struct X { Y y; B1 c; B2 d; ~X(); };\nX::~X() { fn_000845a8(this); }\n',
'struct Y { Mb m; B1 c; B2 d; }; struct X { B0 a; Y y; ~X(); };\nX::~X() { fn_000845a8(this); }\n','struct Y { B1 c; B2 d; }; struct X { B0 a; Mb m; Y y; ~X(); };\nX::~X() { fn_000845a8(this); }\n']
T=bat.target('00bd12d0')
for h0,h1,xi in itertools.product(range(len(HD)),(3,4),range(len(XS))):
    Y.append(P0+SV+one(h0,0)+one(h1,1)+one(h1,2)+XS[xi]); lab.append((h0,h1,xi))
def f(t):
    n,b=t; z=h+'typedef OList<OItem> L; typedef OItem I;\n'+b
    r=compf('_ZN1XD1Ev',n,z,['-O2']); return (bat.sc(T,r[1]),len(r[1]),lab[n],z) if r!='x' else (9999,0,lab[n],ERR[-1][-200:])
R=sorted(ThreadPool(2).map(f,list(enumerate(Y)))); print([x[:3] for x in R[:8]],R[-1][3][-200:] if R[-1][0]==9999 else ''); open(S+'/bd4.cpp','w').write(R[0][3])
