# Confere os links internos (caminho e âncora) de uma saída do gerador: python3 checar_links.py saida/previa|saida/site
import os, re, sys, urllib.parse, collections
raiz = os.path.abspath(sys.argv[1])
ids_cache = {}
def ids_de(arq):
    if arq not in ids_cache:
        h = open(arq, encoding='utf-8').read()
        ids_cache[arq] = set(re.findall(r'\bid="([^"]+)"', h))
    return ids_cache[arq]
quebrados, ancoras = collections.Counter(), collections.Counter()
exemplos = {}
total = 0
for d, _, fs in os.walk(raiz):
    for f in fs:
        if not f.endswith('.html'): continue
        arq = os.path.join(d, f)
        h = open(arq, encoding='utf-8').read()
        for m in re.finditer(r'\b(?:href|src)="([^"]*)"', h):
            u = m.group(1)
            if not u or re.match(r'^(https?:|mailto:|tel:|data:|javascript:|//)', u): continue
            total += 1
            caminho, _, frag = u.partition('#')
            caminho = urllib.parse.unquote(caminho.split('?')[0])
            if caminho == '':
                alvo = arq
            elif caminho.startswith('/'):
                alvo = os.path.join(raiz, caminho.lstrip('/'))
            else:
                alvo = os.path.normpath(os.path.join(d, caminho))
            if os.path.isdir(alvo): alvo = os.path.join(alvo, 'index.html')
            if not os.path.exists(alvo):
                quebrados[u] += 1; exemplos.setdefault(u, arq); continue
            if frag and alvo.endswith('.html') and frag not in ids_de(alvo):
                ancoras[u] += 1; exemplos.setdefault(u, arq)
print(f'{total} links internos; {sum(quebrados.values())} caminhos quebrados; {sum(ancoras.values())} âncoras sem destino')
for u, n in list(quebrados.items())[:15]: print('  CAMINHO', n, u, '<-', exemplos[u].replace(raiz, ''))
for u, n in list(ancoras.items())[:15]: print('  ÂNCORA', n, u, '<-', exemplos[u].replace(raiz, ''))
