exec(open('/tmp/claude-0/rdr.py').read())
if k=='0': RC('003ba0cc',19,[(20,'003a4eac'),(21,'003a4bf8')])
if k=='3': RC('003ba0cc',19,[(20,'003a4eac'),(21,'003a4bf8')])
if k in 'abcd': 
  import itertools
  RC('003ba0cc',19,[(20,'003a4eac'),(21,'003a4bf8')],flags='-O2 -fno-tree-sink '+dict(a='-fno-loop-optimize',b='-fno-loop-optimize -fno-tree-loop-im',c='-fno-tree-ch',d='-fno-loop-optimize -fno-if-conversion')[k])
if k=='1': RD('003c87b8',VRD+'struct T { int z; char* k4; void* k8; };',37,'if (s->k8) ms(s->k8, 0, 300);','s->k4','ms(s->k4, 0, 8064); mc(s->k4, d, mn(len, 8064)); VQ if (UP(2)) ms(s->k4, 0, 8064); if (UP(16)) __builtin_memset(&((VM*)(s->k4 + 8016))->a, 0, 48);',decl=VRH+'struct VM { vector float a, b, c; };\n')
if k=='2': RD('003aa7cc',VRD+'struct A1 { u16 a[16]; }; struct A3 { u8 a[2]; }; struct A2 { int a[13]; u8 x[2]; A3 y; }; struct R { char a[3780]; u32 b31:1, b7:7, zz:24; char b[6]; A1 a3794; char c[2]; A2 a3828; char d[3888-3886+0]; }; struct T { int z; char r[3780]; u32 b31:1, b7:7, zz:24; char b[6]; A1 a3794; char c[2]; A2 a3828; char e[3956-3884]; char f[140]; };',11,'ms(s->f, 0, 140);','','ms(s->r, 0, 3880); mc(s->r, d, mn(len, 3880)); VQ if ((fn_00bc6b90() == 3 || fn_00bc6b90() > 3) && o->k4->h4 == 3 && o->k4->h6 <= 12) __builtin_memset(&s->a3794, 0, 32); if (UP(22)) __builtin_memset(&s->a3828, 0, 56); if (UP(26)) __builtin_memset(&s->a3828.y, 0, 2); if (o->k4->h4 <= 5 && fn_00bc6b90() > 5) s->b7 = 0;',decl=VRH)

if k in 'efgh': 
  RC('003ba0cc',19,[(20,'003a4eac'),(21,'003a4bf8')],flags='-O2 -fno-tree-sink -fno-loop-optimize '+dict(e='-fno-tree-pre',f='-fno-tree-pre -fno-if-conversion',g='-fno-tree-pre -fno-gcse',h='-fno-tree-pre -fno-if-conversion -fno-gcse')[k])
