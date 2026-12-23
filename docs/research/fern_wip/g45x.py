IT='struct It { int a, b, c, d; u8 e, f; };\n'
BD='r->list[r->k].d = 0; r->list[r->k].a = 0; r->list[r->k].b = 0; r->list[r->k].c = 0; '
RR=L('Sub','48 void* q','52 u16 m','54 u16 j','56 u16 n','58 u16 k','60 It* list',size=80)+'struct Rec { char p[12]; u16 n, k; Sub* list; };\n'+L('M_','4 void* ok','12 int cur','16 Rec* recs')
IS='struct Is { char p[8]; u8 a, b, c; char q[5]; };\n'
BD2='It* p = &r->list[r->k]; {{p->a = 0; p->b = 0; p->c = 0; p->d = 0;||p->d = 0; p->a = 0; p->b = 0; p->c = 0;}} p->a = IV(a++); {{if (n < 2) p->f = 0; else p->f = IV(a++);||p->f = n < 2 ? 0 : IV(a++);||if (n > 1) p->setf(IV(a++)); else p->setf(0);||if (n > 1) { p->f = IV(a++); r->k++; return 1; } p->f = 0;}} r->k++; return 1;'
IT=IT.replace('u8 e, f;','u8 e; {{u8||bool||char}} f; void setf(int x) { f = x; }')
go(0x44c678,IT+L('Rec','56 u16 n','58 u16 k','60 It* list',size=80)+L('M_','8 bool mode','20 int i1','24 Rec* r1','36 int i2','40 Rec* r2'),V2,'Rec* r; if (M->mode) r = &M->r2[M->i2]; else r = &M->r1[M->i1]; if (!r->list) return 0; if (!r->n) return 0; '+BD2)
go(0x43433c,IT+RR,V2,'Rec* o = &M->recs[M->cur]; if (!o->list) return 0; if (!o->n) return 0; Sub* r = &o->list[o->k]; if (!r->list) return 0; if (!r->n) return 0; '+BD2)
