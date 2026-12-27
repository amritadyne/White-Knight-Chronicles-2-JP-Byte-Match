from alt import *
q=open(S+'/gm/u2_00a413ac.cpp').read(); print(q[-900:]); q3=open(S+'/gm/u2_00a4176c.cpp').read()
s=src('00a4189c'); 
V=[]
for t in ('int fn_00a400ec(const void*, void*)','u32 fn_00a400ec(void*, void*)','void* fn_00a400ec(void*, void*)','u64 fn_00a400ec(void*, void*)'):
 for u in ('int fn_00a400d0(void*, int)','int fn_00a400d0(void*, s8)','void* fn_00a400d0(void*, int)'):
  x=pt_=re.sub(r'u32 m_8; u32 m_12;','u32 m_8; char* m_12;',s) if 'char* m_12' not in s else s
  x=re.sub(r'extern "C" \{ [^\n]*fn_00a400d0[^\n]*\}','extern "C" { %s; %s; }'%(u,t),x)
  x=x.replace('if (s->m_8 <= s->m_12)','if (s->m_8 <= (u32)s->m_12)')
  V.append(x); V.append(x.replace('s->m_12 += 1','s->m_12++')); V.append(x.replace('int r = -1; ','int r; r = -1; ')); V.append(x.replace('if (!s->m_12) ER(2) int r = -1;','if (!s->m_12) ER(2) u32 left = s->m_8 - (u32)s->m_12; if (left < 1) ER(8) int r = -1;'))
run('00a4189c',V,500)
s=src('00a3ddc8'); run('00a3ddc8',[s.replace('if (x && x != g_01533e90_.m_12)','if (x && !(x == g_01533e90_.m_12))'),s.replace('if (x && x != g_01533e90_.m_12) fn','void* y = g_01533e90_.m_12; if (x && x != y) fn'),s.replace('void* m_12; }','int m_12; }').replace('f(void* x)','f(int x)').replace('fPv','fi'),s.replace('void* m_12; }','u32 m_12; }').replace('f(void* x)','f(u32 x)').replace('fPv','fj'),s.replace('void* m_12; }','u32 m_12; }').replace('g_01533e90_.m_12)','(void*)g_01533e90_.m_12)').replace('g_01533e90_.m_12 = x','g_01533e90_.m_12 = (u32)x'),s.replace('void* m_12; }','u32 m_12; }').replace('!= g_01533e90_.m_12)','!= (void*)(u64)g_01533e90_.m_12)').replace('g_01533e90_.m_12 = x','g_01533e90_.m_12 = (u32)x'),s.replace('void* m_12; }','u32 m_12; }').replace('x != g_01533e90_.m_12)','(u32)x != g_01533e90_.m_12)').replace('g_01533e90_.m_12 = x','g_01533e90_.m_12 = (u32)x'),s.replace('void* m_12; }','int m_12; }').replace('x != g_01533e90_.m_12)','(int)x != g_01533e90_.m_12)').replace('g_01533e90_.m_12 = x','g_01533e90_.m_12 = (int)x')])
s=src('00a43938'); print(s[-60:]); run('00a43938',[s.replace('s + m','(const char*)(m + (u32)s)'),s.replace('s + m','(const char*)((u32)s + m)'),s.replace('s + m','&s[m]'),s.replace('const char* e = s + m;','const char* e = (const char*)m; e += (u32)s;'),s.replace('u32 m)','int m)').replace('PKcj','PKci'),s.replace('u32 m)','int m)').replace('PKcj','PKci').replace('s + m','(const char*)(m + (int)s)')])
s=src('00a3d320'); run('00a3d320',[s.replace('stub_00a3d0cc(int, int, int)','stub_00a3d0cc(int, u32, int)'),s.replace('stub_00a3d0cc(int, int, int)','stub_00a3d0cc(u32, u32, u32)').replace('int* o','u32* o').replace('void*, int*)','void*, u32*)').replace('Pi ','Pj ')])
s=src('00a3e0ac'); run('00a3e0ac',[s.replace('__builtin_memset(h, 0, 4);',x) for x in ('*h = 0;','*(int*)h = 0;','*(int __attribute__((may_alias))*)h = 0;','*(volatile int*)h = 0;')])
