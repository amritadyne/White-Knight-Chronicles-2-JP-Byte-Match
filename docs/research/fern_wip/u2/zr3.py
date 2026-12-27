exec(open(__import__('os').environ['S']+'/u2/f2.py').read())
def mk3(cal,cst):
 O=[]
 for pp in ('struct Pp { int a, b; };','struct Pp { u8 c[8]; };'):
  for a5 in (0,1):
   h=pp+' struct Ad { char z[22]; u16 m_22; u32 m_24; u32 m_28; }; struct Bp { u32 a, b; }; struct Bf { Bp m_0[8]; u32 m_64; int m_68; }; struct Sm { u32 z[7]; }; struct Dt { char z[164]; u32 m_164; u32 m_168; u32 m_172; };\n'
   h+=stub('void','stub_00a402a4','u8*, u32')+stub('int','stub_00a46bb8','Dt*, int')+stub('void','stub_00a41a38','Sm*, void*, Dt*, int')+stub('void','stub_'+cal,'Sm*, Dt*')+stub('void','stub_00a419b0','Sm*, u32*')+stub('void','stub_00a2d648','void*, u32*, Pp*, u16*, u16*')+stub('u32','stub_00a332d8','u64, u32, u32, u32, Bf*')
   for bd in ('b.m_0[0].a = o->m_28; b.m_0[0].b = o->m_24; b.m_0[1].a = (u32)bf; b.m_0[1].b = n; b.m_0[2].a = (u32)hd; b.m_0[2].b = 4; b.m_64 = o->m_24 + n + 4; b.m_68 = 3;','b.m_68 = 3; b.m_64 = o->m_24 + n + 4; b.m_0[0].a = o->m_28; b.m_0[0].b = o->m_24; b.m_0[1].a = (u32)bf; b.m_0[1].b = n; b.m_0[2].a = (u32)hd; b.m_0[2].b = 4;'):
    for dcl in ('Dt d; u8 bf[176]; Bf b; Sm s; Pp id; u32 fam; u8 hd[4]; u32 n; u16 p; u16 q;',):
     for early in ('int r = stub_00a46bb8(&d, 0); if (r) return r;','u32 r = stub_00a46bb8(&d, 0); if (r) return r;'):
      O.append((h,'%s if (!o) return 1; stub_00a402a4(hd, o->m_24 + 180); %s d.m_172 = r; d.m_164 = o->m_24; d.m_168 = r; stub_00a41a38(&s, bf, &d, 1); stub_%s(&s, &d); stub_00a419b0(&s, &n); %s stub_00a2d648(o, &fam, &id, &p, &q); return stub_00a332d8(*(u64*)&id, o->m_22, 0, %d, &b);'%(dcl,early,cal,bd,cst)))
 return O
A('00a3f8d0','Ad* o','P2Ad',mk3('00a3f560',34),'u32',1400)
A('00a3fa6c','Ad* o','P2Ad',mk3('00a3f6c4',33),'u32',300)
