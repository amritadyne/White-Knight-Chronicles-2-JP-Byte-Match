exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
SR='struct Vt { void* z[8]; void* (*m_32)(int); void* m_36; }; struct Fs { int z[4]; u8 m_16, m_17; int m_20, m_24; Vt* m_28; }; struct Gd { char z[60]; Fs* m_60; int m_64; }; extern "C" { extern Gd g_01534b84_; }\n'
E1='%s';er=EE('sgxfilestr.c',201,"'sgxFileStr%s' unknown file stream ID (%d)\\n",'n','h')
F=['if (h >= 0 && h <= g_01534b84_.m_64 - 1) { Fs* s = &g_01534b84_.m_60[h]; if (s->m_16) return s; } %s return 0;'%er,'if (h < 0 || h > g_01534b84_.m_64 - 1 || !g_01534b84_.m_60[h].m_16) { %s return 0; } return &g_01534b84_.m_60[h];'%er]
for f_ in F:
 for ty in ('void*','int','u32','char*'):
  for sg in ('int','void*'):
   for b in ('Fs* s = fs(h, "GetData"); if (s) { if (s->m_28->m_32) return s->m_28->m_32(s->m_20); } return 0;','Fs* s = fs(h, "GetData"); if (!s) return 0; if (!s->m_28->m_32) return 0; return s->m_28->m_32(s->m_20);','Fs* s = fs(h, "GetData"); if (!s || !s->m_28->m_32) return 0; return s->m_28->m_32(s->m_20);','Fs* s = fs(h, "GetData"); void* r = 0; if (s && s->m_28->m_32) r = s->m_28->m_32(s->m_20); return r;','Fs* s = fs(h, "GetData"); if (!s) return 0; FN g = s->m_28->m_32; if (g) return g(s->m_20); return 0;','Fs* s = fs(h, "GetData"); if (!s) return 0; return s->m_28->m_32 ? s->m_28->m_32(s->m_20) : 0;'):
    O.append((ty,DL+SR.replace('void* (*m_32)(int)','%s (*m_32)(%s)'%(ty,sg.replace('void*','int, int') if 0 else sg)).replace('int m_20,','%s m_20; int'%sg)+'typedef %s (*FN)(%s);\nstatic inline Fs* fs(int h, const char* n) { %s }\n'%(ty,sg,f_),b.replace('void* r','%s r'%ty)))
for ty in ('void*','int','u32','char*'): G('00a80fa4','int h','i',[(h,b) for t,h,b in O if t==ty],ty,w=700)
