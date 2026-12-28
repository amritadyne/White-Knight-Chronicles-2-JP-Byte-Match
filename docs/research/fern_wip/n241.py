import os,re,sys,itertools; S=os.environ['S']; exec(open(S+'/n239.py').read().split("R0=go5")[0])
g=W[65]; W=[g]
e='extern Id_X g_01552cc8, g_0157f540, g_01557118, g_0155711c, g_0157f46c;'; assert e in g
# facets with their static id / psave as template statics
W.append(g.replace('return *(const F*)pf;','return (const F&)*pf;'))
W.append(g.replace('sz i = id; const Fc_X* pf = (const Fc_X*)fn_00bb0b1c(&c, i);','sz i = id; const Fc_X* pf = fn_00bb0b1c(&c, i);'))
sw=lambda x:x.replace('struct Vb_X : Fc_X { Vb_X(u32 r = 0) : Fc_X(r) {} virtual ~Vb_X(); };\n','').replace(': Vb_X(r)',': Fc_X(r)').replace('struct Cc_X : Vb_X','struct Cc_X : Fc_X')
W.append(sw(g))
q=re.search(r'struct Cc_X : Vb_X .*\n',g).group(0)
W.append(g.replace(q,q.replace('void init(const Lf_X&) {}','void init(const Lf_X&) { }')))
W.append(g.replace(q,q.replace('Cc_X(const Lf_X& i, sz r = 0) : Vb_X(r) { init(i); }','Cc_X(const Lf_X&, sz r = 0) : Vb_X(r) { }')))
W.append(g.replace(q,q.replace('init(Lf_X("C"));','Lf_X("C");')))
W.append(g.replace(q,q.replace('init(Lf_X("C"));','const Lf_X& t = Lf_X("C"); init(t);')))
W.append(g.replace('init(Lf_X("C"))','init(Lf_X())').replace('Lf_X(const char* q) __asm__','Lf_X(const char* q = "C") __asm__'))
go5('00bb75f4','_Z10f_XRK11Lf_XiP11Li_XPK11Lc_X',W)
