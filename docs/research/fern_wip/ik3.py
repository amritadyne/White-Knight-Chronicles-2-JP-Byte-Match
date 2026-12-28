from ij1 import *; import itertools
b=open(S+'/hp/ij5.cpp').read(); init('00dc2200',b)
c0='CA* const c = in.na(nb, b, g);'
HD='const Msp* const s = (const Msp*)a.m_s; const int n = s->m_n; m_c.rv(n);'
J=[(b,'0')]
U={'g':'union { Mg* x; void* y; unsigned long z; } u_; u_.x = g; ','in':'union { const In* x; const void* y; } v_; v_.x = &in; ','s':''}
for w in ('top','loop'):
  for g in (0,1):
    for i in (0,1):
      if not g and not i: continue
      p=(U['g'] if g else '')+(U['in'] if i else ''); cl='CA* const c = %s.na(nb, b, %s);'%('(*(const In*)v_.y)' if i else 'in','(Mg*)u_.y' if g else 'g')
      J.append((b.replace(c0,cl).replace('  Sp sp(','  '+p+'Sp sp(') if w=='top' else b.replace(c0,p+cl),(w,g,i)))
for i,h in enumerate(('union { const Sh* x; const Msp* y; } w_; w_.x = a.m_s; const Msp* const s = w_.y; const int n = s->m_n; m_c.rv(n);','const Msp* const s = (const Msp*)a.m_s; const int n = s->m_n; union { M* x; Ar<Kp>* y; } w_; w_.x = 0; w_.y = &m_c; w_.y->rv(n);','const Msp* const s = (const Msp*)a.m_s; union { int n; u32 u; } w_; w_.n = s->m_n; const int n = w_.u; m_c.rv(n);')): J.append((b.replace(HD,h),('hd',i)))
J+=[(x.replace('struct M : CA { Ai<Kp, 4> m_c;','struct M0 : CA { Ai<Kp, 4> m_c; M0(Mg* g) : CA(g) {} virtual void c0(); }; struct M : M0 {').replace(': CA(g) {\n',': M0(g) {\n'),(n,'lv')) for x,n in list(J)]
ev(J,out='hp/ik3',top=8)
