import re
from pk8 import desc
from pw1 import F,add,run,S
F.clear(); a='00acdf3c'
s=re.sub(r'\n// as.*','',open(S+'/keep/fdf3c.cpp').read()); i=s.rindex('void f('); body=s[i:]; pre=s[:i]
print(body)
L=[]
bodies=[body]
m=re.search(r'default: dn\(t, o\);',body); assert m
dns=['dn(t, o);','{ if (unlikely(m->ty == 16) && m->a == 0 && m->id == (void*)t) m->er = 0; else if (likely(t->n != 0)) t->n->v5(o); }','dm(t, m, o);','dw(t, (Md_tw*)m, o);','{ Md_tw* w = (Md_tw*)o->m; if (unlikely(w->ty == 16) && !unlikely(w->a != 0) && w->id == (void*)t) w->er = 0; else if (likely(t->n != 0)) t->n->v5(o); }','dn((T*)t1, o);']
pre+='''static inline void dm(T* t, Md* m, Op* o) { if (unlikely(m->ty == 16) && !unlikely(m->a != 0) && m->id == (void*)t) { m->er = 0; } else { if (likely(t->n != 0)) t->n->v5(o); } }
static inline void dw(T* t, Md_tw* m, Op* o) { if (unlikely(m->ty == 16) && !unlikely(m->a != 0) && m->id == (void*)t) { m->er = 0; } else { if (likely(t->n != 0)) t->n->v5(o); } }
'''
sw=['switch (m->ty)','u32 ty = m->ty; switch (ty)','int ty = m->ty; switch (ty)','switch ((int)m->ty)','switch (((Md_tw*)m)->ty)','const u32 ty = m->ty; switch (ty)','switch (((volatile Md*)m)->ty)']
ch=['m->a == 0','((Md_tw*)m)->a == 0','0 == m->a','!m->a','(u32)m->a == 0']
zs=['m->er = 0;','m->er = (u32)m->a;','((Md_tw*)m)->er = 0;']
p16=re.search(r'case 16: \{.*?break; \}',body)[0]; print(p16)
b16=[p16]+['case 16: { X* x = m->x; if (mine(t, m)) { m->er = 0; break; }'+p16.split('break; }',1)[1] if 0 else p16.replace('if (m->a == 0 && m->id == (void*)t)',z) for z in ('if (mine(t, m))','if (mine(t, (Md*)(Md_tw*)m))','if (((Md_tw*)m)->a == 0 && m->id == (void*)t)','if (!m->a && (u32)m->id == (u32)t)','if (m->a == 0 && ((Md_tw*)m)->id == (void*)t)')]
for d in dns:
  for w in sw:
    for z in zs:
      for b in b16:
        y=body.replace(p16,b.replace('m->er = 0;',z,1)).replace('default: dn(t, o);','default: '+d)
        if w.startswith('switch'): y=y.replace('switch (m->ty)',w,1)
        else: y=y.replace('switch (m->ty)',w,1)
        L.append(pre+y)
print(len(L)); add(a,L); run(1100)
