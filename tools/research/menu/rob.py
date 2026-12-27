# rob.py: last-resort rewrite of a mode-2 template that does not compile: address arithmetic in u32
import re,subprocess,sys
def robust(s):
    i=s.index('fn_@A('); i=s.rindex('\n',0,i)+1; h,b=s[:i],s[i:]
    b=b.replace('(char*)','(u32)')
    k=b.index('{'); b=b[:k].replace('char*','u32')+re.sub(r'\bchar\* (v\d+|t\d+);',r'u32 \1;',b[k:])
    b=re.sub(r'(?<![\w.>])(v\d+|t\d+)\[(\d+|v\d+)\]',r'((u32*)\1)[\2]',b)
    for f in set(re.findall(r'(?:= |\((?:u32|int|void\*|u16|u8)\)\(?|\w\()\(?((?:fn|stub)_\w+)\(',b)):
        h=re.sub(r'\bvoid ((?:__attribute__\(\(noinline\)\) )?%s\()'%f,r'u32 \1',h)
        h=re.sub(r'(static u32 __attribute__\(\(noinline\)\) %s\([^)]*\) \{) (__asm__ volatile \()"" : :([^;]*;)'%f,r'\1 u32 r; \2"" : "=r"(r) :\3 return r;',h)
    return h+b
def fixcasts(s,t):
    """narrow casts of a pointer: through u32"""
    s=re.sub(r'\((u8|u16|s16|short|bool)\)\((\w+)\)(?!\()',r'(\1)(u32)(\2)',s)
    return s
