exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
for gd in ('extern "C" { extern Gd g_0153abe0_; }','Gd g_0153abe0_ = {{1}};','Gd g_0153abe0_ = {1};'):
 for st in ('struct Dv { int m_0; char z[596]; }; struct Gd { char z[8]; Dv m_8[16]; u8 m_9608[16]; };','struct Dv { int m_0; char z[596]; }; struct Gd { int z, z1; Dv m_8[16]; char m_9608[16]; };'):
  for a in ('stub','fn'):
   for b in ('i','(int)i'):
    for ms in ('fn_00bc80a0(&g_0153abe0_.m_8[i], 0, 600);','Dv* d = &g_0153abe0_.m_8[i]; fn_00bc80a0(d, 0, 600);','fn_00bc80a0(&g_0153abe0_.m_8[i], 0, sizeof(Dv));'):
     for ob in ('if (i <= 15) if (fn_00aabb8c(i, 0)) { X }','if (i > 15) return; if (!fn_00aabb8c(i, 0)) return; X','if (i <= 15 && fn_00aabb8c(i, 0)) { X }'):
      for rt in ('void','void*'):
       O.append((st+gd+'\n'+(stub('void','stub_00aac0d0','int') if a=='stub' else 'extern "C" void fn_00aac0d0(int);\n')+'extern "C" { int fn_00aabb8c(int, const char*); %s fn_00bc80a0(void*, int, u32); }\n'%rt,ob.replace('X',a+'_00aac0d0(i); '+ms+' g_0153abe0_.m_8[i].m_0 = -1; g_0153abe0_.m_9608[i] = 0;')))
G('00aac1c4','u32 i','j',O,w=600)
O=[]
CP=['static inline void cp(char* o, const char* s) { if (*s == \'/\') *o++ = *s++; while (*s && *s != \'/\') *o++ = *s++; *o = 0; }\n','static inline const char* cp(char* o, const char* s) { if (*s == \'/\') { *o++ = \'/\'; s++; } while (*s != 0 && *s != \'/\') { *o++ = *s++; } *o = 0; return s; }\n','static inline void cp(char* o, const char* s) { if (*s == \'/\') { *o = *s; s++; o++; } for (; *s; s++, o++) { if (*s == \'/\') break; *o = *s; } *o = 0; }\n','static inline void cp(char* o, const char* s) { if (*s == \'/\') { *o++ = *s++; } for (;;) { char c = *s; if (c == 0 || c == \'/\') break; *o++ = c; s++; } *o = 0; }\n']
for c in CP:
 for n in (512,520,516):
  for k in ('cp(b, s);','char* o = b; cp(o, s);','cp(b, p);','s = cp(b, s);','INL'):
   for aa in ('fn','stub'):
    for pr in ('const char* p = s; ',''):
     if 's = cp' in k and 'const char* cp' not in c: continue
     kk=k
     if k=='INL': kk='char* o = b; '+c[c.index('{')+1:c.rindex('}')].replace('return s;','')
     if 'p)' in k and not pr: continue
     if pr: kk=kk.replace('*s','*p').replace('s++','p++')
     O.append((c+(stub('void','stub_00aac4b0','int, const char*') if aa=='stub' else 'extern "C" void fn_00aac4b0(int, const char*);\n')+'extern "C" { int fn_00aabb8c(int, const char*); void fn_00aabc3c(int, const char*); }\n','if (fn_00aabb8c(d, "SetDevicePrefDir")) { char b[%d]; %s%s fn_00aabc3c(d, b); %s_00aac4b0(d, %s); }'%(n,pr,kk,aa,'p' if pr and 'INL'==k else 's')))
G('00aac5b8','int d, const char* s','iPKc',O,w=1100)
O=[]
E3="extern int g_0141c3d0_[]; extern void *g_014324a8_[]; extern const char* g_014324b0_[]; extern \"C\" { void fn_00ab5c10(void*, const char*, int, const char*, ...); int fn_00aacba8(); }\n"
for gd in ('extern "C" { extern Gx g_0153abd0_; }','Gx g_0153abd0_ = {1};'):
 for ty in ('int m_8;','u32 m_8;'):
  for lp in ('int id = fn_00aacba8(); for (int i = 0; i < G.m_8; i++) if (G.m_4[i].m_0 == id) return &G.m_4[i]; return &G.m_4[G.m_12];','int id = fn_00aacba8(); int i; for (i = 0; i < G.m_8; i++) if (G.m_4[i].m_0 == id) return G.m_4 + i; return G.m_4 + G.m_12;','int id = fn_00aacba8(); for (int i = 0; i < G.m_8; i++) { Ct* c = &G.m_4[i]; if (c->m_0 == id) return c; } return &G.m_4[G.m_12];','int id = fn_00aacba8(); Ct* c = G.m_4; for (int i = 0; i < G.m_8; i++, c++) if (c->m_0 == id) return c; return &G.m_4[G.m_12];','int id = fn_00aacba8(); int i; for (i = 0; i < G.m_8; i++) if (G.m_4[i].m_0 == id) break; if (i >= G.m_8) i = G.m_12; return &G.m_4[i];'):
   for m in ('if (c->m_12 <= 0) { E return 0; } c->m_12--; return 1;','if (c->m_12 > 0) { c->m_12--; return 1; } E return 0;'):
    for idt in ('int','u32','s64'):
     O.append((DL+E3.replace('int fn_00aacba8',idt+' fn_00aacba8')+'struct Ct { int m_0, m_4, m_8, m_12; }; struct Gx { int z; Ct* m_4; %s int m_12; }; '%ty+gd+'\nstatic inline Ct* fc() { '+lp.replace('G.','g_0153abd0_.').replace('int id','%s id'%idt)+' }\n','Ct* c = fc(); '+m.replace('E','if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/filectxt.c", 269, "\'%sPopContext\' context stack underflow\\n", g_014324b0_[0]);')))
G('00aa9c3c','','v',O,'int',w=1100)
