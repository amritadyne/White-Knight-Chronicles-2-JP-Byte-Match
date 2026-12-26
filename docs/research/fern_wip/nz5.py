import nz4; from nz4 import *
F.clear()
for ty in ('struct Mt { u64 x, y, w; };','struct Mt { u32 x, x2, y, y2; u64 w; };','struct Mt { u64 x; u32 y, y2; u64 w; };'):
 for perm in itertools.permutations(('at.p = 2; ','at.r = 16; ','at.n[0] = 0; ')):
  for k in ('Mt x = iv.m; t->m = x; ','Mt* p = &t->m; Mt x = iv.m; *p = x; '):
    s=H().replace('struct Mt { u64 x; u32 y, y2; u64 w; };',ty)
    C('00adf308','P1TPKc',s+'struct A { u32 p, r; char n[8]; };\nstruct T { u32 z0, mg; const char* nm; u32 z1; Mt m; };\nvoid f(T* t, const char* n) { fn_00ab6c68(t); t->nm = n; fn_00c5f3ac(t); t->mg = 0x6d757478; A at; %sfn_00ac7a50(at.n, n, 8); %sint r = fn_0105afe8(&t->m, &at); %s}'%(''.join(perm),k,FAIL%cs(0x12091f0)))
for arr in ('struct A { char n[8]; }; ','struct A { u32 u[2]; }; '):
 for tk in ('const char*','char*'):
  for k in range(4):
   al='A at; '; nm='at.n' if 'char' in arr[:20] else '((char*)at.u)'
   st_1='%s[0] = 0; '%nm
   cp='fn_00ac7a50(%s, n, 8); '%nm
   seq=['Cd x = iv.c; '.join(['','t->c = x; ']),'Cd x = iv.c; Cd* p = &t->c; *p = x; ','Cd x = iv.c; t->c = x; ','Cd x; x.a = iv.c.a; x.b = iv.c.b; t->c.a = x.a; t->c.b = x.b; '][k]
   mm=['&m->m','(Mt*)&m->m','&m->m','&m->m'][k]
   e=FAIL.replace('fn_00adea8c(','{ fn_00adea8c(')%cs(0x1209150)+['t->c = x; } ','*p = x; } ','t->c.a = x.a; t->c.b = x.b; } ','t->c.a = x.a; t->c.b = x.b; } '][k]
   for mgp in (0,1):
    mg='t->mg = 0x636f6e64; '
    C('00adf134','P1TPKcP1NP1M',H()+arr+'struct M { u32 z[4]; Mt m; }; struct N;\nstruct T { u32 z0, mg; const char* nm; N* o; Cd c; };\nvoid f(T* t, const char* n, N* o, M* m) { fn_00ab6c68(t); t->nm = n; t->o = o; fn_00c5f384(t); %s%s%sint r = fn_0105b1e8(&t->c, %s, &at); %s}'%((mg+al+st_1+cp if not mgp else al+st_1+mg+cp),'',seq,mm,e))
for tst in ('t->id != 0','i != 0'):
  pre='u64 i = t->id; ' if 'i !=' in tst else ''
  idv='i' if pre else 't->id'
  for ee in ('u64 e; e = 0; ','u64 e = 0; '):
   for z0 in ('t->id = e0; ',):
    for w in range(4):
     u='u64 e0 = 0; '; e1=ee.replace('= 0','= e0')
     call='int r = sc2(%s, (u32)&e, 44); '%idv
     b=[u+pre+'if (likely(%s)) { %s%s%st->id = e0; }'%(tst,e1,call,FAIL%cs(0x1208ff0)),u+pre+'if (likely(%s)) { %s%s%s} t->id = e0;'%(tst,e1,call,FAIL%cs(0x1208ff0)),pre+'if (likely(%s)) { %s%s%s} t->id = 0;'%(tst,ee,call.replace('int r','s64 r'),FAIL%cs(0x1208ff0)),pre+'if (unlikely(!(%s))) return; %s%s%st->id = 0; '%(tst,ee,call,FAIL%cs(0x1208ff0))][w]
     C('00aded8c','P1T',H()+'struct T { u32 z0, mg; const char* nm; u64 z[2]; u64 id; };\nvoid f(T* t) { %s }'%b)
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],50); print([(x[0],x[2][-7:-4]) for x in r][:4])
