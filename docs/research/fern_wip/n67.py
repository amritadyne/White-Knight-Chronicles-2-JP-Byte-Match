from n65 import *
s=open(S+'/ty/00bde764_038.cpp').read().replace('((P*)(u32)h)->he()','p->he()'); J=[]
i0=s.index('  int init('); i1=s.index('return 1; }',i0)+11; ini=s[i0:i1]
print(s[s.index('extern "C" int fn'):][:160])
body=ini[ini.index('{'):]
pre={'m':'%s','ref':'%s','cp':'%s'}
def mem(b,v): return re.sub(r'(?<![\w>.])(a|tag|ff|cnt|w)(?= =|\)| \))',v+r'\1',b).replace('|| a)','|| %sa)'%v).replace('!a)','!%sa)'%v)
I=[('  int init(const Cfg* c) '+body,'p->Pb::init(c)'),
('  int init(const Cfg* c) '+body.replace('{','{ Pb* t = this; ',1).replace('{ Pb','{ Pb',1),'p->Pb::init(c)'),
('  int init(const Cfg* c) '+mem(body,'t->').replace('{','{ Pb* t = this; ',1),'p->Pb::init(c)'),
('  int init(const Cfg* c) '+mem(body,'t.').replace('{','{ Pb& t = *this; ',1),'p->Pb::init(c)'),
('  static int ini(Pb& t, const Cfg* c) '+mem(body,'t.'),'Pb::ini(*p, c)'),
('  static int ini(Pb* t, const Cfg* c) '+mem(body,'t->'),'Pb::ini(p, c)'),
('  static int ini(void* v, const Cfg* c) '+mem(body,'t->').replace('{','{ Pb* t = (Pb*)v; ',1),'Pb::ini(p, c)'),
('  static int ini(int v, const Cfg* c) '+mem(body,'t->').replace('{','{ Pb* t = (Pb*)v; ',1),'Pb::ini((int)p, c)'),
('  int set(const Cfg* c) { tag = c->tag; ff = 0; cnt = c->n; w = (u32)c->w; return 1; } int init(const Cfg* c) '+re.sub(r'tag = .*','return set(c); }',body),'p->Pb::init(c)'),
('  int set(const Cfg* c) { tag = c->tag; ff = 0; cnt = c->n; w = (u32)c->w; return 1; } int al(const Cfg* c) { a = (Rec*)fn_0002b9a0(K(c->tag), c->n * 112 & ~15, 0); return a != 0; } int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext && !al(c)) return 0; return set(c); }','p->Pb::init(c)'),
('  int set(const Cfg* c) { tag = c->tag; ff = 0; cnt = c->n; w = (u32)c->w; return 1; } int al(const Cfg* c) { a = (Rec*)fn_0002b9a0(K(c->tag), c->n * 112 & ~15, 0); return a != 0; } int init(const Cfg* c) { if (c->n == 0 || a) return 0; if (c->ext) { if (!al(c)) return 0; } return set(c); }','p->Pb::init(c)')]
HE=['p->he()','q->he()','he3(p)','p->hh()','p->hr()','((const P&)*p).he()','(p->b_ == 0 && p->c_ == 0)','p2->he()']
for ii,(iv,call) in enumerate(I):
  for hi,he in enumerate(HE):
    for nd in range(4):
      y=s.replace(ini,iv).replace('p->Pb::init(c)',call).replace('p->he()',he)
      y=y.replace('struct P : Pb {','struct P : Pb { bool hh() { return !(b_ || c_); } bool hr() const { const P* t = this; return !(t->b_ || t->c_); }').replace('#define KILL','static inline bool he3(P* t) { return !(t->b_ || t->c_); }\n#define KILL')
      y=y.replace('P* p = q;',['P* p = q; P* p2 = p;','P* p = q; Pb* p2_ = p; P* p2 = (P*)p2_;','P* p = q; P* p2 = q;','P* p2 = q; P* p = p2;'][nd])
      J.append((y,(ii,hi,nd)))
def g(t):
    k,(x,n)=t; q=swd.compf('fn_00bde764',k,x,['-O2','-fno-exceptions','-fpermissive'])
    if q=='x': return (9999,n,k,'','')
    b=[re.search(r'\((r\d+)\)',y)[1] for y in q[1] if re.match(r'lwz r\d+,28\(r',y)][:1]; c=[re.search(r'\((r\d+)\)',y)[1] for y in q[1] if re.match(r'stw r\d+,4\(r',y)][:1]
    return (bat.sc(T,q[1]),n,k,b,c)
R=sorted(ThreadPool(3).map(g,list(enumerate(J)))); print(len(J),*R[:6],sep='\n'); print(sum(r[0]==9999 for r in R),swd.ERR[:1])
print('diff base',[r for r in R if r[3]!=r[4]][:5])
open(S+'/bdi.cpp','w').write(J[R[0][2]][0])
