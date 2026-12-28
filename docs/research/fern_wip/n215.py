import os,sys; S=os.environ['S']; sys.argv=[sys.argv[0],'none']; exec(open(S+'/n212.py').read())
N='extern "C" void fn_00b900b0(void (*)()) throw();\nnamespace std { struct bad_alloc : exception { bad_alloc() throw() {} virtual ~bad_alloc() throw(); virtual const char* what() const throw(); }; }\nstatic inline void nm_X() { static const std::bad_alloc nomem; throw nomem; }\n'
A='void Li_X::add(Li_X* t, Fc_X* f, sz id) { Lk_X l(0); if (t->m_n <= id) { sz n = id + 1; if (n < 40) n = 40; Fc_X** v = (Fc_X**)fn_00ba0f5c(t->m_v, n * 4); if (v == 0) nm_X(); t->m_v = v; for (; t->m_n < n; ++t->m_n) t->m_v[t->m_n] = 0; } f->inc(); if (t->m_v[id] != 0) delete t->m_v[id]->dec(); t->m_v[id] = f; }'
I='Li_X* Li_X::ini() { Li_X* p = (Li_X*)fn_00bc00b0(); if (p == 0) { Lk_X l(0); p = (Li_X*)fn_00bc00b0(); if (p == 0) { @N p->m_c = 63; p->m_nm.assign("C"); g_01552cc0.cp = p; g_01552cc0.cp->inc(); new (&g_01552cc0.cl) Lc_X(g_01552cc0.cp); } } return p; }'



GS='struct Gs_X { u32 z[4]; Lc_X cl; Li_X* cp; }; extern Gs_X g_01552cc0; inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }\n'
su=[('Lc_X(const Lc_X& o);','Lc_X(Li_X* q) : p(q) {}'),('static void add(','static Li_X* ini(); static void add(')]
T='fn_00bb0bc8(p); p->m_c = 63; p->m_nm.assign("C"); g_01552cc0.cp = p; g_01552cc0.cp->inc(); new (&g_01552cc0.cl) Lc_X(g_01552cc0.cp);'
V=[]
W=lambda b:'Li_X* Li_X::ini() { '+b+' }'
V.append(W('Li_X* p = (Li_X*)fn_00bc00b0(); if (p == 0) { Lk_X l(0); p = (Li_X*)fn_00bc00b0(); if (p == 0) { Li_X* q = new Li_X; p = q; '+T+' } } return p;'))
V.append(W('Li_X* p = (Li_X*)fn_00bc00b0(); if (p != 0) return p; Lk_X l(0); p = (Li_X*)fn_00bc00b0(); if (p != 0) return p; p = new Li_X; '+T+' return p;'))
V.append(W('Li_X* p = (Li_X*)fn_00bc00b0(); if (p == 0) { Lk_X l(0); Li_X* q = (Li_X*)fn_00bc00b0(); if (q == 0) { q = new Li_X; '+T.replace('p->','q->').replace('(p)','(q)').replace('= p;','= q;')+' } p = q; } return p;'))
V.append(W('Li_X* p = (Li_X*)fn_00bc00b0(); if (p == 0) { Lk_X l(0); p = (Li_X*)fn_00bc00b0(); if (p == 0) { p = mk_X(); '+T+' } } return p;'))
V.append(W('Li_X* p = (Li_X*)fn_00bc00b0(); if (p == 0) { Lk_X l(0); p = (Li_X*)fn_00bc00b0(); if (p == 0) { sg_X(p = new Li_X); '+T.replace('fn_00bb0bc8(p); ','')+' } } return p;'))
V.append(W('Li_X* p = (Li_X*)fn_00bc00b0(); if (p == 0) { Lk_X l(0); p = (Li_X*)fn_00bc00b0(); if (p == 0) { fn_00bb0bc8(p = new Li_X); '+T.replace('fn_00bb0bc8(p); ','').replace('g_01552cc0.cp = p;','g_01552cc0.cp = p;')+' } } return p;').replace('Li_X* p = (Li_X*)fn_00bc00b0();','Li_X* p = gg_X();').replace('p = (Li_X*)fn_00bc00b0();','p = gg_X();'))
go('00bb204c','_ZN11Li_X3iniEv',['extern "C" void fn_00bb0bc8(void*);\n'+GS+'static inline Li_X* mk_X() { return new Li_X; } static inline void sg_X(Li_X* p) { fn_00bb0bc8(p); } static inline Li_X* gg_X() { return (Li_X*)fn_00bc00b0(); }\n'+v for v in V],sub=su)
