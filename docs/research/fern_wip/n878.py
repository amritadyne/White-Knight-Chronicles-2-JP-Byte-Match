import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n877 import *
# keep the loop from being hoisted: ways that leave no code; and orders of q
HD="    const char* q = g.cstr();\n    u32 o = cspn_@(gs.cstr(), pt);\n"
OU="if (*g.cstr() != 127 && '\\0' < *g.cstr()) {"
Y={
'0':R(),
'oq':R((HD,"    u32 o = cspn_@(gs.cstr(), pt);\n    const char* q = g.cstr();\n")),
'qo':R(('  '+OU,'  const char* q = g.cstr();\n  '+OU),(HD,"    u32 o = cspn_@(gs.cstr(), pt);\n")),
'qq':R(('  '+OU,"  const char* q = g.cstr();\n  if (*q != 127 && '\\0' < *q) {"),(HD,"    u32 o = cspn_@(gs.cstr(), pt);\n")),
'q3':R((HD,"    const char* q;\n    u32 o = cspn_@(gs.cstr(), pt);\n    q = g.cstr();\n")),
'at':R((HD,"    const char* q = &g.at(0);\n    u32 o = cspn_@(gs.cstr(), pt);\n")),
'c1':R((HD,HD.replace("cspn_@(","cspn_@(").replace('u32 o','const u32 o0')+"    u32 o = o0;\n")),
}
if __name__=='__main__':
  J=[]
  for y in Y:
   for x in ('lab','0'):
    for m in (0,1,3):
     try: J.append((fp(OA,31,lambda t:X[x](spl(m)(Y[y](V['psg'](t))))),'%s/%s/%d'%(y,x,m)))
     except AssertionError: print('A',y,x)
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r]);open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])
