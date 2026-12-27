from alt import *
for a in ('00aadf80','00aafba8'):
 s=src(a); print(s[-420:-300]) if 0 else 0
 V=[]
 for x in ('s64* h = q->m_4; int w = *m; int k = *h;','int w = *m; int k = *q->m_4;','s64* h = q->m_4; int w = *m; int k = *h;'):
  t=s.replace('int k = *q->m_4;',x); i=t.index(x)+len(x); V.append(t[:i]+t[i:].replace('*m ==','w ==').replace('int w = *m;','').replace('(*m)','(w)'))
 run(a,V,400)
for a in ('00aae458','00aaf37c'):
 s=src(a); m=re.search(r'\nint f\(|^int\n|\nint\nf\(',s); t=s.replace('int f(int m','s64 f(int m') if 'int f(int m' in s else s
 run(a,[t],400)
s=src('00aae648'); V=[]
for x in ('int r = fn','int r; r = fn'):
 V+=[s.replace('int r = fn',x),s.replace('int r = fn',x).replace('goto er;','goto er;').replace('return 1; er: fn_00aae5d8(); return 0;','return 1; er: { fn_00aae5d8(); } return 0;'),s.replace('int f()','bool f()'),s.replace('goto er;','{ fn_00aae5d8(); return 0; }').replace(' er: fn_00aae5d8(); return 0;','')]
run('00aae648',V,500)
