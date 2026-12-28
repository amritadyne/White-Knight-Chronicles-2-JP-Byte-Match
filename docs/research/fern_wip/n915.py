import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n914 import *
def b2(*x,opt=O2,c=B): return base(LI,RR['mp'],*x,opt=opt,c=c)
HP='static inline It ene(Bs<E>& b) { return It(b.my() + b.m_n); }\nstatic inline It enc(Bs<E>& b) { return It(b.my() + b.size()); }\nstatic inline It beg(Bs<E>& b) { return It(b.my()); }\nstruct Mw_A {'
def hp(*a): return ap(rp(('struct Mw_A {',HP)),*a)
BG=lambda t:re.sub(r'(It\()?\b(v|sg|sy)\.IB(?(1)\))',r'beg(\2)',t)
E2={'0':rp(),'e':hp(rp((OE,'ene(v) - fd'))),'c':hp(rp((OE,'enc(v) - fd'))),
'eb':hp(rp((OE,'ene(v) - fd')),BG),
'b':hp(rp((OE,'It(v.IB) + v.size() - fd')),BG),
'b2':hp(rp((OE,'It(v.IB) + (v.size() - fd)')),BG),
'ei':hp(rp((OE,'ene(v) - (int)fd'))),
'er':hp(rp(('d = put(d, '+OE+', fd)','It e_ = ene(v); d = put(d, e_ - fd, fd)'))),
}
V8="case 'v': n += v.size() + (0 < fd ? 1 : 0) + (v.size() <= fd ? fd - v.size() + 1 : 0); break;"
C8={'0':rp(),'a':rp((V8,V8.replace('v.size() + (0 < fd ? 1 : 0)','(v.size() + (0 < fd ? 1 : 0))'))),'b':rp((V8,"case 'v': n += v.size(); if (0 < fd) ++n; if (v.size() <= fd) n += fd - v.size() + 1; break;")),
'c':rp(("n += sy.size()","n = n + sy.size()"),("n += sg.size()","n = n + sg.size()")),'d':rp(("  for (k = 0; k < 4; ++k) switch (pt.f[k]) {\n    case '$': n += sy.size(); break;\n    case '+': n += sg.size(); break;","  for (k = 0; k < 4; ++k) switch (pt.f[k]) {\n    case '+': n += sg.size(); break;\n    case '$': n += sy.size(); break;"))}
if __name__=='__main__':
  J=[(b2(E2[e],C8[c]),e+c) for e in E2 for c in C8]
  grp(ev(J,top=2))
