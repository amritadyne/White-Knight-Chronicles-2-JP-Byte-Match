s0=open(__import__('os').environ['S']+'/u2/ri5.py').read(); exec(s0[:s0.index("for l in LP:")])
import re
h=h.replace('u16 m_8, m_10;','union { u32 m_8w; struct { u16 m_8, m_10; }; };').replace('m_4(0), m_12(0)','m_4(0), m_8w(0), m_12(0)')
h=re.sub(r'void\* operator new.*?void operator delete',r'void* operator new(__SIZE_TYPE__, void* p) { return p; } void operator delete',h)
h=h.replace('void* fn_00bcdc60(u64)','RT fn_00bcdc60(u64)')
LK=['b->m_28 = e + n; b->m_8 = a; b->m_32 = p->m_32; p->m_32 = e; b->m_0 = e; Bk* q = p->m_36; b->m_36 = q; if (q) q->m_40 = b; p->m_36 = b; b->m_40 = p; b->m_4 = b->m_0 - m_8 + m_4; b->m_10 = m_0; b->m_12 = n; m_20 += n; b->m_44 = this; m_16++;',
'b->m_28 = e + n; b->m_8 = a; b->m_32 = p->m_32; p->m_32 = e; b->m_0 = e; Bk* q = p->m_36; b->m_36 = q; if (q) q->m_40 = b; p->m_36 = b; b->m_40 = p; b->m_4 = b->m_0 - m_8 + m_4; b->m_10 = m_0; b->m_12 = n; b->m_44 = this; m_16++; m_20 += n;',
'b->m_28 = e + n; b->m_8 = a; b->m_32 = p->m_32; p->m_32 = e; b->m_0 = e; Bk* q = p->m_36; b->m_36 = q; if (q) q->m_40 = b; p->m_36 = b; b->m_40 = p; b->m_4 = b->m_0 - m_8 + m_4; b->m_10 = m_0; b->m_12 = n; m_20 += n; m_16++; b->m_44 = this;']
for rt,q in (('u64','u64 r = fn_00bcdc60(48); if (!r) return 0; Bk* b = new ((void*)r) Bk; '),('u64','u64 r = fn_00bcdc60(48); if (r == 0) return 0; Bk* b = new ((void*)(u32)r) Bk; '),('void*','void* r = fn_00bcdc60(48); if (!r) return 0; Bk* b = new (r) Bk; ')):
 for l in LP[1:]:
  for k in LK:
   for al in ('if (n & 15) n = (n & ~15) + 16;',):
    for g in (0,1):
     l2=l if not g else 'Bk* z = 0; '+l.replace('return 0;','goto o;')
     b='if (!m_24) return 0; '+q if not g else 'if (!m_24) { o: return 0; } '+q.replace('return 0;','goto o;')
     V.append(h.replace('RT',rt)+'Bk* Hp::al(u32 n, u32 a) { '+b+al+' '+(l if not g else l)[:].replace('LINK',k)+' }\n// as ._ZN2Hp2alEjj 00b32018\n')
try2(A,V,1500)
