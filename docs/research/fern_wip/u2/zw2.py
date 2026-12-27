from alt import *
def pt(s):
    V=[]
    for f in ('if (s->m_8 <= s->m_12)','if (s->m_8 <= (u32)s->m_12)'):
        x=re.sub(r'u32 m_0; (int|u32) m_4; u32 m_8; u32 m_12;',r'u32 m_0; \1 m_4; u32 m_8; char* m_12;',s)
        x=x.replace('s->m_8 <= s->m_12','s->m_8 <= (u32)s->m_12').replace('s->m_8 - s->m_12','s->m_8 - (u32)s->m_12')
        V.append(x); break
    V.append(re.sub(r'if \(s->m_8 - \(u32\)s->m_12 < ',r'if ((int)(s->m_8 - (u32)s->m_12) < (int)',V[0]))
    V.append(V[0].replace('u32 m_8; char','char* m_8; char').replace('s->m_8 <= (u32)s->m_12','s->m_8 <= s->m_12').replace('s->m_8 - (u32)s->m_12','(u32)(s->m_8 - s->m_12)'))
    return V
for a in ('00a4163c','00a4176c','00a4189c','00a41278','00a413ac','00a410f8'):
    try: run(a,pt(src(a)),500)
    except Exception as e: print(a,repr(e)[:200])
s=src('00a41c68'); s1=s.replace('u32 m_20, m_24;','u32 m_20; int m_24;'); run('00a41c68',[s1.replace('k > g_015346b8_.m_24','k > (u32)g_015346b8_.m_24'),s1,s.replace('int* m_16;','u32* m_16;'),s1.replace('int* m_16;','u32* m_16;')])
s=src('00a2fed8'); run('00a2fed8',[s.replace('int c)','void* c)').replace('._Z1fjji','._Z1fjjPv'),s.replace('int c)','void* c)').replace('._Z1fjji','._Z1fjjPv').replace('int (*m_60)','void (*m_60)')])
