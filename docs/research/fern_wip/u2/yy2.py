from alt import *
s=src('00a7bbc8'); V=[]
i=s.index('int r = stub_00a7bb04(b->m_60, b->m_56, n + 3);'); j=s.index('}',i)
for x in ('int r = stub_00a7bb04(b->m_60, b->m_56, n + 3); if (r < 0) { bad: return -1; } int k = n[1] - 48; if (k >= lim) goto bad; return r + (k * b->m_56 + b->m_48); ',
 'int r = stub_00a7bb04(b->m_60, b->m_56, n + 3); if (r >= 0) { int k = n[1] - 48; if (k < lim) return r + (k * b->m_56 + b->m_48); } return -1; ',
 'int r = stub_00a7bb04(b->m_60, b->m_56, n + 3); int k; if (r < 0 || (k = n[1] - 48) >= lim) return -1; return r + (k * b->m_56 + b->m_48); ',
 'int r = stub_00a7bb04(b->m_60, b->m_56, n + 3); if (r < 0 || n[1] - 48 >= lim) return -1; return r + ((n[1] - 48) * b->m_56 + b->m_48); '):
  V.append(s[:i]+x+s[j:]); V.append(V[-1].replace("n[2] == '.') {","n[2] == '.') { const char* q = n + 1;").replace('n[1] - 48','*q - 48'))
run('00a7bbc8',V,600)
s=src('00a7ee80').replace('extern int g_0143156c_[]','extern void* g_0143156c_[]').replace('fn_00aa5d44(int,','fn_00aa5d44(void*,')
run('00a7ee80',[s,s.replace('void* a, void* b)','int a, int b)').replace('PvS1_','ii').replace('void*, void*); }','int, int); }'),s.replace('int x, y, z;','int x; int y; int z;'),s.replace('fn_00a7ed18(k, y, a, b)','fn_00a7ed18(k, y, a, b)').replace('void* a, void* b)','void* a, int* b)').replace('PvS1_','PvPi').replace('int fn_00a7ed18(int, int, void*, void*)','int fn_00a7ed18(int, int, void*, int*)')],500)
s=src('00a7fe54')
V=[]
IN='struct Ln { void* m_0; void* m_4; int m_8, m_12; };\nstatic inline void li(Ln* l) { l->m_0 = l; l->m_4 = l; l->m_8 = -1; l->m_12 = 0; }\nstatic inline void li2(Ln* l) { l->m_4 = l; l->m_8 = -1; l->m_12 = 0; l->m_0 = l; }\nint f('
for t in ('void* k','u32 k','int k'):
 for q in ('li','li2',''):
  for r in (0,1):
   x=s.replace('int f(int k)','int f(%s)'%t).replace('_Z1fi','_Z1f'+{'v':'Pv','u':'j','i':'i'}[t[0]])
   if t!='int k': x=x.replace('fn_00aa5bb0(int,','fn_00aa5bb0(%s,'%t[:-2])
   if q: x=x.replace('int f(',IN).replace('g_01534ab0_.m_4 = &g_01534ab0_.m_4; g_01534ab0_.m_8 = &g_01534ab0_.m_4; g_01534ab0_.m_12 = -1; g_01534ab0_.m_16 = 0; ',q+'((Ln*)&g_01534ab0_.m_4); ')
   if r: x=x.replace(' g_01534ab0_.m_0 = 1;','').replace('g_01534ab0_.m_128 = -1;','g_01534ab0_.m_128 = -1; g_01534ab0_.m_0 = 1;')
   V.append(x)
run('00a7fe54',V,600)
s=src('00a7be34'); print(re.search(r'\{ if \(k >= 0.*',s)[0])
