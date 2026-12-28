import re,glob,sys
F=sorted(glob.glob('a.cpp.[0-9]*'),key=lambda f:int(f.split('.')[2]))
def ins(f):
    t=open(f).read(); return re.split(r'\n(?=\((?:insn|jump_insn|call_insn|note|code_label|barrier))',t)
# find shift-right-by-1 result used in plus
last={}
for f in F:
    L=ins(f); out=[]
    for i,x in enumerate(L):
        if re.search(r'lshiftrt:SI .*\n? *\(const_int 1 \[',x):
            d=re.search(r'\(set \(reg[^ ]* (\d+)',x); 
            if not d: continue
            for y in L[i:i+6]:
                m=re.search(r'\(plus:SI \(reg[/\w:]* (\d+)[^)]*\)\s*\(reg[/\w:]* (\d+)',y)
                if m and d[1] in (m[1],m[2]): out.append(('half first' if m[1]==d[1] else 'lo first')+' %s,%s'%(m[1],m[2]))
    k=str(out)
    if k!=last.get('k'): print(f,k); last['k']=k
