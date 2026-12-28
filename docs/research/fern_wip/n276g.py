import os,random; S=os.environ['S']; from kp import *
s=open(S+'/n273.py').read(); exec(s[:s.index('\nJ=[]\n')])
b='W_X::~W_X() { bool l; { Lk_X k(2); if (--g_cnt_X == 0) l = true; else l = false; } if (l) { '+F3+' } }\n'
three=['g_a_X','g_b_X','g_c_X']
RS=[('g','(*(Os_X*)&g_a_X)','(*(Os_X*)&g_b_X)','(*(Os_X*)&g_c_X)')]
G=[('Os_X g_a_X, g_b_X, g_c_X;',three),('extern Os_X g_a_X, g_b_X, g_c_X; Os_X g_a_X, g_b_X, g_c_X;',three),
('Os_X g_c_X; Os_X g_b_X; Os_X g_a_X;',three),
('struct Bf_X { int v[14]; }; Bf_X g_a_X = {}, g_b_X = {}, g_c_X = {};',RS[0][1:]),
('struct Bf_X { int v[14]; }; static Bf_X g_a_X, g_b_X, g_c_X;',RS[0][1:]),
('struct Bf_X { int v[14]; }; static Bf_X g_a_X, g_b_X, g_c_X; static Os_X& ra_X = *(Os_X*)&g_a_X; ',('ra_X','(*(Os_X*)&g_b_X)','(*(Os_X*)&g_c_X)')),
('struct Bf_X { int v[14]; }; static Bf_X g_v_X[3];',['(*(Os_X*)&g_v_X[%d])'%i for i in range(3)]),
('struct Bf_X { int v[14]; }; static struct { Bf_X a, b, c; } g_v_X;',['(*(Os_X*)&g_v_X.%c)'%i for i in 'abc']),
('struct Bf_X { int v[14]; }; static struct { Bf_X a, b, c; } g_v_X; static Os_X* const pa_X = (Os_X*)&g_v_X.a; static Os_X* const pb_X = (Os_X*)&g_v_X.b; static Os_X* const pc_X = (Os_X*)&g_v_X.c;',['(*pa_X)','(*pb_X)','(*pc_X)']),
('static Os_X g_a_X __attribute__((init_priority(200))), g_b_X, g_c_X;',three),
('static int g_v_X[42];',['(*(Os_X*)&g_v_X[%d])'%(14*i) for i in range(3)]),
('static char g_v_X[168];',['(*(Os_X*)&g_v_X[%d])'%(56*i) for i in range(3)]),
('static char g_v_X[168];',['(*(Os_X*)(g_v_X + %d))'%(56*i) for i in range(3)]),
('static u64 g_v_X[21];',['(*(Os_X*)&g_v_X[%d])'%(7*i) for i in range(3)]),
]
J=[]
for g,(d,o) in enumerate(G):
 for c in range(3):
  for a in (0,6):
   t=W.replace('@SET',ST[0]).replace('@FL',FL[a]).replace('@G',d)+b
   if c==1: t=t.replace('extern int g_cnt_X; }','}\nint g_cnt_X;')
   if c==2: t=t.replace('extern int g_cnt_X; }','}\nstatic int g_cnt_X;')
   for i in range(3): t=t.replace('@O%d'%i,o[i])
   J.append((t.replace('_X','_00bb3d74'),(g,c,a)))
R=run('00bb3d74','_ZN10W_00bb3d74D1Ev',J,['-O2','-fno-guess-branch-probability']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R]); open(S+'/w3.cpp','w').write(J[R[0][2]][0])
