import os,re,sys; S=os.environ['S']; sys.argv=['x','none']; exec(open(S+'/n231.py').read().replace("if __name__=='__main__': go5","if 0: go5"))
THS=(1,);AIS=(0,);TDS=(1,);v=V[-1]
def mv(v,k,before):
  L=v.split('\n'); i=[n for n,l in enumerate(L) if l.startswith('struct %s_X'%k)][0]; x=L.pop(i); j=[n for n,l in enumerate(L) if l.startswith('struct %s_X'%before)][0]; L.insert(j,x); return '\n'.join(L)
W=[]
ors=['p->m_c = c | p->m_c;','p->m_c = (int)p->m_c | c;','*(int*)&p->m_c |= c;','{ int m = c; m |= p->m_c; p->m_c = m; }']
v1=mv(mv(v,'Cc','Ng'),'Vb','Cc')
v2=mv(mv(v,'Cc','Cb'),'Vb','Cc')
for x in (v,v1,v2):
  for o in ors: W.append(x.replace(ors[0],o))
c5='(Fc_X*)&uf_X<Cc_X>(*l, g_0157f46c, g_0157f468)'; assert c5 in v
W.append(v.replace(c5,'(Fc_X*)(Vb_X*)&uf_X<Cc_X>(*l, g_0157f46c, g_0157f468)'))
W.append(v.replace(c5,'(Fc_X*)&uf_X<Vb_X>(*l, g_0157f46c, g_0157f468)').replace('virtual ~Vb_X(); };','virtual ~Vb_X(); static sz cat(const Fc_X** p = 0); };').replace('template <class F>','sz Vb_X::cat(const Fc_X** p) { if (p != 0 && *p == 0) *p = new Cc_X; return 2; }\ntemplate <class F>'))
go5('00bb75f4','_Z10f_XRK11Lf_XiP11Li_XPK11Lc_X',W)
