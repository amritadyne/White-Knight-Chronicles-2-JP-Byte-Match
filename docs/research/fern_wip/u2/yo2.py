exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='struct Pk { u32 a, b; u16 c, d; }; struct Rb { u32 b; u32 cu; }; struct Cm { char z[12]; u32 m_12; int y; u32 m_20; u8 m_24; }; struct Ds { int m_0; int m_4; }; struct Cd { u16 a, b; int c; }; struct Ct { Cm* m_0; }; struct Sq { u16 op, z; u16 c, d; u32 a, b; };\nextern "C" { %s }\n'
for r1 in ('u32','void*'):
 for r2 in ('void*','char*'):
  D='%s fn_00b5c824(u32, Ds*); %s fn_00b5ccec(u32, Ds*); void fn_00b5ccb4(u32, Ds*, Pk*); %s fn_00c62684(void*, u32); void fn_00b5d9c0(void*, void*); void fn_00b5c788(void*, void*);'%(r1,r1,r2)
  for body in ('''if (o->m_4) { Pk k; fn_00b5ccb4(x, o, &k); Sq* q = (Sq*)fn_00c62684(t, 16); q->z = 0; q->op = 2; q->c = k.c; q->d = k.d; q->a = k.a; q->b = k.b; Cm* m = t->m_0; m->m_12 = m->m_20 + 16; m->m_24 = 0; }
  R1 a = fn_00b5c824(x, o); R1 b = fn_00b5ccec(x, o); if (a && b) { char* s = (char*)fn_00c62684(t, 64); Cd* c = (Cd*)s; c->b = 16; c->a = 16; c->c = 0; fn_00b5d9c0((void*)a, s + 16); c = (Cd*)(s + 32); c->a = 18; c->b = 16; c->c = 0; fn_00b5c788((void*)b, s + 48); Cm* m = t->m_0; m->m_12 = m->m_20 + 64; m->m_24 = 0; }''',):
   O.append((h%D,body.replace('R1',r1).replace('\n',' ')))
   O.append((h%D+'static inline void ad(Ct* t, u32 n) { Cm* m = t->m_0; m->m_24 = 0; m->m_12 = m->m_20 + n; }\n',body.replace('R1',r1).replace('\n',' ').replace('Cm* m = t->m_0; m->m_12 = m->m_20 + 16; m->m_24 = 0;','ad(t, 16);').replace('Cm* m = t->m_0; m->m_12 = m->m_20 + 64; m->m_24 = 0;','ad(t, 64);')))
A('00b02e4c','Ct* t, u32 x, Ds* o','P2CtjP2Ds',O,'void',1500)
