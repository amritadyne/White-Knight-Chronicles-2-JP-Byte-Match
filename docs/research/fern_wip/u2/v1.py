exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
import sys
AS='extern "C" { int strcmp(const char*, const char*) __asm__("fn_00bc97a0"); char* strcpy(char*, const char*) __asm__("fn_00bc87a0"); unsigned long strlen(const char*) __asm__("fn_00bc8710"); char* strrchr(const char*, int) __asm__("fn_00bcb6a0"); int sprintf(char*, const char*, ...) __asm__("fn_00bc8890"); }\n'
for a,s1,s2,x,y in (('00ab5ce4','stub_00ab57b0','stub_00ab556c','"="','"\\t "'),('00aa59b8','stub_00aa5934','stub_00aa56f0','"="','"\\t "')):
  H=AS+stub('const char*',s1,'const char*, char*')+stub('const char*',s2,'const char*, char*, const char*, const char*')
  O=['char b[1024]; char c[1024]; if (&s) { const char* p = &s; for (;;) { p = %s(p, b); if (!*p && !b[0]) break; const char* v = %s(b, c, %s, %s); if (strcmp(c, k) == 0) { strcpy(o, v); return 1; } } } return 0;'%(s1,s2,x,y),'char b[1024]; char c[1024]; if (&s) { const char* p = &s; while ((p = %s(p, b)), *p || b[0]) { const char* v = %s(b, c, %s, %s); if (!strcmp(c, k)) { strcpy(o, v); return 1; } } } return 0;'%(s1,s2,x,y)]
  E(a,'const char& s, const char* k, char* o','RKcPS_Pc',O,'int'); E(a,'const char* s, const char* k, char* o','PKcS0_Pc',[o.replace('&s','s') for o in O],'int')
for a,s2 in (('00aa5934','stub_00aa56f0'),('00ab57b0','stub_00ab556c')):
  H=stub('const char*',s2,'const char*, char&, const char*, const char*')
  Y=', ";\\n", "\\r\\t "'
  E(a,'const char* s, char& o','PKcRc',['do { s = %s(s, o%s); } while (*s && !o); return s;'%(s2,Y)],'const char*')
  H=stub('const char*',s2,'const char*, char*, u32, u32')
  E(a,'const char* s, char* o','PKcPc',['do { s = %s(s, o, (u32)";\\n", (u32)"\\r\\t "); } while (*s && !*o); return s;'%(s2)],'const char*')
  H=stub('const char*',s2,'const char*, char*, const char*, const char*')
  E(a,'const char* s, char* o','PKcPc',['const char* d = ";\\n"; const char* e = "\\r\\t "; do { s = %s(s, o, &d[0], &e[0]); } while (*s && !*o); return s;'%(s2),'static const char d[] = ";\\n"; static const char e[] = "\\r\\t "; do { s = %s(s, o, d, e); } while (*s && !*o); return s;'%s2],'const char*')
# mount name / pref dir
H=AS+'struct Dy { char z[28]; char m_28[256]; char m_284[256]; }; extern "C" { Dy* fn_00aabb8c(int, const char*); void fn_00ab515c(char*, const char*, int); void fn_00ab53a8(char*, const char*, int); }\n'+stub('Dy*','stub_00aabb8c','int, const char*')
for a,n,m,g in (('00aac4b0','SetDevicePrefDir','m_284','fn_'),('00aabc3c','SetDeviceMountName','m_28','stub_')):
  E(a,'int d, const char* s','iPKc',['Dy* p = %s00aabb8c(d, "%s"); if (p) { fn_00ab515c(p->%s, "", 256); if (*s && *s != \'/\') fn_00ab53a8(p->%s, "/", 256); fn_00ab53a8(p->%s, s, 256); int n = strlen(p->m_284); if (n > 1) { char* e = p->m_284 + n - 1; if (*e == \'/\') *e = 0; } }'%(g,n,m,m,m),'Dy* p = %s00aabb8c(d, "%s"); if (!p) return; fn_00ab515c(p->%s, "", 256); if (*s && *s != \'/\') fn_00ab53a8(p->%s, "/", 256); fn_00ab53a8(p->%s, s, 256); int n = strlen(p->m_284); if (n > 1 && p->m_284[n - 1] == \'/\') p->m_284[n - 1] = 0;'%(g,n,m,m,m)])
# log fn
for a,h in (('00aa5d44','fn_00aa5b28'),('00ab5c10','fn_00ab5b60')):
  H=AS+'typedef __builtin_va_list va_list; extern "C" int fn_01056944(char*, const char*, va_list);\n'+'static __attribute__((noinline)) void stub(const char*, ...) { __asm__ volatile ("" : : : "memory"); }\n'.replace('stub(','stub_'+h[3:]+'(')
  O=[]
  for q in ('const char* e = strrchr(s, \'/\'); if (e) s = e + 1; char c[1024]; sprintf(c, "%s %s(%d) : %s", p, s, n, m); ','char b[1024]; char c[1024]; const char* e = strrchr(s, \'/\'); sprintf(c, "%s %s(%d) : %s", p, e ? e + 1 : s, n, m); ','char b[1024]; char c[1024]; const char* e = strrchr(s, \'/\'); if (e) s = e + 1; sprintf(c, "%s %s(%d) : %s", p, s, n, m); '):
    O.append(q+('' if 'char b' in q else 'char b[1024]; ')+'va_list v; __builtin_va_start(v, m); fn_01056944(b, c, v); stub_%s(b);'%h[3:])
  E(a,'const char* p, const char* s, int n, const char* m, ...','PKcS0_iS0_z',O)
# 1fd0/1d34
g=open(S+'/gm/u2_00ab1b70.cpp').read(); g=g.replace('#include "wkc2.h"\n',''); H=g[:g.index('\nint f(')]+'\n'+stub('int','stub_00ab1c5c','char*, char*')
CP=re.search(r'int f\([^)]*\) \{ (.*?) int r =',g).group(1); print(CP)
R='q->m_16 = b; q->z = o; q->m_36 = 1; q->m_37 = 0;'
H=H.replace('char* m_16; char* m_20; int m_24','char* m_16; char* m_20; int m_24').replace('struct Rq { u64 a, b;','struct Rq { u64 a; u32 b0; char* m_12;')
E('00ab1fd0','void* p, char* o','PvPc',['int h, a; Rq t; char b[512]; char* c = b; __builtin_strcpy(b, ""); char k[544]; int r = stub_00ab18e4(p, &a, &h, c); if (r < 0) return r; if (stub_00ab1c5c(c, k) >= 0) return -201; Rq* q = &t; zr((u64*)q); t.m_12 = o; t.m_16 = b; t.m_36 = 1; t.m_37 = 0; return fn_00ab0ecc(h, a, 1, 10, q);','int h, a; Rq t; char b[512]; char* c = b; __builtin_strcpy(b, ""); char k[544]; int r = stub_00ab18e4(p, &a, &h, c); if (r >= 0) { r = -201; if (stub_00ab1c5c(c, k) < 0) { Rq* q = &t; zr((u64*)q); t.m_12 = o; t.m_16 = b; t.m_36 = 1; t.m_37 = 0; r = fn_00ab0ecc(h, a, 1, 10, q); } } return r;'],'int')
