exec(open(__import__('os').environ['S']+'/u2/j3.py').read().split("go('00a43094'")[0])
b=O[0][1]; h=O[0][0]
O=[]
for pt in ('void**','u32*','char**'):
 for w in ('static inline u32 al(%s p, u32 n) { return fn_00a40024(p, n); }\n','static inline u32 al(%s p, u32 n) { u32 r = fn_00a40024(p, n); return r; }\n','static inline u32 al(%s& p, u32 n) { return fn_00a40024(&p, n); }\n'):
  O.append((h+w%pt.replace('*&','&') if '&' not in w else h+w%pt[:-1],re.sub(r'fn_00a40024\(&',"al(" if '& p' in w else 'al((%s)&'%pt,b)) )
import re
O=[]
for pt in ('void**','u32*'):
  O.append((h.replace('void*, u32','%s, u32'%pt),b.replace('(&g','((%s)&g'%pt)))
  O.append((h+'static inline u32 al(%s p, u32 n) { return fn_00a40024(p, n); }\n'%pt,b.replace('fn_00a40024(&g','al((%s)&g'%pt)))
O.append((h.replace('void*, u32','int, u32'),b.replace('(&g','((int)&g')))
O.append((h.replace('void*, u32','u64, u32'),b.replace('(&g','((u32)&g')))
hx=h.replace('Bk g_','int g_').replace('g_015346b8_;','g_015346b8_[];')
def ix(m): 
  o=int(m[1]); return '((u8*)g_015346b8_)[%d]'%o if o in(8,48) else 'g_015346b8_[%d]'%(o//4)
O.append((hx,re.sub(r'g_015346b8_\.m_(\d+)',ix,b).replace('= b;','= (int)b;').replace('< r','')))
go('00a43094','u32 a, u32 n, u32 k, void* b','jjjPv',O,'u32',1500)
