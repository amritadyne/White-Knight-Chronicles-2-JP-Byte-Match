from rf1 import *
s=open(S+'/keep/cv_00a3224c.cpp').read()
o='fn_00a3cf08(&g_01531688_.m_1668[i], s->m_0[i].b | ((u64)s->m_0[i].a << 32));'; assert o in s
s=s.replace('const Cx* s = (const Cx*)s_c; ','').replace('s->m_1','((const Cx*)s_c)->m_1')
V=[]
IN={'':'', 'a':'static inline u64 q(const Pr* p) { return ((u64)p->a << 32) | p->b; }','b':'static inline u64 q(const u32* p) { return ((u64)p[0] << 32) | p[1]; }','c':'static inline u64 q(const Pr& p) { return ((u64)p.a << 32) | p.b; }','d':'static inline u64 q(const volatile u32* p) { u64 a = p[0]; return (a << 32) | p[1]; }','e':'static inline u64 q(Pr p) { return ((u64)p.a << 32) | p.b; }','g':'static inline u64 q(const void* v, int i) { const u32* p = (const u32*)((const char*)v + i * 8); return ((u64)p[0] << 32) | p[1]; }','h':'static inline u64 q(const void* v, int i) { const u32* p = (const u32*)v + i * 2; return ((u64)p[0] << 32) | p[1]; }','i':'static inline u64 q(const u32* v, int i) { return ((u64)v[i * 2] << 32) | v[i * 2 + 1]; }','j':'static inline u64 q(const u8* v, int i) { i *= 8; return ((u64)*(const u32*)(v + i) << 32) | *(const u32*)(v + i + 4); }','k':'static inline u64 q(const u8* v, int i) { const u32* p = (const u32*)&v[i * 8]; return ((u64)p[0] << 32) | p[1]; }'}
for sg in ('volatile Cx* s_c','const Cx* s_c','Cx* s_c','void* s_c','u32 s_c','const u8* s_c'):
 for k,fn in IN.items():
  for ty in ('const Pr*','const u32*','const u8*','const Cx*'):
   for ix in ('i','(u32)i'):
    if ty=='const Pr*': E={'':'((u64)t[%s].a << 32) | t[%s].b'%(ix,ix),'a':'q(&t[%s])'%ix,'b':'q((const u32*)&t[%s])'%ix,'c':'q(t[%s])'%ix,'d':'q((const u32*)(t + %s))'%ix,'e':'q(t[%s])'%ix,'g':'q(t, %s)'%ix,'h':'q(t, %s)'%ix}.get(k)
    elif ty=='const u32*': E={'':'((u64)t[%s * 2] << 32) | t[%s * 2 + 1]'%(ix,ix),'b':'q(t + %s * 2)'%ix,'d':'q(&t[%s * 2])'%ix,'i':'q(t, %s)'%ix}.get(k)
    elif ty=='const u8*': E={'j':'q(t, %s)'%ix,'k':'q(t, %s)'%ix,'b':'q((const u32*)(t + %s * 8))'%ix}.get(k)
    else: E={'':'((u64)t->m_0[%s].a << 32) | t->m_0[%s].b'%(ix,ix),'a':'q(&t->m_0[%s])'%ix,'c':'q(t->m_0[%s])'%ix,'e':'q(t->m_0[%s])'%ix,'d':'q(&t->m_0[%s].a)'%ix,'b':'q(&t->m_0[%s].a)'%ix}.get(k)
    if not E: continue
    for dst in ('&g_01531688_.m_1668[i]','d++'):
     v=s.replace('volatile Cx* s_c',sg).replace(o,'fn_00a3cf08(%s, %s);'%(dst,E)).replace('for (int i','%s t = (%s)s_c; %sfor (int i'%(ty,ty,'E16* d = g_01531688_.m_1668; ' if dst=='d++' else ''))
     V.append(v.replace('void f(',fn+'\nvoid f(',1))
print(len(V)); try2('00a3224c',V,900)
