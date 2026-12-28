import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n875 import *
def spn(m):
  def f(t):
    i=t.index('  u32 z;\n'); a,b=t[:i],t[i:]
    if m=='n': a+='  u32 m = n;\n'; b=re.sub(r'\bn\b','m',b)
    if m=='g': b=b.replace("if (sg)","if (*s == '+' || *s == '-')")
    return a+b
  return f
SP={'1':lambda t:spl(1)(t),
'uk':lambda t:spl(1)(R(("mchr_@(p, 'e', n)","mchr_@(p, 'e', n)"))(t)),
'n':ap(spl(1),spn('n')),'g':ap(spl(1),spn('g')),
'cn':lambda t: spl(1)(R(('    p = (char*)gs.cstr();\n    be = 0; af = 0; tr = 0;\n    n = gs.size();\n','    be = 0; af = 0; tr = 0;\n    n = gs.size();\n    p = (char*)gs.cstr();\n'))(t)),
'np':lambda t: spl(1)(R(('    p = (char*)gs.cstr();\n    be = 0; af = 0; tr = 0;\n','    p = (char*)gs.cstr();\n    tr = 0; af = 0; be = 0;\n'))(t)),
'at':lambda t: spl(1)(V['idx'](t)),
'ot':lambda t: spl(1)(R(('u32 o = cspn_@(gs.cstr(), pt);','u32 o; o = cspn_@(gs.cstr(), pt);'))(t)),
'oi':lambda t: spl(1)(R(('u32 o = cspn_@(gs.cstr(), pt);','int o = cspn_@(gs.cstr(), pt);'))(t)),
'qc':lambda t: spl(1)(R(('(u32)*q < o - sg','o - sg > (u32)*q'))(t)),
'ox':lambda t: spl(1)(R(('gs.cstr(), pt);','&gs.at(0), pt);'))(t)),
}
if __name__=='__main__':
  J=[(fp(OA,n,lambda t:SP[k](V[s](t))),'%s%s,%d'%(k,s,n)) for k in SP for s in ('0','psg') for n in (25,31)]
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r][:30]);open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])
