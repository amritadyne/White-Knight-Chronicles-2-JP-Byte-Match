import sys,random; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
random.seed(int(sys.argv[1])); b=open(S+'/w24b.cpp').read(); J=[]; x='_00bafa54'
L=['for (int i = 0; i < 2; ++i) ;','for (int i = 0; i < 1; ++i) ;','for (int i = 0; i < 3; ++i) ;','for (int i = 0; i < 5; ++i) ;','if (__builtin_expect(x_, 1)) ;','{ int n = 9; while (n) --n; }','for (int i = 0; i < 2; ++i) for (int j = 0; j < 2; ++j) ;','for (int i = 0; i < 100; ++i) ;']
L[4]=L[0]+' '+L[0]
Q=['new (*(Nt_00bafa54*)0) Lc_00bafa54) {@','if (f != 0) {@','sb = &f->b;@','cvt = 0;@','ch(0) {@','Os_00bafa54<char>::x','bool d;@','k(2);@','if (d) {@','_01435080[0]);@','_01435080[1]);@','_01435080[2]);@','cin_00bafa54.tie(&cout_00bafa54);@','cerr_00bafa54.setf(2);@','new (&cin_00bafa54) In_00bafa54<char>(&fin_00bafa54, true);@','new (&cout_00bafa54) Os_00bafa54<char>(&fout_00bafa54, true);@','d = true; }@','g_0141e3b8 = 1;@','bool x) {@ init(s, x); }']
Q=[q for q in Q if q.replace('@','') in b]
for n in range(330):
  t=b; k=[]
  for q in random.sample(Q,random.choice((1,2,2,3,3,4))):
    l=random.randrange(len(L)); 
    if q.replace('@','') in t: t=t.replace(q.replace('@',''),q.replace('@',' '+L[l])); k.append((Q.index(q),l))
  J.append((t,tuple(k)))
R=run('00baf4d4','_ZN10W_00bafa54C2Ev',J,['-O2']); print([(q[0],J[q[2]][1]) for q in R][:12]); open(S+'/w26_%s.cpp'%sys.argv[1],'w').write(J[R[0][2]][0])
