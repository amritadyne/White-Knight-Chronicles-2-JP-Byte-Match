import pz5,re
from pz5 import *
F.clear()
base=open(S+'/../scratchpad/keep/f85a8.cpp').read() if 0 else open(S+'/keep/f85a8.cpp').read()
base=re.sub(r'\n// as.*','',base); open(S+'/keep/f85a8.cpp','w').write(base)
i=base.index('int f('); H=base[:i]; body=base[i:]
def sub(t,m):
    for x,y in m: t=re.sub(x,y,t)
    return t
inner=body[body.index('{')+1:]
inner=inner.replace('const char* q = s; char* p = d;','').replace('char* e = d + 256;','').replace('char* e = p + 256;','').replace('char* p = d->a;','').replace('char* e = d->a + 256;','')
inner=re.sub(r'const char\* q = s;','',inner); inner=inner.replace('(const char*)s','s')
V=[]
IN='struct In { const char* p; In(const char* s) : p(s) {} }; struct Ou { char* p; char* b; char* e; Ou(char* d) : p(d), b(d), e(d + 256) {} }; struct Oe { char* p; char* e; Oe(char* d) : p(d), e(d + 256) {} };\n'
def alt(iq,ip,ie,idd,pre,T_s=False):
    t=re.sub(r'\bq\b',iq,inner); t=re.sub(r'(?<![\w.])p\b',ip,t); t=re.sub(r'(?<![\w.])e\b(?!\w)',ie,t); t=t.replace('d->a',idd)
    if T_s: t=t.replace('s[','%s['%iq)
    return H+IN+'int f(const char* s, char* d) { '+pre+t
for T_s in (0,1):
  for pre,iq,ip,ie,dd in (('In i(s); Ou o(d);','i.p','o.p','o.e','o.b'),('In i(s); Ou o(d);','i.p','o.p','o.e','d'),('In i(s); Oe o(d);','i.p','o.p','o.e','d'),('Ou o(d); In i(s);','i.p','o.p','o.e','d'),
     ('const char* i_[1] = { s }; char* o_[1] = { d }; char* e = d + 256;','i_[0]','o_[0]','e','d'),('u32 q = (u32)s; u32 p = (u32)d; u32 e = (u32)d + 256;','((const char*)q)','((char*)p)','((char*)e)','d')):
    V.append(alt(iq,ip,ie,dd,pre,T_s))
print(V[0][len(H):][:1500])
def vt(t): return t
if __name__=='__main__':
    add(a,V); run(100)
