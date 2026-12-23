p='tools/forms.py'; s=open(p).read()
new=r'''def sc_clobbers(code):
    """[code]: a system call that may change r4-r10 as well: what the function
    still needs is then kept in r31 (fn_00b37ff0)."""
    y = code
    for m in list(re.finditer(r'__asm__ volatile \("sc" : (.*?) : (.*?) : ("r0", )("r12", )', code))[::-1]:
        used = {int(x) for x in re.findall(r'sc(\d+)', m.group(1) + m.group(2))}
        y = y[:m.start(4)] + ''.join(f'"r{r}", ' for r in range(4, 11) if r not in used) + y[m.start(4):]
    if y == code:
        return []
    out = [y]
    if re.search(r'(?m)^    return \(int\)\(v\d+\);\n\}\s*$', y) and y.count('return') == 1:
        out.append(re.sub(r'(?m)^    return \(int\)\(v\d+\);\n', '', re.sub(r'\bint (?=fn_)', 'void ', y, count=1)))
    return out


def post_increments(code):
    """[code]: `x + 1` stored back where the function ends with nothing to
    return, returning the value before: return x++ (fn_00131430)."""
    m = re.search(r'(?m)^    (\S.*) = \((?:u32|int|u16)\)\((v\d+) ([+-]) 1\);\n(?:    return;\n)?\}\s*$', code)
    if not m or not re.match(r'void fn_', code):
        return []
    out = []
    for t in ('u32', 'void*', 'int'):
        y = re.sub(r'\bvoid (?=fn_)', t + ' ', code[:m.start()], count=1)
        out.append(y + f'    return ({t}){m.group(1)}{m.group(3) * 2};\n}}')
        out.append(y + f'    {m.group(1)} = {m.group(2)} {m.group(3)} 1;\n    return ({t}){m.group(2)};\n}}')
        z = re.sub(rf'(?m)^( +){m.group(2)} = [^;]*;\n', '', y)
        z = re.sub(r'(?m)^    \} else \{\n(?=    \})', '', z)
        out.append(z + f'    return ({t}){m.group(1)}{m.group(3) * 2};\n}}')
    return out


'''
s=s.replace("def aligned_locals(code):",new+"def aligned_locals(code):",1).replace("'aligned_locals',","'aligned_locals', 'sc_clobbers', 'post_increments',",1)
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals sc_clobbers post_increments",1); open(p,'w').write(s)
def w(k,t): open(f'build/try/h14/{k}.cpp','w').write('#include "wkc2.h"\n'+t+'\n')
n=0
for p in ('int','u32'):
  for r in ('u32','void*'):
    for b in ('if ((u32)a0 > 28) return fn_005b38d0(0); return g_005b38d0_0[(u8)a0];','if ((u32)a0 <= 28) return g_005b38d0_0[(u8)a0]; return fn_005b38d0(0);'):
      w(f'c{n:02d}',f'extern "C" {{ extern {r} g_005b38d0_0[]; }}\nextern "C" {r} fn_005b38d0({p} a0) {{ {b} }}'); n+=1
n=0
ST='static int __attribute__((noinline)) stub_003eaf54(int p0, u8 p1, u8 p2, u8 p3, int p4) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }\n'
for d,a in (('extern u8 g[];','g[a1*3+61], g[a1*3+62], g[a1*3+63]'),('extern u8 g[][3];','g[a1][61], g[a1][62], g[a1][63]'),('struct T { u8 a, b, c; }; extern T g[];','g[a1+20].b, g[a1+20].c, g[a1+21].a'),('struct T { char p[61]; u8 t[1][3]; }; extern T g[];','g->t[a1][0], g->t[a1][1], g->t[a1][2]'),('extern u8 g[];','g[61+a1*3], (g+62)[a1*3], (g+63)[a1*3]'),('struct R { char p[61]; u8 a, b, c; }; extern u8 g[];','((R*)&g[a1*3])->a, ((R*)&g[a1*3])->b, ((R*)&g[a1*3])->c')):
  w(f'd{n:02d}',ST+f'#define g g_003eb270_0\nextern "C" {{ {d} }}\nextern "C" void fn_003eb270(int a0, int a1) {{ stub_003eaf54(a0, {a}, 0); }}'); n+=1
