from h69 import *
T={}
for i,(d,c) in enumerate([('u8 k;',['(f->k & 3)','((f->k >> 2) & 3)','((f->k >> 4) & 3)']),('u8 k; inline int g(int i) const { return (k >> (i * 2)) & 3; }',['f->g(0)','f->g(1)','f->g(2)'])]):
  for j,o in enumerate([('m[0]','n[0]'),('n[0]','m[0]')]):
    for h,hh in {'t':'if (f->k) {{ {} }}','r':'if (!f->k) return; {}','n':'{}'}.items():
      for z in ('.v = VF4(0.0f);','=z;'):
        B=''
        for k in range(3):
          a=[q.replace('[0]',f'[{k}]') for q in o]
          B+=f'if ({c[k]}) {{ '+(' '.join(f'o->{q}.v = VF4(0.0f);' for q in a[::-1]) if z[0]=='.' else ' '.join(f'z(o->{q});' for q in a[::-1]))+' } '
        T[f'{i}{j}{h}{z[0]}']=H+'struct K { '+d+' };\nstruct O { hk_col p[3]; hk_col m[3]; hk_col q[3]; hk_col n[3]; };\nstatic inline void z(hk_col& c) { c.v = VF4(0.0f); }\nvoid fn_00feb738(K* f, O* o) { '+hh.format(B)+' }\n}\n'
sv(0xfeb738,T)
