zz=open(__import__('os').environ['S']+'/u2/m2.py').read()
i=zz.index("\nO=[]\nh2="); j=zz.index("\nOB='struct Ob { char z[104]")
exec("exec(open(__import__('os').environ['S']+'/u2/f2.py').read())"); O=[]
exec(open(__import__("os").environ["S"]+"/u2/m1.py").read().split("\nfor pt")[0])
s=zz[i:j]; k=s.index("('u32 r = A; if (!(r == 0"); l=s.index("):\n   t=t.replace")
s=s[:k]+repr(('u32 r = A; if (!(r == 0 || r == 1002)) return -1; r = B; if (!(r == 0 || r == 1002)) return -1; r = C; int e = 0; if (r != 0 && r != 1002) e = -1; return e;','int e; u32 r = A; if (r == 0 || r == 1002) { r = B; if (r == 0 || r == 1002) { r = C; if (r == 0 || r == 1002) { e = 0; goto out; } } } e = -1; out: return e;','u32 r = A; if (r != 0 && r != 1002) return -1; r = B; if (r != 0 && r != 1002) return -1; r = C; return (r == 0 || r == 1002) ? 0 : -1;','u32 r = A; if (r != 0 && r != 1002) return -1; r = B; if (r != 0 && r != 1002) return -1; r = C; return (r != 0 && r != 1002) ? -1 : 0;'))[1:-1].join('()')+s[l+1:]
exec(s)
O=[]
h='struct Oe { char z[56]; char m_56[4]; int m_60; u8 m_64; }; struct O2 { char z[68]; int m_68, m_72, m_76, m_80, m_84, m_88; };\n'
for r in ('int','void*'):
 hh_=h+U('00a4163c','void*, int*',r)+U('00a4189c','void*, void*',r)
 b='if (!p || !o) return -21; if (!stub_00a4163c(p, &o->m_60)) return -10; if (!stub_00a4189c(p, o->m_56)) return -10; if (!stub_00a4189c(p, &o->m_64)) return -10; if (o->m_64 == 0) return 0; if (!stub_00a4163c(p, &q->m_68)) return -10; if (!stub_00a4163c(p, &q->m_72)) return -10; if (o->m_64 > 1) { if (!stub_00a4163c(p, &q->m_76)) return -10; } if (o->m_64 == 4) { if (!stub_00a4163c(p, &q->m_84)) return -10; if (!stub_00a4163c(p, &q->m_80)) return -10; if (!stub_00a4163c(p, &q->m_88)) return -10; } return 0;'
 for w1 in ('O2* q = (O2*)o; ','O2* q = (O2*)(char*)o; '):
  O.append((hh_,w1+b))
  O.append((hh_,w1+b.replace('return -10','goto er').replace('if (!p || !o) return -21; ','if (!p || !o) return -21; ')+' er: return -10;'))
  O.append((hh_,w1+'if (!p || !o) return -21; if (!stub_00a4163c(p, &o->m_60)) { er: return -10; } '+b.replace('return -10','goto er').split('goto er; ',1)[1]))
go('00a5e604','void* p, Oe* o','PvP2Oe',O,'int',900)
z3=open(__import__('os').environ['S']+'/u2/m3.py').read()
exec(z3.split("for tl in")[0].split("\n",1)[0]); exec("exec(zz.split('P5=[]')[0]); P5=[]"); exec(z3.split("P5=[]\n")[1].split("for tl in")[0])
N='e.m_36[0] = q->m_28.v[0]; e.m_36[1] = q->m_28.v[1]; e.m_36[2] = q->m_28.v[2]; e.m_36[3] = q->m_28.v[3]; e.m_36[4] = q->m_28.v[4]; e.m_36[5] = q->m_28.v[5]; e.m_36[6] = q->m_28.v[6]; e.m_36[7] = q->m_28.v[7]; e.m_36[8] = q->m_28.v[8];'
AA=A.replace('E.','e.')
for f in ('Ev e; Ms m = %s; %s'%(C,AA),'Ms m; Ev e; m = %s; %s'%(C,AA),'Ms m = %s; Ev e; %s'%(C,AA),'Ev e; Ms m; m = %s; %s'%(C,AA)):
 for tl in ('e.m_72 = q; e.m_24 = e.m_36; e.m_28 = fn_00a5c6e4;',):
  for sh in ('1','1u'):
   for er in (0,1):
    F=f
    if er: F=f.replace('Ev e;','struct { Ev x; } ee; Ev& e = ee.x;')
    P5.append((h+ST.replace('u32, int)','u32, u32)') if 0 else zz.split("P5=[]")[0] and h,'')) if 0 else P5.append((H5+ST.replace('u32, int)','u32, u32)'),'int r = -26; if (q->m_8 == 0) { %s %s %s r = g_013544c4_.m_12(s, &e); ((int*)q)[13] = s->m_68; q->m_8 = s->m_68; } return r;'%(F.replace('1 <<',sh+' <<'),N,tl))) if 'H5' in globals() else None
go('00a5c228','Rq* q, Sb* s, int a, int b','P2RqP2Sbii',P5,'int',900) if P5 else 0
