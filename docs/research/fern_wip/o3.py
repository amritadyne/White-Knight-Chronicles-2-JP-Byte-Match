import o1; from o1 import *
s=dict(F['00b27f08'])['a0i']; F.clear()
a='Pl* p = *h; Nd* r = 0; u16 i = k->i; if (i <= 127) r = &p->e[i];'
B='__asm__ volatile ("");'
Z=[B+a,a.replace('Nd* r',B+' Nd* r'),a.replace('if (',B+' if ('),a.replace('u16 i = k->i','u16 i = *(volatile u16*)&k->i'),a.replace('= *h','= *(Pl* volatile*)h'),
a.replace('u16 i = k->i','u16 i = *(volatile u16*)&k->i').replace('= *h','= *(Pl* volatile*)h'),'Pl* p; Nd* r; u16 i; do { i = k->i; r = 0; p = *h; if (i <= 127) r = &p->e[i]; } while (0);',
'Ky kk = *k; Pl* p = *h; Nd* r = 0; u16 i = kk.i; if (i <= 127) r = &p->e[i];','Pl* p; Nd* r = 0; u16 i; { i = k->i; if (i > 127) goto no; } p = *h; r = &p->e[i]; no: p = *h;']
for i,z in enumerate(Z): F.setdefault('00b27f08',[]).append((str(i),s.replace(a,z)))
F['00b27f08'].append(('try',s.replace('void f(Pl** h','struct Gd { ~Gd() {} };\nvoid f(Pl** h').replace(a,'Gd gd; '+a)))
F['00b27f08'].append(('kk',s.replace(a,Z[7]).replace('r->g != k->g','r->g != kk.g')))
if __name__=='__main__': main()
