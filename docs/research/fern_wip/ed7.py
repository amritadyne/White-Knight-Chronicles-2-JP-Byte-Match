p='tools/forms.py'; s=open(p).read()
a=s.index("def sc_clobbers("); b=s.index("def post_increments("); f=s[a:b]
f=f.replace('''        y = y[:m.start(4)] + ''','''        extra = re.findall(r'"r"\\(sc(\\d+)\\)', m.group(2))
        y = y[:m.start(4)] + ''',1)
f=f.replace('''if r not in used) + y[m.start(4):]
''','''if r not in used) + y[m.start(4):]
        if extra and not re.sub(r'"r"\\(sc\\d+\\)|[, ]', '', m.group(2)):   # each register comes back changed
            y = y[:m.start(1)] + m.group(1) + ''.join(f', "+r"(sc{r})' for r in extra) + ' : ' + y[m.end(2):]
''')
s=s[:a]+f+s[b:]; open(p,'w').write(s)
