import os, re, sys, html
raiz = sys.argv[1]
quebrados = []
for d, _, fs in os.walk(raiz):
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(d, f)
        t = open(p, encoding='utf-8').read()
        for m in re.finditer(r'(?:href|src)="([^"]+)"', t):
            u = html.unescape(m.group(1))
            if u.startswith(('http', 'mailto:', '#', 'data:', 'javascript:')):
                continue
            alvo = os.path.normpath(os.path.join(d, u.split('#')[0].split('?')[0]))
            if not os.path.exists(alvo):
                quebrados.append((os.path.relpath(p, raiz), u))
print(len(quebrados), 'quebrados')
for q in quebrados[:30]:
    print(q)
