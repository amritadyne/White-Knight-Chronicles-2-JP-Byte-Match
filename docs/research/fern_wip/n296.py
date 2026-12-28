import os; S=os.environ['S']; from kp import *
s=open(S+'/n295.py').read(); exec(s[:s.index('\nJ=[]')])
t=(hd+'W_X::~W_X() { bool l; '+C+' '+'if (l) { %s } for (int i = 0; i < 2; ++i) ; }\n'%A)
D='Os_X g_om_X[3];'; assert D in t
V=[t,t.replace(D,'extern Os_X g_om_X[3];'),t.replace(D,'extern Os_X g_om_X[3] __attribute__((visibility("hidden")));'),
 t.replace(D,'int g_oi_X[42];\n#define g_om_X ((Os_X*)g_oi_X)'),
 t.replace(D,'union Ou_X { int i[42]; }; Ou_X g_oi_X;\n#define g_om_X ((Os_X*)&g_oi_X)'),
 t.replace(D,'extern struct Oq_X { Os_X a[3]; } g_oi_X;\n#define g_om_X g_oi_X.a'),
 t.replace('Os_X(); virtual ~Os_X();','virtual ~Os_X();').replace(D,'static Os_X& om(int i) { static int g[42]; return ((Os_X*)g)[i]; }').replace('g_om_X[0]','om(0)').replace('g_om_X[1]','om(1)').replace('g_om_X[2]','om(2)')]
J=[(v.replace('_X','_00bb3d74'),i) for i,v in enumerate(V)]
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2']); print([(x[0],J[x[2]][1]) for x in R][:50])
open(S+'/w7.cpp','w').write(J[0][0])
