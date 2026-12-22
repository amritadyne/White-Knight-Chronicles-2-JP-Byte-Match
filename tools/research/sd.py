import difflib,re,subprocess,sys
d=subprocess.run(['python3','tools/try.py',sys.argv[1],'-d']+sys.argv[2:],capture_output=True,text=True).stdout
L=[l for l in d.split('\n')[1:] if '|' in l]
a=[re.sub(r'#.*','',l.split('|')[0][11:]).strip() for l in L]
b=[re.sub(r'<.*|#.*','',l.split('|')[1][10:]).strip() for l in L]
a=[x for x in a if x]; b=[x for x in b if x]
norm=lambda x: re.sub(r'(b\w*\s+(cr\d,)?)\S+$',r'\1',x)
for op in difflib.SequenceMatcher(None,[norm(x) for x in a],[norm(x) for x in b],autojunk=False).get_opcodes():
    if op[0]!='equal': print(op[1], op[0], a[op[1]:op[2]], '->', b[op[3]:op[4]])
