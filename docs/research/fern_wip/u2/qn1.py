exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
T='#define TRAP __asm__ volatile ("tw 31,1,1")\n'
O=[]
I1='switch (a) { case 0: return 0; case 1: return 1; case 2: return 2; case 3: return 3; case 4: return 4; case 5: return 5; }'
# table1 (b==1): a: targets fc8,0xac,0x54,0x28,0xac,0xb4 rel 23168
t1={0:-1,1:4 and 1,2:1,3:0,4:1,5:2}
J1='switch (a) { case 1: return 2; case 2: return 1; case 3: return 0; case 4: return 2; case 5: return 3; }'
# rel 23168: 0xac=23214 ->2 ; 0x54=231bc ->1 ; 0x28=23190 ->0 ; 0xb4=2321c ->3 ; fc8=-0x38 =23130 -> -1
# rel 231ec: f44=-0xbc=23130 -1; fa4=-0x5c=23190 0; fd0=-0x30=231bc 1; 0x28=23214 2; 0x30=2321c 3; 0x38=23224 4
J8='switch (a) { case 1: return 0; case 2: return 1; case 3: return 2; case 4: return 3; case 5: return 4; }'
J3='switch (a) { case 1: return 1; case 2: return 0; }'
J10='switch (a) { case 3: return 0; case 4: return 1; case 5: return 2; case 6: return 0; }'
for br in (' break;',''):
 for ords in ((1,3,8,10),(3,1,8,10),(1,8,3,10)):
  c='switch (b) { '
  for k in ords: c+='case %d: %s%s '%(k,{1:J1,3:J3,8:J8,10:J10}[k],br)
  c+='} return -1;'; O.append(('',c)); O.append(('',c.replace('return -1;','').replace(' }  }',' } } return -1;')+' return -1;' if 0 else c.replace('case 10:','case 10: ')))
for r in ('u32','int'): A('00b23110','int a, int b','ii',O,r,700)
O=[]
h='''struct Pk { u32 m_0; char z[770]; }; struct Pt { char z[768]; };
'''
