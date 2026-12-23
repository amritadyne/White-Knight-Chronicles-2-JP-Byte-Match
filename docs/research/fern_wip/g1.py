exec(open(__import__('os').environ['S']+'/fam.py').read())
for a,base in ((0x428ce8,2868),(0x427fec,2924)):
  go1(a,L('Rec','8 int* list')+L('M_',f'{base} Rec* recs',f'{base+6} u16 cur',f'{base+8} u16 k'),V1,'{{int v = IV(a); M->recs[M->cur].list[M->k] = v;||M->recs[M->cur].list[M->k] = IV(a);}} M->k++; return 1;')
go1(0x429068,L('Rec','14 {{u8||signed char}} v',size=24)+L('M_','2388 Rec* recs','2394 u16 cur'),V1,'{{int||u32}} v = IV(a); {{if (v > 255) M->recs[M->cur].v = 255; else M->recs[M->cur].v = v;||if (v > 255) v = 255; M->recs[M->cur].v = v;||if (v > 255) v = 255; Rec* r = &M->recs[M->cur]; r->v = v;||M->recs[M->cur].v = v > 255 ? 255 : v;}} return 1;')
go1(0x445a60,L('Rec','12 int v[4]')+L('M_','8 Rec* cur'),V1,lp(4,'M->cur->v[i]')+' return 1;')
go1(0x428214,L('Rec2','0 int a',size=24)+L('Rec','8 Rec2* cur','16 u32 kind : 8; u32 rest : 24')+L('M_','2884 Rec2* list','2916 Rec* recs','2922 u16 cur'),V2,'int v = IV(a); M->recs[M->cur].kind = {{0||1||2||3||4||5}}; M->recs[M->cur].cur = &M->list[v]; return 1;')
go1(0x49ca50,'struct P { int a, b; };\n'+L('Rec','0 int x','4 int a[8]','36 int b[8]')+L('M_','16 Rec* r','24 int cur'),V1,'{{int x = IV(a++); int y = IV(a);||int x = IV(a); int y = IV(a + 1);}} {{M->r->a[M->cur] = x; M->r->b[M->cur] = y; M->cur++;||Rec* r = M->r; int i = M->cur; r->a[i] = x; r->b[i] = y; M->cur++;}} return 1;')
go1(0x428a00,L('Rec','20 u32 flags')+L('M_','2884 Rec* recs','2890 u16 cur'),V1,'Rec* r = &M->recs[M->cur]; {{for (int i = 0; i < 6; i++) r->flags |= IV(a++) << (i * 4);||for (int i = 0; i < 6; i++) r->flags |= IV(&a[i]) << (i * 4);||for (int i = 0; i < 6; i++) { int v = IV(a++); r->flags |= v << (i * 4); }}} return 1;')
go1(0x4309ac,'struct P { int id; int* p; };\n'+L('M_','4 int cur','16 int* pool','20 P p[4]'),V1,'int x = IV(a++); int y = IV(a); {{M->p[M->cur].p = &M->pool[x]; M->p[M->cur].id = y;||P* p = &M->p[M->cur]; p->p = &M->pool[x]; p->id = y;||M->p[M->cur].id = y; M->p[M->cur].p = &M->pool[x];}} M->cur++; return 1;')
go1(0x44c144,'struct P { int a, b; };\n'+L('Rec','36 P* list','40 int x')+L('M_','4 u16 k','1316 int cur','1320 Rec* recs'),V1,'int x = IV(a++); int y = IV(a); {{P* p = &M->recs[M->cur].list[M->k]; ||P* p = &M->recs[M->cur].list[M->k++]; }}{{p->b = y; p->a = x;||p->a = x; p->b = y;}} {{M->k++;||}} return 1;')
for a,off in ((0x4aacb8,7),(0x4aad50,4)):
  go1(a,L('Rec',f'{off} u8 v[3]',size=12)+L('M_','32 int cur','36 Rec* recs'),V1,'if (!M->recs) return 0; Rec* r = &M->recs[M->cur]; '+lp(3,'r->v[i]')+' return 1;')
go1(0x446c08,L('Rec','16 int v[8]')+L('M_','0 {{int||void*}} ok','8 int cur','12 Rec* recs'),V1,'if (!M->ok) return 0; Rec* r = &M->recs[M->cur]; '+lp(8,'r->v[i]')+' return 1;')
go1(0x1e4a44,L('Obj','12 u32 mode','44 u32 flags')+L('M_','60 Obj* obj'),V2,'if (n != 1) return 1; Obj* o = M->obj; {{u16 v = IV(a); o->mode = v; if (v > 3) o->mode = 3;||o->mode = (u16)IV(a); if (o->mode > 3) o->mode = 3;||o->mode = IV(a) & 0xffff; if (!(o->mode <= 3)) o->mode = 3;}} o->flags |= 0x80000000; return 0;')
for a,base,sz,off,ty in ((0x4287e0,2892,12,4,'u16'),(0x428a90,2884,24,8,'u16')):
  go1(a,L('Rec',f'{off} {ty} v[4]',size=sz)+L('M_',f'{base} Rec* recs',f'{base+6} u16 cur'),V2,lp('n','M->recs[M->cur].v[i]')+' return 1;')
  go1(a,L('Rec',f'{off} {ty} v[4]',size=sz)+L('M_',f'{base} Rec* recs',f'{base+6} u16 cur'),V2,'Rec* r = &M->recs[M->cur]; '+lp('n','r->v[i]')+' return 1;')
go1(0x429348,'struct P { u8 a, b, c, d; };\n'+L('Rec','0 P v[65]')+L('M_','2368 Rec* recs','2374 u16 cur'),V2,'{{Rec* r = &M->recs[M->cur];||}} '+lp('n','r->v[i].a').replace('||','@@')+' return 1;'.replace('@@','||'))
go1(0x430764,L('Rec','8 int v[4]')+L('M_','4 int cur','72 Rec* recs'),V2,'Rec* r = &M->recs[M->cur]; '+lp('n','r->v[i]')+' return 1;')
for a,off,n in ((0x45f388,20,2),(0x45f42c,4,4)):
  go1(a,L('Rec',f'{off} int v[{n}]',size=28)+L('M_','132 Rec* recs','140 int cur'),V1,'if (!stub_0045e48c(M)) return 0; Rec* r = &M->recs[M->cur]; '+lp(n,'r->v[i]')+' return 1;',st('0045e48c','M_* m','bool'))
for a,m in ((0x448770,'b'),(0x448964,'a')):
  go1(a,'struct P { int a, b, c; };\n'+L('Rec','8 P v[9]')+L('M_','64 int cur','68 Rec* recs'),'Value* a, {{int||u32}} n','if (!M->recs) return 0; Rec* r = &M->recs[M->cur]; {{int||u32}} '+f'i; for (i = 0; i {{{{<||!=}}}} n; i++) r->v[i].{m} = IV(a++); return 1;')
