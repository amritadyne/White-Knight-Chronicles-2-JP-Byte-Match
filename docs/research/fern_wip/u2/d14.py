exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
t=''.join(l for l in open(S+'/keep/hj_00a86f7c.cpp') if l[0]!='#' and not l.startswith('//'))
i=t.index('int f(int k'); h,b=t[:i],t[i:]; b=b[b.index('{')+1:b.rindex('}')]
I0=h[h.index('static inline void ins('):]
O=[]
for ins in ('Nd* x = n->m_0; s->m_4 = n; s->m_0 = x; x->m_4 = s; s->m_4->m_0 = s;','s->m_4 = n; Nd* x = n->m_0; s->m_0 = x; x->m_4 = s; s->m_4->m_0 = s;','Nd* x = n->m_0; s->m_0 = x; s->m_4 = n; x->m_4 = s; n->m_0 = s;','Nd* x = n->m_0; s->m_4 = n; s->m_0 = x; x->m_4 = s; n->m_0 = s;','s->m_0 = n->m_0; s->m_4 = n; s->m_0->m_4 = s; s->m_4->m_0 = s;','Nd* x = n->m_0; x->m_4 = s; s->m_0 = x; s->m_4 = n; n->m_0 = s;','s->m_4 = n; s->m_0 = n->m_0; n->m_0->m_4 = s; n->m_0 = s;','s->m_4 = n; s->m_0 = n->m_0; s->m_0->m_4 = s; s->m_4->m_0 = s;'):
 for iu in (0,1,2):
  for mc in ('fn_00bc8580(&s->m_56, &g_01534c14_.m_92, 96);','memcpy(&s->m_56, &g_01534c14_.m_92, 96);','__builtin_memcpy(&s->m_56, &g_01534c14_.m_92, 96);'):
   for gd in (0,1):
    for rt in ('void*','void'):
     h2=h.replace(I0,'static inline void ins(Nd* s, Nd* n) { '+ins+' }\n')+'extern "C" %s fn_00bc8580(void*, const void*, u32);\n'%rt
     if gd: h2=h2.replace('Gp g_01534c14_;','Gp g_01534c14_ = {1};')
     b2=b.replace('s->m_56 = g_01534c14_.m_92;',mc)
     if iu==1: b2=b2.replace('ins(s, &g_01534c14_.m_4);','Nd* l = &g_01534c14_.m_4; ins(s, l);')
     if iu==2: b2=b2.replace('ins(s, &g_01534c14_.m_4);','ins(s, (Nd*)((char*)&g_01534c14_ + 4));')
     O.append((h2,b2))
G('00a86f7c','int k, int x','ii',O,'int',w=1500)
