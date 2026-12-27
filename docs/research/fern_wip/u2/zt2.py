exec(open(__import__('os').environ['S']+'/u2/f2.py').read())
VT='struct Vt { int z[11]; int (*m_44)(void*, int, int, int, %s*, %s*, int, const char*, u32); }; extern "C" { extern const Vt g_0135441c_; }\n'
# 57f30
O=[]
h='struct Ob { char z[21]; char m_21[17]; char m_38[32]; char m_70[32]; }; struct Qq { char z[148]; u32 m_148; }; extern "C" { extern int g_01534a5c_[]; }\n'+VT%('Ob','Ob')+stub('int','stub_00a43938','char*, int')+stub('Qq*','stub_00a59cc8','void*')
T='Qq* q = stub_00a59cc8(x); if (!q) return -27; if (q->m_148) return -26; q->m_148 = c; if (g_01534a5c_[0] == 1) return -24; return g_0135441c_.m_44(x, 1, 7, 102, o, o, 0, o->m_21, b);'
for a in ('if (!o) goto bad; if (stub_00a43938(o->m_38, 32) == 32) goto bad; if (stub_00a43938(o->m_70, 32) == 32) goto bad; '+T+' bad: return -21;',
 'if (!o) { bad: return -21; } if (stub_00a43938(o->m_38, 32) == 32) goto bad; if (stub_00a43938(o->m_70, 32) == 32) goto bad; '+T,
 'if (!o || stub_00a43938(o->m_38, 32) == 32 || stub_00a43938(o->m_70, 32) == 32) return -21; '+T,
 'if (!o) return -21; if (stub_00a43938(o->m_38, 32) == 32) return -21; if (stub_00a43938(o->m_70, 32) == 32) return -21; '+T):
 for t in ('u32 b, u32 c','u32 b, int c'):
  O.append((h,a)); 
A('00a57f30','Ob* o, u32 b, u32 c, void* x','P2ObjjPv',O,'int',900)
# 56ef8
O=[]
for f in ('u32 m_20h:1, m_20:31;','u32 m_20;'):
 h='struct Bk { int m[13]; }; struct Qq { char z[20]; %s Bk m_24; };\n'%f+VT%('Bk','Bk')+stub('void*','stub_00a59c58','void*')+stub('Qq*','stub_00a59cc8','void*')
 z='q->m_20h = 0;' if ':' in f else 'q->m_20 &= 0x7fffffff;'
 R='%s q->m_24 = *o; return g_0135441c_.m_44(x, 4, 134, 52, o, o, 0, 0, b);'%z
 for a in ('void* a = stub_00a59c58(x); Qq* q = stub_00a59cc8(x); if (!a) return -21; if (!q) return -21; '+R,'void* a = stub_00a59c58(x); Qq* q = stub_00a59cc8(x); if (!a || !q) return -21; '+R,'void* a = stub_00a59c58(x); Qq* q = stub_00a59cc8(x); if (a && q) { '+R+' } return -21;','void* a = stub_00a59c58(x); Qq* q = stub_00a59cc8(x); int r = -21; if (a && q) { '+R.replace('return','r =')+' } return r;'):
  O.append((h,a))
A('00a56ef8','Bk* o, u32 b, void* x','P2BkjPv',O,'int',900)
