import itertools,re,os; S=os.environ['S']; import fl
s=open(S+'/u2/last_00a5c9c4.cpp').read(); V=[]
st=s.index('static void __attr')
z0='v->m_104 = 0;'; assert z0 in s
for z in (z0,'*(Pj*)&v->m_104 = (Pj){0};','{ Pr z = { 0, 0 }; *(Pr*)&v->m_104 = z; }','{ Pr* q = (Pr*)&v->m_104; q->a = 0; q->b = 0; }','{ Pr* q = (Pr*)&v->m_104; q->b = 0; q->a = 0; }'):
 for t1 in ('',' throw()'):
  for ini in ('u64','K8','Pj'):
   for tt in ('(t)','(t != 0)'):
    for vv in ('const Vv* v_c','Vv* v_c'):
     v=s.replace(z0,z).replace('stub_00a5c778(void*) {','stub_00a5c778(void*)%s {'%t1).replace('if (t)','if '+tt).replace('const Vv* v_c',vv)
     if ini!='K8': v=v.replace('K8 (*m_20)',ini+' (*m_20)').replace('(*m_12)(void*, K8)','(*m_12)(void*, %s)'%ini).replace('K8 o =',ini+' o =').replace('struct Vt','struct Pj; struct Vt')
     V.append(v); V.append(re.sub(r'(\w+) o = (g_01354784_\.m_20\(g_01534a64_\.m_12, t\)); g_01354784_\.m_12\(g_01534a64_\.m_12, o\);',r'g_01354784_.m_12(g_01534a64_.m_12, \2);',v))
fl.fl('00a5c9c4',V)
s=open(S+'/u2/last_00a30948.cpp').read(); V=[]
o='a.c = c; c->m_1072 = 4; a.n = 1; a.k = 4;'; assert o in s
for p in itertools.permutations(('a.c = c;','a.k = 4;','a.n = 1;','c->m_1072 = 4;')):
 for th in ('',' throw()'):
  for tl in ('a.r = fn_00a2e6f8(x); a.u = c->m_1196;','{ u32 h = c->m_1196; } a.r = fn_00a2e6f8(x); a.u = c->m_1196;','a.u = c->m_1196; a.r = fn_00a2e6f8(x);'):
   for m in (0,1):
    v=s.replace(o,' '.join(p)).replace('u32 fn_00a2e6f8(u32);','u32 fn_00a2e6f8(u32)%s;'%th).replace('a.r = fn_00a2e6f8(x); a.u = c->m_1196;',tl)
    if m: v=v.replace('int m_1072;','volatile int m_1072;')
    V.append(v)
fl.fl('00a30948',V)
