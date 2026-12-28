import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
wb=open(S+'/w42.cpp').read(); nb=open(S+'/w41.cpp').read(); L=' for (int i = 0; i < 2; ++i) ;'
for lab,b,x,A in (('n',nb.replace(' igf = &gf; ipf = &pf;',' ipf = 0; igf = &gf; ipf = &pf;'),'_00bafa54',(('00baf4d4','_ZN10W_00bafa54C2Ev'),('00baf094','_ZN10W_00bafa54D2Ev'))),('w',wb,'_00bb41b4',(('00bb46bc','_ZN10W_00bb41b4C2Ev'),('00bb3d74','_ZN10W_00bb41b4D2Ev')))):
  J=[(b,'base')]; assert b.count(L)==1
  n=b.replace(L,''); J.append((n,'noloop'))
  def v(nm,*ab):
    t=n
    for u,w in ab:
      u=u.replace('@',x); w=w.replace('@',x); assert u in t,u; t=t.replace(u,w)
    J.append((t,nm))
  v('lkc',('fn_00b97664(k); }','fn_00b97664(k);%s }'%L)); v('lkd',('fn_00b975e8(k); }','fn_00b975e8(k);%s }'%L)); v('lkc0',('{ fn_00b97664(k); }','{%s fn_00b97664(k); }'%L)); v('lkd0',('{ fn_00b975e8(k); }','{%s fn_00b975e8(k); }'%L))
  v('flush',('return *this; } };','%s return *this; } };'%L)); v('flush0',('Os@& flush() {','Os@& flush() {%s'%L))
  C='g_0141e420' if lab=='w' else 'g_0141e3b8'
  v('dw',('if (l) { cout','while (l) { l = false; cout')); v('ret',('if (l) { cout','if (!l) return; { cout')); 
  v('fl',('cout@.flush(); cerr@.flush(); clog@.flush();','cout@.flush().flush0(); cerr@.flush(); clog@.flush();'),('return *this; } };','return *this; } void flush0() {} };'))
  v('arr',('cout@.flush(); cerr@.flush(); clog@.flush();',' { Os@<%s>* z[3] = { &cout@, &cerr@, &clog@ }; for (int i = 0; i < 3; ++i) z[i]->flush(); }'%('char' if lab=='n' else 'wchar_t')))
  v('dowh',('if (l) { cout','if (l) do { cout'),('clog@.flush(); }','clog@.flush(); } while (0);'))
  v('lb',('{ Lk@ k(2); if (--'+C,'for (int i = 0; i < 1; ++i) { Lk@ k(2); if (--'+C))
  v('lb2',('{ Lk@ k(2); if (--'+C,'for (bool q = true; q; q = false) { Lk@ k(2); if (--'+C),('{ Lk@ k(2); if (0 <= '+C,'for (bool q = true; q; q = false) { Lk@ k(2); if (0 <= '+C))
  for ad,sy in A:
    R=run(ad,sy,J,['-O2']); print(lab,ad,[(q[0],J[q[2]][1],q[1][:200] if q[0]>9000 else '') for q in R])
