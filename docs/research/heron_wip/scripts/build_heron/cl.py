# cl.py ADDR...: compact reading of the lifter's draft (casts and helper declarations dropped)
import sys,re,subprocess
for a in sys.argv[1:]:
    subprocess.run([sys.executable,'tools/lift_try.py',a],capture_output=True)
    t=open('build/try/f_%s.cpp'%a).read()
    U='unk_'+a+'_'
    ex=dict(re.findall(r'^extern \w+ (g_\w+?)(?:\[\])?;()',t,re.M))
    t=re.sub(r'\((?:unsigned |signed |const )*(?:struct )?(?:int|u8|s8|u16|s16|u32|s32|u64|s64|void|char|short|float|double|long long|bool|unk_\w+|vector float)\s*\**\)(?=[\(\w&*-])','',t)
    for _ in range(6): t=re.sub(r'(?<![\w])\((-?[\w.]+|&?\w+(?:->\w+|\.\w+)+|&\w+)\)',r'\1',t)
    for _ in range(3): t=re.sub(r'(?<=[(, ])\(((?:[^()]|\([^()]*\))*)\)(?=[,)])',r'\1',t)
    t=t.replace(U,'').replace('g_'+a+'_','G').replace('    ',' ')
    i=t.index('struct '); 
    h=t[:i]; b=t[i:]
    print('== '+a); print(' '.join(l for l in h.split('\n') if 'fn_' in l or 'stub' in l)[:3000])
    b=re.sub(r'^struct \w+;\n','',b,flags=re.M); b=re.sub(r'^ *(int|u32|void\*|float|u16|s64|u64|\w+\*) (t|v|f)\d+;\n','',b,flags=re.M)
    b=re.sub(r'\n +',' ',b); b=re.sub(r'\n+','\n',b); b=re.sub(r'char pad_end\[\w+\]; ','',b)
    b=re.sub(r'(\w+\()(\w+), (\w+), ',lambda m:m[0],b)
    print(b)
