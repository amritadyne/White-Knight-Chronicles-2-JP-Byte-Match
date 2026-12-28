import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n861 import *
W0="    while (*q != 127 && '\\0' < *q && (u32)*q < o - sg) {\n      gs.insert(o -= *q, 1, ',');\n      if ('\\0' < q[1]) ++q;\n    }\n"
L={'0':W0,
'for':"    for (; *q != 127 && '\\0' < *q && (u32)*q < o - sg; ) {\n      gs.insert(o -= *q, 1, ',');\n      if ('\\0' < q[1]) ++q;\n    }\n",
'brk':"    for (; ; ) {\n      if (*q == 127 || *q <= '\\0' || o - sg <= (u32)*q) break;\n      gs.insert(o -= *q, 1, ',');\n      if ('\\0' < q[1]) ++q;\n    }\n",
'goto':"    if (*q != 127 && '\\0' < *q && (u32)*q < o - sg) {\n      top:\n      gs.insert(o -= *q, 1, ',');\n      if ('\\0' < q[1]) ++q;\n      if (*q != 127 && '\\0' < *q && (u32)*q < o - sg) goto top;\n    }\n",
'got2':"    top:\n    if (*q != 127 && '\\0' < *q && (u32)*q < o - sg) {\n      gs.insert(o -= *q, 1, ',');\n      if ('\\0' < q[1]) ++q;\n      goto top;\n    }\n",
'do':"    if (*q != 127 && '\\0' < *q && (u32)*q < o - sg) do {\n      gs.insert(o -= *q, 1, ',');\n      if ('\\0' < q[1]) ++q;\n    } while (*q != 127 && '\\0' < *q && (u32)*q < o - sg);\n",
'cont':"    while (*q != 127 && '\\0' < *q && (u32)*q < o - sg) {\n      gs.insert(o -= *q, 1, ',');\n      if (q[1] <= '\\0') continue;\n      ++q;\n    }\n",
}
if __name__=='__main__':
  J=[(fp(J0,0,lambda t:R((W0,L[k]))(V[p](t))),p+k) for k in L for p in ('0','psg')]
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])
