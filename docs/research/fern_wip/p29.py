import json,os,re,subprocess
S='/tmp/claude-0/s/551377546439/scratchpad/'
subprocess.run(['python3',S+'p28.py'],capture_output=True)
B=json.load(open(S+'bodies.json')); H=open(S+'cc_head2.txt').read()
ST={'004f05ac':'extern "C" { static int __attribute__((noinline)) stub_004f05ac(script_value* p0, int p1, named_object* p2, int p3) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; } }\n'}
for a,l in B.items():
    n=[]
    for b in l:
        for c,s in ST.items():
            if 'fn_'+c in b and 'stub_'+c not in b:
                b=re.sub(r'(?:extern "C" )?\w+\*? fn_%s\([^;{]*\);\n?'%c,'',b)
                b=('' if b.startswith(('static','struct','extern')) else 'extern "C" ')+b
                b='// In the same file in the original: the call has no nop after it.\n'+s+b.replace('fn_'+c,'stub_'+c)
                b='static struct_marker'[:0]+b
        n.append(b)
    B[a]=n
for f in os.listdir(S+'extra'):
    x=open(S+'extra/'+f).read(); assert x.startswith(H),f
    B[f[:8]]=[x[len(H):].replace(' fn_'+f[:8]+'(',' F(')]
json.dump(B,open(S+'bodies.json','w')); print(len(B),sorted(B))
