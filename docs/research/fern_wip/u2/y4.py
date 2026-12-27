exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
S9='struct Sn { char z[60]; char m_60[304]; s8 m_364[16]; }; extern "C" { Sn* fn_00a9c84c(int, const char*); void fn_00aa6e64(void*, int, int); }\n'
def CK(e,ty):
  out=[]
  for r in ('bool','int'):
    out.append('static inline %s ck(int i) { if ((u32)i > 3) { %s return 0; } return 1; }\n'%(r,e))
    out.append('static inline %s ck(int i) { if ((u32)i <= 3) return 1; %s return 0; }\n'%(r,e))
    out.append('static inline %s ck(int i) { if (i < 0 || i > 3) { %s return 0; } return 1; }\n'%(r,e))
  out.append('static inline int ck(int i) { if ((u32)i > 3) { %s return -1; } return i; }\n'%e)
  return out
def UU(q): return ['if (!ck(i)) return; '+q,'if (ck(i)) { %s }'%q]
e=EE('sgxsnd.c',1911,'out of bus index (%d)','i')
def go(a,sg,m,nm,e,qs,H0,tail=''):
  O=[]
  for c in CK(e,0):
    for q in qs:
      for u in UU(q):
        if '-1' in c: u=u.replace('if (!ck(i)) return;','if (ck(i) < 0) return;').replace('if (ck(i))','if (ck(i) >= 0)')
        O.append((H0+c,'Sn* s = fn_00a9c84c(id, "%s"); if (!s) return; '%nm+u))
        O.append((H0+c,'Sn* s = fn_00a9c84c(id, "%s"); if (s) { '%nm+u+' }'))
  return G(a,sg,m,O)
e=EE('sgxsnd.c',1996,'out of filter index (%d)','i')
h=DL+'struct Sn { char z[60]; char m_60[508]; s8 m_568[4]; } __attribute__((aligned(16))); extern "C" { Sn* fn_00a9c84c(int, const char*); void stub_00aa6dcc(void*, int); }\n'
e2=EE('sgxsnd.c',2039,'unknown fileter mode (%d)\\n','m')
go('00a9f080','int id, int i, int m','iii','SetFilterMode',e,('if ((u32)m > 4) { %s return; } s->m_568[i] = m; stub_00aa6dcc(s->m_60, i + 26);'%e2,'switch (m) { case 0: case 1: case 2: case 3: case 4: s->m_568[i] = m; stub_00aa6dcc(s->m_60, i + 26); break; default: %s }'%e2),h)
