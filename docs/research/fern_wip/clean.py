"""clean.py "comment" name ADDR...: build/try/ke/ADDR.cpp (exact) -> $S/hand/name_ADDR.cpp, readable; kept only if it still matches"""
import sys,os,re,subprocess
S=os.environ['S']; com,name,*ad=sys.argv[1:]
import textwrap
for a in ad:
    t=open(f'build/try/ke/{a}.cpp').read()
    t=re.sub(r'\{ (static __attribute__)',r'{\n\1',t)
    for x,y in ((r'\bM\b',f'g_{a}_0'),(r'\bM_\b','Manager'),(r'\bRec\b','Record'),(r'(?<!\.)\bh\b','heap_ptr'),(r'\bs\b','size'),(r'\bs_\b','set'),(r'\bn\b(?!\\)','count')): t=re.sub(x,y,t) if x not in(r'\bn\b',) else t
    t=re.sub(r'(int|bool) fn_(\w+)\(Value\* a, int (?:n|count), int k\)',r'\1 fn_\2(Value* args, int argc, int context)',t); t=re.sub(r'\((k)\)','(context)',re.sub(r'\bint k\b','int context',t)) if 'int context)' in t else t; t=re.sub(r'\(Value\* a, (int|u32|u16) (n|count)\) \{(.*)',lambda m:f'(Value* args, {m[1]} argc) {{'+re.sub(r'(?<![.>\w])(n|count)\b(?!\()','argc',m[3]),t,flags=re.S)
    t=re.sub(r'(?<![.>])\ba\+\+','args++',t); t=re.sub(r'\(a \+','(args +',t); t=re.sub(r'(?<![.>\w])a\[','args[',t); t=re.sub(r'= a;','= args;',t); t=re.sub(r'(?<![.>\w])a (\+=|\+ )',r'args \1',t);  t=re.sub(r'(?<![.>\w])a->','args->',t); t=re.sub(r'\(Value\* a(?=[,)])','(Value* args',t); t=re.sub(r'\bfn_00041b4c\(a\+\+\)','fn_00041b4c(args++)',t); t=re.sub(r'\bfn_0004(\w+)\(a\)',r'fn_0004\1(args)',t); t=re.sub(r'\ba\[',r'args[',t) if 'Value* args' in t else t
    t=re.sub(r'\bfn_00041b([4d])(\w)\((&?)a\b',r'fn_00041b\1\2(\3args',t)
    if not re.search(r'(?<![.>\w])a = 0|float a',t.split('\n')[-3]): t=re.sub(r'\(Value\* a,','(Value* args,',t)
    if '(Value* args' in t and 'Value* args)' not in t.split('(Value* args')[0]: j=t.index('(Value* args'); t=re.sub(r'\bargs\b(?=[;,)])','a',t[:j]) + t[j:]
    t=re.sub(r'(stub_[0-9a-f]{8}\()a(?=[,)])',r'\1args',t); t=re.sub(r'\bu8 args\[','u8 a[',t)
    t=t.replace('float* c, Value* a)','float* c, Value* args)'); t=re.sub(r'\b((?:xyz|rgb|abc)\(\w+), a\b',r'\1, args',t); t=re.sub(r'(?<![.>\w])a \+ (\d)',r'args + \1',t); t=re.sub(r'(fn_00041b\w+)\(a\)',r'\1(args)',t); t=re.sub(r'\b(xyz|rgb)\(a,',r'\1(args,',t)
    t=re.sub(r'(->|\.)args\b',r'\1a',t); t=re.sub(r'\bG\b',f'g_{a}_0',t); t=re.sub(r'\bMg\b','Lists',t)
    if f'extern Manager g_{a}_0;' in t: t=t.replace(f'extern Manager* g_{a}_0;\n','')
    # drop unused prototypes and helpers
    body=t
    for d in re.findall(r'(?:int|float|void\*|u32) (fn_[0-9a-f]{8})\([^;{}]*\);',t):
        if len(re.findall(d,t))==1: t=re.sub(rf'(?:int|float|void\*|u32) {d}\([^;{{}}]*\); ?','',t)
    t=re.sub(r' void set\(\w+ v\) \{ ready = v; \}','',t)
    pn=[0]
    def pad(m): pn[0]+=1; return f'char pad_{pn[0]}['
    t=re.sub(r'\bchar (?:p\d*|q)\[',pad,t)
    t=t.replace('#include "wkc2.h"','/* '+'\n   '.join(textwrap.wrap(com,74))+' */\n#include "wkc2.h"\n')
    t=re.sub(r'(\};\n)',r'\1\n',t); t=re.sub(r'\n(extern "C")',r'\n\n\1',t)
    t=re.sub(r'\}\nextern "C" \{\n','\n',t)
    st='{BasedOnStyle: LLVM, IndentWidth: 4, ColumnLimit: 110, AllowShortFunctionsOnASingleLine: None, AllowShortBlocksOnASingleLine: Never, PointerAlignment: Left, IndentExternBlock: NoIndent, InsertBraces: true, AllowShortIfStatementsOnASingleLine: Never, MaxEmptyLinesToKeep: 1}'
    r=subprocess.run(['clang-format','--style='+st],input=t,text=True,capture_output=True); t=r.stdout or t
    f=f'build/try/ke/cl_{a}.cpp'; open(f,'w').write(t)
    r=subprocess.run(['python3','tools/try.py',f],capture_output=True,text=True).stdout
    ok='100.00% MATCH' in r and not re.search(r'\d\d\.\d\d% \n',r)
    if not ok:   # operand order follows the number of declarations before the function
        for n in range(1,61):
            u=t.replace('#include "wkc2.h"\n','#include "wkc2.h"\n\n// Unused: the order of two operands follows the number of declarations.\n'+'extern int '+', '.join(f'unused_{i}' for i in range(n))+';\n',1)
            open(f,'w').write(u)
            r=subprocess.run(['python3','tools/try.py',f],capture_output=True,text=True).stdout
            if '100.00% MATCH' in r and not re.search(r'\d\d\.\d\d% \n',r): ok=True; t=u; break
    print(a,ok, r.strip()[-60:] if not ok else '')
    if ok: open(f'{S}/hand/{name}_{a}.cpp','w').write(t)
