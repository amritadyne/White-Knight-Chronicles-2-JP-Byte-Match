import p5z; from p5z import *
PZ=dict(C); C.clear()
for a in ('00d522b0','00d512d0'):
  s=PZ[a][0][1]
  i=s.index('if (s->st == 16) return '); j=s.index(';',i); r=s[i+24:j]
  body=s[j+1:s.index('}\n// as')]
  C[a]=[('else',s[:i]+'if (s->st != 16) {'+body+'} else return '+r+'; }\n'+s[s.index('// as'):]),
   ('ref',s.replace('Sv* s','const Sv& s').replace('s->','s.')),
   ('int',s[:i]+'int r; if (s->st == 16) r = '+r+'; else {'+body.replace('return bl','r = bl')+'} return r; }\n'+s[s.index('// as'):]),
   ('int2',s[:i]+'int r; if (s->st != 16) {'+body.replace('return bl','r = bl')+'} else r = '+r+'; return r; }\n'+s[s.index('// as'):]),
   ('sv',s[:i]+'if (s->st == 16) { Sv* q = s; return '+r.replace('s->','q->')+'; }'+body+'}\n'+s[s.index('// as'):])]
s=PZ['00d80ef0'][1][1]
C['00d80ef0']=[]
for k,x in enumerate(('vf m = spl(3.40282e+38f), n = spl(-3.40282e+38f); o->a = m; o->b = n;','union { float f[4]; vf v; } p, q_; p.f[0] = 3.40282e+38f; q_.f[0] = -3.40282e+38f; o->a = vec_splat(p.v, 0); o->b = vec_splat(q_.v, 0);')):
  t=s.replace('o->a = spl(3.40282e+38f); o->b = spl(-3.40282e+38f);',x)
  C['00d80ef0']+=[(str(k),t),(str(k)+'t',t.replace('Ct* c = &t->c;','').replace('c->','t->c.'))]
s=PZ['00ddbfe8'][0][1]
s=s.replace('const void*, const void*, int)','const void*, const void*, u32)').replace('get(int, char*)','get(u32, char*)').replace('int* k; int n','u32* k; int n')
C['00ddbfe8']=[('0',s),('1',s.replace('d.s = s; d.k = i; d.t = c->t; d.p = c;','d.s = s; d.t = c->t; d.k = i; d.p = c;')),('2',s.replace('Cdb d; ','').replace('d.s = s; d.k = i; d.t = c->t; d.p = c;','Cdb d(s, i, c);').replace('const Cdb* p; };','const Cdb* p; Cdb(void* a, int b, const Cdb* c) : s(a), k(b), t(c->t), p(c) {} };')),
 ('3',s.replace('Cdb d; ','Cdb d(i, c); ').replace('d.k = i; d.t = c->t; d.p = c;','').replace('const Cdb* p; };','const Cdb* p; Cdb(int b, const Cdb* c) : k(b), t(c->t), p(c) {} };'))]
F('00e0aa88',hp+'struct R1 { u8 b; };\nstruct W_;\nstruct Mm { '+vt(26,'R1 ck(void*)')+' };\nstruct Sol { '+vt(4,'int st(float)')+' };\nstruct It { '+vt(4,'void go(W_*)')+' };\nstruct Mt { '+vt(9,'void rs(int, int)')+' int z[5]; u8 p; };\nstruct W_ { int a, b; Sol* s; int c[17]; void* it; int d; Mt* m; u8 on; char e[91]; int lk; };\nextern "C" { void fn_00c924ac(void*); void fn_00c918a4(W_*); }\nextern Mm* mm;\n'.replace('struct It { ','struct Iv { int a, b; void* k; };\nstruct It { ').replace('void* it; int d;','It* it; int d;').replace('virtual void go(W_*); };','virtual void go(W_*); int a; void* k; };'),'int @(W_* w, float f)','fn_00c924ac(w); Sol* s = w->s; w->lk++; int r = s->st(f); if (r == 0) { It* i = w->it; if (i) { if (mm->ck(i->k).b) { HK_TIMER(*hkMonitorStream__m_instance, "TtX", 12); i->go(w); HK_TIMER(*hkMonitorStream__m_instance, "Et", 12); } } } if (w->m) { if (w->on) w->m->rs(0, 0); else w->m->p = 1; } w->lk--; fn_00c918a4(w); return r;')
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' or a in O3E else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,90)
    except Exception as e: print(a,'EXC',str(e)[:200])
