exec(open('/tmp/claude-0/mv.py').read())
if k=='0':
  X='';
  for b,i in ((1,9),(2,2),(4,13),(8,1)): X+=f'@@{{{b}}} if (b & {b}) T({i}, 1); else T({i}, 0); }} '.replace('@@{%d}'%b,f'if ((a & {b}) != (b & {b}) || f) {{')
  X=X.replace('@@','')
  def M(m,t): return f'if ((a & {m}) != (b & {m}) || f) {{ {t} }} '
  X+=M('0xF0','if (b & 0x10) T(3, 513);')+M('0xF00','if (b & 0x100) { T(24, 0); T(23, 516); } else if (b & 0x200) { T(23, 517); T(24, 0); }')+M('0xF000','if (b & 0x1000) { T(29, 32774); T(30, 32774); }')
  q=lambda *v:'{ '+' '.join(f'T({25+i}, {x});' for i,x in enumerate(v))+' }'
  L=[(1,q(770,771,1,0)),(2,q(770,1,768,1)),(4,q(1,0,1,0)),(8,q(770,771,768,774)),(9,q(770,771,773,1))]
  C1='u32 c = b & 0xF0000; '+' else '.join(f'if (c == {k<<16}) {t}' for k,t in L)
  C2='switch (b & 0xF0000) { '+' '.join(f'case {k<<16}: {t} break;' for k,t in L)+' }'
  X+='if ((a & 0xF0000) != (b & 0xF0000) || f) { @@c } '
  X+=M('0xF00000','if (b & 0x100000) T(12, 0x1010101); else if (b & 0x200000) T(12, 0x10101);')
  W('000d25e0',P0+'extern "C" @@r fn_00bc4660(u32, int, u32);\n#define T(i, v) fn_00bc4660((u32)g, i, v)\nextern "C" u32 fn_@A(void* g, u32 a, u32 b, int f) { '+X+'return 0; }',alts=[('@@r',['void','int']),('@@c',[C1,C2,C1.replace('u32 c = b & 0xF0000; ','').replace('c ==','(b & 0xF0000) ==')])],flags='-O2',mx=99,show=60)
