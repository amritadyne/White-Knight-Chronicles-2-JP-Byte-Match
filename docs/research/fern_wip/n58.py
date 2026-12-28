exec(open(__import__('os').environ['S']+'/n55.py').read().split('for ty in (')[0])
M=(('a_',16),('b_',16),('c_',16),('d_',16),('e_',4),('g_',1))
old=s[s.index('a_ = (void*)fn_0002'):s.index('if (!a_) { self')]
CK=s[s.index('if (!a_) { self'):s.index('return 1; } return 0;}')]
h='long long h = (u32)this;'; ds='((void (*)(long long))((void**)*(void**)self)[3])(h)'
W={'if':('if (he() && Pb::init(c)) {','} return 0;}'),'dw':('do { if (!(he() && Pb::init(c))) break;','} while (0); return 0;}'),
'nest':('if (he()) if (Pb::init(c)) {','} return 0;}'),'er':('if (!he()) return 0; if (!Pb::init(c)) return 0; {','} }'),'er2':('if (!he() || !Pb::init(c)) return 0; {','} }'),
'forr':('for (;;) { if (!he() || !Pb::init(c)) return 0;','} }'),'fb':('for (;;) { if (!he() || !Pb::init(c)) break;','} return 0; }'),'sw':('switch (he() && Pb::init(c)) { case 0: return 0; default:','} }'),'gt':('if (!he() || !Pb::init(c)) goto no; {','} no: return 0; }')}
INI={'d':'a = (Rec*)fn_0002b9a0(K(c->tag), c->n * 112 & ~15, 0)','al2':'a = (Rec*)al2(c, 112)','loc':'K kk(c->tag); a = (Rec*)fn_0002b9a0(kk, c->n * 112 & ~15, 0)'}
for wn,(w0,w1) in W.items():
  for m in (0,1,62,63,28,30):
    for ini in INI:
     for dd in (0,1):
      t=' '.join('%s = %s;'%(v,'AL(c, %d)'%z if m>>i&1 else 'fn_0002b9a0(K(c->tag), c->n * %d, 0)'%z) for i,(v,z) in enumerate(M))+' '
      x=s.replace(old,t).replace('P* self = this;','P* self = this; '+(h if dd else '')).replace('self->destroy()',ds if dd else 'self->destroy()')
      x=x.replace('while (he() && Pb::init(c)) {',w0).replace('return 1; } return 0;}','return 1; '+w1).replace(INI['d'],INI[ini])
      J.append((x,(wn,m,ini,dd)))
R=sorted(ThreadPool(4).map(g,list(enumerate(J)))); print(*R[:4],sep='\n')
for wn in W: print(wn,[r for r in R if r[1][0]==wn][:2])
def sl(I): return [re.search(r'(\w+),r1,(\d+)',y)[2] for y in I if re.match(r'addi r3,r1,\d+',y)]
print('T',sl(T))
for wn in ('if','forr'):
  for m in (0,63,62,1,28):
    for ini in INI:
      x=[a for a,n in J if n==(wn,m,ini,1)][0]; print(wn,m,ini,sl(swd.compf('fn_00bde430',3,x,['-O2'])[1]))
print('while62',sl(swd.compf('fn_00bde430',3,s,['-O2'])[1]))
