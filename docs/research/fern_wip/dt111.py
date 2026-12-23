from dt75 import *
if __name__=='__main__':
  a='00cac4c0'; T=open('build/try/sw/00cac4c0_8.cpp').read(); it=[]
  old='~Ed() { if (n) fn_00c8f930(tls_00bdd1b0_0.f_0, d, n * 128, 24); }'; assert old in T
  V={'ret':'~Ed() { if (n == 0) return; fn_00c8f930(tls_00bdd1b0_0.f_0, d, n * 128, 24); }',
     'fn':'void rel() { fn_00c8f930(tls_00bdd1b0_0.f_0, d, n * 128, 24); } ~Ed() { if (n) rel(); }',
     'fn2':'void rel() { if (n) fn_00c8f930(tls_00bdd1b0_0.f_0, d, n * 128, 24); } ~Ed() { rel(); }',
     'm':'~Ed() { int s = n * 128; if (n) fn_00c8f930(tls_00bdd1b0_0.f_0, d, s, 24); }',
     'pt':'~Ed() { tlsr* t = &tls_00bdd1b0_0; if (n) fn_00c8f930(t->f_0, d, n * 128, 24); }',
     'dl':'~Ed() { void* p = d; if (n) fn_00c8f930(tls_00bdd1b0_0.f_0, p, n * 128, 24); }',
     'e':'~Ed() {}'}
  for k,v in V.items():
    it.append((k,T.replace(old,v)))
  lo='~Q() { for (Ed* p = e + 22; p != e; ) { --p; if (p->n) fn_00c8f930(tls_00bdd1b0_0.f_0, p->d, p->n * 128, 24); } } '
  T2=T.replace(old,'').replace('Ed e[22]; void op','Ed e[22]; '+lo+'void op')
  it.append(('loop',T2)); it.append(('loop2',T2.replace(lo,'~Q() { Ed* p = e + 22; if (p != e) do { --p; if (p->n) fn_00c8f930(tls_00bdd1b0_0.f_0, p->d, p->n * 128, 24); } while (p != e); } ')))
  it.append(('put',T.replace('((Mem*)tls_00bdd1b0_0.f_0)->put(p, 11, 4)','tlsr* t = &tls_00bdd1b0_0; ((Mem*)t->f_0)->put(p, 11, 4)')))
  it2=[(k+'ie',s.replace(' __attribute__((tls_model("local-exec")))','')) for k,s in it]
  for f in (HK,['-O2','-fno-exceptions'],HK+['-fno-gcse'],HK+['-fno-tree-pre'],HK+['-O3']):
    flags(f); print(f[1:]); sweep(a,it+it2,4)
