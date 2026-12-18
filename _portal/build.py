#!/usr/bin/env python3
"""Gera o portal da Via Simbólica como páginas estáticas.

    python3 build.py previa   -> saida/previa (links com index.html, formulário simulado, noindex)
    python3 build.py site     -> saida/site   (links limpos, canonical, sitemap; para o repositório)

O texto dos verbetes fica em conteudo/<tipo>/<slug>.md: linhas "chave: valor", uma linha "---"
e o corpo em markdown simples (## título, **negrito**, *itálico*). Os nomes em negrito que batem
com um verbete escrito viram link para ele.
"""
import html, json, os, re, shutil, sys
import html as html_lib
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dados as D

AQUI = os.path.dirname(os.path.abspath(__file__))
MODO = sys.argv[1] if len(sys.argv) > 1 else 'previa'
assert MODO in ('previa', 'site')
SAIDA = os.path.join(AQUI, 'saida', MODO)
DOMINIO = 'https://www.viasimbolica.com.br'
PREVIA = MODO == 'previa'
HOJE = date.today().isoformat()
APPS_SCRIPT = 'https://script.google.com/macros/s/AKfycbzlSehDlHXqCe-Wgx02_WAEtPvBhAuPBYfOpXM03Th8-OWeOS0ZXRS2SvNGPxpQSDgd/exec'
YOUTUBE_CANAL = 'https://www.youtube.com/@aviasimbolica'
INSTAGRAM = 'https://www.instagram.com/viasimbolica/'

esc = lambda s: html.escape(str(s), quote=True)
G = lambda g: f'<span class="glifo" aria-hidden="true">{g}{D.VS}</span>'

# ---------------------------------------------------------------- conteúdo
def ler_md(caminho):
    meta, corpo = {}, ''
    with open(caminho, encoding='utf-8') as f:
        txt = f.read()
    cab, _, corpo = txt.partition('\n---\n')
    for linha in cab.splitlines():
        if ':' in linha:
            k, v = linha.split(':', 1)
            meta[k.strip()] = v.strip()
    return meta, corpo.strip()

def existe(tipo, slug):
    return os.path.exists(os.path.join(AQUI, 'conteudo', tipo, slug + '.md'))

PLANETA = {p['slug']: p for p in D.PLANETAS}
SIGNO = {s['slug']: s for s in D.SIGNOS}

# nome em negrito -> caminho do verbete
ALVOS = {}
for p in D.PLANETAS:
    ALVOS[p['nome']] = ('planetas', p['slug'])
for s in D.SIGNOS:
    ALVOS[s['nome']] = ('signos', s['slug'])
for i, r in enumerate(D.ROMANOS, 1):
    ALVOS[f'Casa {r}'] = ('casas', f'casa-{i}')
for a in D.ASPECTOS:
    ALVOS[a['nome']] = ('aspectos', a['slug'])

def caminho_verbete(tipo, slug):
    return f'enciclopedia/{tipo}/{slug}/'

# ---------------------------------------------------------------- links
def link(origem, destino):
    """origem e destino são pastas do site ('' é a raiz). Destino pode ter #âncora ou ser arquivo."""
    ancora = ''
    if '#' in destino:
        destino, ancora = destino.split('#', 1)
        ancora = '#' + ancora
    if destino.startswith('http'):
        return destino + ancora
    if not PREVIA:
        return '/' + destino + ancora
    if destino and not destino.endswith('/') and '.' in destino.rsplit('/', 1)[-1]:
        alvo = destino  # arquivo
    else:
        alvo = destino + 'index.html'
    rel = os.path.relpath(alvo, origem or '.')
    return rel + ancora

def link_existente(origem, pagina):
    """Páginas que já existem no site (produtos). Na prévia, abrem o site no ar."""
    return f'{DOMINIO}/{pagina}' if PREVIA else f'/{pagina}'

def ativo(origem, secao):
    return ' aria-current="page"' if origem.startswith(secao) else ''

# ---------------------------------------------------------------- markdown mínimo
def inline(txt, origem, eu=None):
    t = esc(txt).replace('&quot;', '"').replace('&#x27;', "'")
    def negrito(m):
        nome = m.group(1)
        alvo = ALVOS.get(nome)
        if alvo and existe(*alvo) and alvo != eu:
            return f'<strong><a href="{link(origem, caminho_verbete(*alvo))}">{nome}</a></strong>'
        return f'<strong>{nome}</strong>'
    t = re.sub(r'\*\*(.+?)\*\*', negrito, t)
    t = re.sub(r'\*(.+?)\*', r'<em>\1</em>', t)
    t = re.sub(r'\[(.+?)\]\((.+?)\)', lambda m: f'<a href="{link(origem, m.group(2))}">{m.group(1)}</a>', t)
    return t

def md(corpo, origem, eu=None):
    partes = []
    for bloco in re.split(r'\n\s*\n', corpo.strip()):
        b = bloco.strip()
        if b.startswith('## '):
            titulo = b[3:].strip()
            ident = re.sub(r'[^a-z0-9]+', '-', titulo.lower().translate(str.maketrans('áàâãéêíóôõúüç', 'aaaaeeiooouuc'))).strip('-')
            partes.append(f'<h2 id="{ident}">{inline(titulo, origem, eu)}</h2>')
        else:
            partes.append(f'<p>{inline(" ".join(b.split()), origem, eu)}</p>')
    return '\n'.join(partes)

def secoes(corpo):
    return [l[3:].strip() for l in corpo.splitlines() if l.startswith('## ')]

def contar(corpo):
    return len(re.findall(r"[\wÀ-ÿ'-]+", corpo))

# ---------------------------------------------------------------- moldura
def cabeca(origem, titulo, descricao, ld=None, imagem='assets/portal/compartilhar.jpg', tipo='website', indexar=True):
    canon = DOMINIO + '/' + origem
    css = link(origem, 'assets/portal/portal.css')
    fontes = ''.join(
        f'<link rel="preload" href="{link(origem, "assets/fontes/" + f)}" as="font" type="font/woff2" crossorigin>'
        for f in ('Chillax-Variable.woff2', 'Satoshi-Variable.woff2'))
    ld_txt = ''
    if ld:
        ld_txt = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>'
    previa = '' if indexar else '<meta name="robots" content="noindex,follow">'
    if PREVIA:
        previa = ('<meta name="robots" content="noindex,nofollow">'
                  '<meta name="claude:search" content="Prévia do novo portal da Via Simbólica: uma enciclopédia gratuita de astrologia tradicional, '
                  'com os sete planetas, os signos, as casas e os aspectos explicados um a um, além das cartas, das aulas e da biblioteca de clássicos. '
                  'Páginas claras, cor azul, figuras recortadas de pinturas flamengas.">')
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titulo)}</title>
{previa}
<meta name="description" content="{esc(descricao)}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#f6f3ee">
<meta property="og:site_name" content="Via Simbólica">
<meta property="og:title" content="{esc(titulo)}">
<meta property="og:description" content="{esc(descricao)}">
<meta property="og:type" content="{tipo}">
<meta property="og:locale" content="pt_BR">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOMINIO}/{imagem}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{link(origem, 'assets/portal/favicon.svg')}" type="image/svg+xml">
{fontes}
<link rel="stylesheet" href="{css}">
{ld_txt}
</head>
<body>
'''

def topo(origem):
    faixa = '<div class="previa">Prévia do novo portal · ainda não publicada · os produtos abrem o site atual</div>' if PREVIA else ''
    itens = [('enciclopedia/', 'Enciclopédia'), ('biblioteca/', 'Biblioteca'), ('cartas/', 'Cartas'), ('aulas/', 'Aulas'), ('a-casa/', 'A casa')]
    nav = ''.join(f'<a href="{link(origem, d)}"{ativo(origem, d)}>{n}</a>' for d, n in itens)
    lupa = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
    nav += f'<a class="lupa" href="{link(origem, "busca/")}"{ativo(origem, "busca/")}>{lupa}<span>Busca</span></a>'
    return f'''{faixa}<a class="isca" href="#conteudo">Pular para o conteúdo</a>
<header class="topo"><div class="caixa">
<a class="marca" href="{link(origem, '')}" aria-label="Via Simbólica, página inicial"><img src="{link(origem, 'assets/marcas/principal-azul.svg')}" alt="Via Simbólica" width="122" height="74"></a>
<nav aria-label="Seções do portal">{nav}</nav>
</div></header>
<main id="conteudo">
'''

def rodape(origem):
    itens = [('enciclopedia/', 'Enciclopédia'), ('enciclopedia/planetas/', 'Os sete planetas'), ('enciclopedia/signos/', 'Os doze signos'),
             ('enciclopedia/casas/', 'As doze casas'), ('enciclopedia/aspectos/', 'Os cinco aspectos'), ('biblioteca/', 'Biblioteca'),
             ('enciclopedia/planetas-nos-signos/', 'Planetas nos signos'), ('enciclopedia/planetas-nas-casas/', 'Planetas nas casas'),
             ('cartas/', 'Cartas'), ('aulas/', 'Aulas'), ('a-casa/', 'A casa'), ('sobre/', 'Sobre a Via Simbólica'),
             ('busca/', 'Busca'), ('mapa-do-site/', 'Mapa do portal')]
    nav = ''.join(f'<a href="{link(origem, d)}">{n}</a>' for d, n in itens)
    return f'''</main>
<footer class="rodape"><div class="caixa">
<div><img src="{link(origem, 'assets/marcas/assinatura-claro.svg')}" alt="Via Simbólica" width="158" height="96">
<p>A Via Simbólica é uma pesquisa sobre o simbolismo, a astrologia e a literatura, conduzida por Guilherme Santana. Este portal reúne o que ela produz, aberto a quem quiser aprender.</p></div>
<nav aria-label="Mapa do portal">{nav}<a href="{YOUTUBE_CANAL}">YouTube</a><a href="{INSTAGRAM}">Instagram</a></nav>
</div></footer>
<script src="{link(origem, 'assets/portal/portal.js')}" defer></script>
{HOT if PREVIA else ''}
</body>
</html>
'''

def trilha(origem, passos):
    itens = [f'<a href="{link(origem, "")}">Início</a>']
    for destino, nome in passos[:-1]:
        itens.append(f'<a href="{link(origem, destino)}">{esc(nome)}</a>')
    itens.append(f'<span aria-current="page">{esc(passos[-1][1])}</span>')
    sep = '<span aria-hidden="true">›</span>'
    return f'<nav class="trilha caixa" aria-label="Você está em">{sep.join(itens)}</nav>'

def ld_trilha(passos):
    lista = [{'@type': 'ListItem', 'position': 1, 'name': 'Início', 'item': DOMINIO + '/'}]
    for i, (destino, nome) in enumerate(passos, 2):
        lista.append({'@type': 'ListItem', 'position': i, 'name': nome, 'item': f'{DOMINIO}/{destino}'})
    return {'@type': 'BreadcrumbList', 'itemListElement': lista}

AUTOR = {'@type': 'Person', 'name': 'Guilherme Santana', 'url': DOMINIO + '/sobre/'}
EDITORA = {'@type': 'Organization', 'name': 'Via Simbólica', 'url': DOMINIO + '/',
           'logo': DOMINIO + '/assets/portal/logo.png', 'sameAs': [INSTAGRAM, YOUTUBE_CANAL]}

def capa(origem, rotulo, titulo, linha, figura=None, acoes='', h='h1', antes=''):
    fig = ''
    if figura:
        fig = f'<div class="figura"><img src="{link(origem, "assets/portal/figuras/" + figura + ".webp")}" alt="" loading="eager" decoding="async"></div>'
    return f'''<section class="capa"><div class="caixa">
<div class="texto">{antes}<p class="rotulo">{rotulo}</p><{h}>{titulo}</{h}>{f'<p class="linha-fina">{linha}</p>' if linha else ''}{f'<div class="acoes">{acoes}</div>' if acoes else ''}</div>
{fig}</div></section>
'''

def inscricao(origem, titulo='Uma carta por dia, no seu e-mail', texto=None, botao_ouro=True):
    texto = texto or ('As Correspondências são cartas que Guilherme Santana escreve todos os dias, às 18h, sobre astrologia, '
                      'literatura e a vida. São gratuitas, e você pode responder a cada uma: elas são escritas como se fossem só para você.')
    cls = 'ouro' if botao_ouro else 'claro'
    return f'''<section class="secao noite" aria-labelledby="inscricao-titulo"><div class="caixa inscricao" id="inscricao">
<div><p class="rotulo">Correspondências</p><h2 id="inscricao-titulo">{titulo}</h2><p class="intro">{texto}</p>
<p><a href="{link(origem, 'cartas/')}">Ver as cartas já enviadas</a></p></div>
<div>
<form novalidate data-previa="{'1' if PREVIA else '0'}">
<label>Seu nome<input id="insc-nome" name="nome" type="text" autocomplete="name" required minlength="2" maxlength="80"></label>
<label>Seu e-mail<input id="insc-email" name="email" type="email" inputmode="email" autocomplete="email" required maxlength="120" placeholder="voce@exemplo.com"></label>
<label class="promessa"><input id="insc-promessa" name="promessa" type="checkbox"> Tenho a disposição de ler as cartas todos os dias.</label>
<label class="isca" aria-hidden="true">Não preencha<input name="site" type="text" tabindex="-1" autocomplete="off"></label>
<p class="erro" role="alert"></p>
<button class="botao {cls}" type="submit">Quero receber as cartas</button>
</form>
<div class="feito" role="status"><h3>Inscrição recebida</h3>
<p>Pronto, <span data-nome></span>. As cartas vão para <span data-email></span>, com o remetente Via Simbólica. A sua primeira chega em até um dia.</p>
<p>Se não a encontrar, procure na aba Promoções ou no spam e marque o remetente como contato; assim as seguintes chegam direto na caixa de entrada.</p>
{'<p><small>Esta é a prévia: nenhum dado foi enviado.</small></p>' if PREVIA else ''}</div>
</div></div></section>
'''

def texto_de(html):
    m = re.search(r'<main id="conteudo">(.*?)</main>', html, re.S)
    corpo = m.group(1) if m else html
    corpo = re.sub(r'<section class="secao noite".*?</section>', ' ', corpo, flags=re.S)  # a inscrição repete em toda página
    corpo = re.sub(r'<(script|style|svg|nav)\b.*?</\1>', ' ', corpo, flags=re.S)
    corpo = re.sub(r'<[^>]+>', ' ', corpo)
    return html_lib.unescape(re.sub(r'\s+', ' ', corpo)).strip()

INDICE = []

def escrever(destino, conteudo):
    if destino.endswith('/') or destino == '':
        tit = re.search(r'<h1>(.*?)</h1>', conteudo, re.S)
        des = re.search(r'<meta name="description" content="([^"]*)"', conteudo)
        rot = re.search(r'<p class="rotulo">([^<]*)</p>', conteudo)
        if tit:
            INDICE.append({'t': html_lib.unescape(re.sub(r'<[^>]+>', '', tit.group(1))), 'u': destino,
                           's': html_lib.unescape(rot.group(1)) if rot else '', 'r': html_lib.unescape(des.group(1)) if des else '',
                           'x': texto_de(conteudo)[:700], 'e': destino in ESQUELETOS})
    caminho = os.path.join(SAIDA, destino, 'index.html') if (destino == '' or destino.endswith('/')) else os.path.join(SAIDA, destino)
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(conteudo)
    PAGINAS.append(destino)

PAGINAS = []
HOT = r'''<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>'''

# ---------------------------------------------------------------- verbetes
def quadro_planeta(p, origem):
    s_nome = lambda i: D.SIGNOS[i]['nome']
    dig = D.DIGNIDADES[p['slug']]
    dom = [s_nome(i) for i, v in sorted(dig.items()) if v == 'D']
    exi = [s_nome(i) for i, v in sorted(dig.items()) if v == 'X']
    linhas = [('Verbo', p['infinitivo'].capitalize()), ('Faculdade', p['faculdade']), ('Domicílio', ' e '.join(dom)),
              ('Exaltação', s_nome(D.EXALTACAO[p['slug']])), ('Exílio', ' e '.join(exi)), ('Queda', s_nome(D.QUEDA[p['slug']])),
              ('Seita', p['seita']), ('Alegria', f'Casa {D.ROMANOS[p["casa_alegria"] - 1]}'), ('Natureza', p['natureza']),
              ('Elemento', p['elemento']), ('Idade', p['idade']), ('Dia', p['dia'])]
    return ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in linhas)

def pagina_verbete(tipo, slug, nome_secao, itens, quadro_fn, chamada):
    meta, corpo = ler_md(os.path.join(AQUI, 'conteudo', tipo, slug + '.md'))
    origem = caminho_verbete(tipo, slug)
    titulo = meta['titulo']
    passos = [('enciclopedia/', 'Enciclopédia'), (f'enciclopedia/{tipo}/', nome_secao), (origem, titulo)]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', 'headline': titulo, 'description': meta['resumo'], 'inLanguage': 'pt-BR',
         'author': AUTOR, 'publisher': EDITORA, 'mainEntityOfPage': DOMINIO + '/' + origem, 'dateModified': HOJE,
         'wordCount': contar(corpo), 'isPartOf': {'@type': 'CreativeWorkSeries', 'name': 'Enciclopédia Via Simbólica'}},
        ld_trilha(passos)]}
    t_seo = f'{titulo} na astrologia tradicional · Via Simbólica'
    out = cabeca(origem, t_seo, meta['resumo'], ld, tipo='article') + topo(origem)
    out += trilha(origem, passos)
    item = next(i for i in itens if i['slug'] == slug)
    selo = f'<span class="glifo selo-glifo" aria-hidden="true">{item["glifo"]}{D.VS}</span>' if item.get('glifo') else ''
    out += capa(origem, f'Enciclopédia · {nome_secao}', esc(titulo), esc(meta['resumo']), meta.get('figura'), antes=selo)
    # navegação anterior / seguinte entre os escritos
    escritos = [i for i in itens if existe(tipo, i['slug'])]
    k = [i['slug'] for i in escritos].index(slug)
    ant = escritos[k - 1] if k > 0 else None
    seg = escritos[k + 1] if k + 1 < len(escritos) else None
    passos_html = '<nav class="passos" aria-label="Outros verbetes">'
    passos_html += f'<a href="{link(origem, caminho_verbete(tipo, ant["slug"]))}">← {esc(ant.get("titulo", ant["nome"]))}</a>' if ant else '<span></span>'
    passos_html += f'<a href="{link(origem, caminho_verbete(tipo, seg["slug"]))}">{esc(seg.get("titulo", seg["nome"]))} →</a>' if seg else '<span></span>'
    passos_html += '</nav>'
    sumario = ''.join(f'<li><a href="#{re.sub(r"[^a-z0-9]+", "-", s.lower().translate(str.maketrans("áàâãéêíóôõúüç", "aaaaeeiooouuc"))).strip("-")}">{esc(s)}</a></li>' for s in secoes(corpo))
    out += f'''<div class="caixa verbete">
<article>{md(corpo, origem, (tipo, slug))}{passos_html}</article>
<aside>
<div><p class="rotulo azul">Quadro</p><dl class="quadro">{quadro_fn(item, origem)}</dl></div>
<div><p class="rotulo azul">Neste verbete</p><ul class="lista-links">{sumario}</ul></div>
{chamada(item, origem)}
</aside></div>
'''
    if tipo == 'planetas':
        out += f'<section class="secao branco cruzamentos"><div class="caixa">{grades_do_planeta(origem, item)}</div></section>'
    elif tipo == 'signos':
        out += f'<section class="secao branco cruzamentos"><div class="caixa">{grade_do_signo(origem, item)}</div></section>'
    elif tipo == 'casas':
        out += f'<section class="secao branco cruzamentos"><div class="caixa">{grade_da_casa(origem, item["n"])}</div></section>'
    out += inscricao(origem)
    out += rodape(origem)
    escrever(origem, out)

def chamada_mapa(item, origem):
    nome = item['nome']
    artigo = {'Lua': 'a sua Lua', 'Sol': 'o seu Sol'}.get(nome, f'o seu {nome}' if nome in ('Mercúrio', 'Júpiter', 'Saturno', 'Marte') else f'a sua {nome}')
    pergunta = f'Onde está {artigo}?'
    return f'''<a class="chamada" href="{link_existente(origem, 'mapa-natal')}"><b>{pergunta}</b>
<span>O Mapa Natal lê o seu céu inteiro, planeta por planeta e casa por casa, num livro com o seu nome.</span></a>'''

def ref(origem, tipo, slug, texto):
    """Nome com link para o verbete, se ele já está escrito; senão, só o nome."""
    return f'<a href="{link(origem, caminho_verbete(tipo, slug))}">{texto}</a>' if existe(tipo, slug) else texto

def lista_nomes(nomes):
    nomes = list(nomes)
    if not nomes:
        return 'Nenhum planeta'
    return nomes[0] if len(nomes) == 1 else ', '.join(nomes[:-1]) + ' e ' + nomes[-1]

def quadro_signo(s, origem):
    i = next(k for k, x in enumerate(D.SIGNOS) if x['slug'] == s['slug'])
    pl = lambda slug: ref(origem, 'planetas', slug, PLANETA[slug]['nome'])
    exalt = [pl(p) for p, k in D.EXALTACAO.items() if k == i]
    exilio = [pl(p['slug']) for p in D.PLANETAS if D.DIGNIDADES[p['slug']].get(i) == 'X']
    queda = [pl(p) for p, k in D.QUEDA.items() if k == i]
    oposto = D.SIGNOS[(i + 6) % 12]
    linhas = [('Elemento', s['elemento']), ('Modo', s['modo']), ('Estação', s['estacao'] + ', no hemisfério norte'),
              ('Senhor', pl(s['regente'])), ('Exaltação', lista_nomes(exalt)), ('Exílio', lista_nomes(exilio)),
              ('Queda', lista_nomes(queda)), ('Signo oposto', ref(origem, 'signos', oposto['slug'], oposto['nome'])),
              ('Casa afim', ref(origem, 'casas', f'casa-{i + 1}', f'Casa {D.ROMANOS[i]}'))]
    return ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in linhas)

def chamada_signos(item, origem):
    return f'''<a class="chamada" href="{link_existente(origem, 'mapa-natal')}"><b>Onde está {item['nome']} no seu mapa?</b>
<span>Todo mapa tem os doze signos: cada um começa uma das suas casas. O Mapa Natal mostra em que parte da sua vida mora cada um.</span></a>'''

def quadro_casa(c, origem):
    i = c['n'] - 1
    s = D.SIGNOS[i]
    oposta = (i + 6) % 12
    alegria = [ref(origem, 'planetas', p['slug'], p['nome']) for p in D.PLANETAS if p['casa_alegria'] == c['n']]
    eixo = f'Casas {D.ROMANOS[min(i, oposta)]} e {D.ROMANOS[max(i, oposta)]}'
    tipo = 'Angular' if c['n'] in (1, 4, 7, 10) else ('Sucedente' if c['n'] in (2, 5, 8, 11) else 'Cadente')
    linhas = [('Campo', c['campo']), ('Signo afim', ref(origem, 'signos', s['slug'], s['nome'])),
              ('Elemento', s['elemento']), ('Posição', tipo), ('Casa oposta', ref(origem, 'casas', f'casa-{oposta + 1}', f'Casa {D.ROMANOS[oposta]}')),
              ('Eixo', eixo), ('Alegria de', lista_nomes(alegria) if alegria else 'Nenhum planeta')]
    return ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in linhas)

def chamada_casas(item, origem):
    return f'''<a class="chamada" href="{link_existente(origem, 'mapa-natal')}"><b>Que signo abre a sua {item['nome']}?</b>
<span>O signo da cúspide dá o tom, e o senhor dele leva o assunto para outra parte do mapa. O Mapa Natal lê as doze casas, uma a uma.</span></a>'''

def quadro_aspecto(a, origem):
    k = next(j for j, x in enumerate(D.ASPECTOS) if x['slug'] == a['slug'])
    signos = {'conjuncao': 'O mesmo signo', 'sextil': 'Dois signos de distância', 'quadratura': 'Três signos de distância',
              'trigono': 'Quatro signos de distância', 'oposicao': 'Seis signos de distância'}[a['slug']]
    planeta = {'sextil': 'venus', 'quadratura': 'marte', 'trigono': 'jupiter', 'oposicao': 'saturno'}.get(a['slug'])
    elementos = {'conjuncao': 'O mesmo signo', 'sextil': 'Fogo com ar, terra com água', 'quadratura': 'O mesmo modo: cardinal com cardinal, fixo com fixo, mutável com mutável',
                 'trigono': 'O mesmo elemento', 'oposicao': 'O mesmo modo, e fogo com ar, terra com água'}[a['slug']]
    linhas = [('Distância', a['graus']), ('Pelos signos', signos), ('Natureza', ref(origem, 'planetas', planeta, 'De ' + PLANETA[planeta]['nome']) if planeta else 'A dos planetas que se juntam'),
              ('Signos envolvidos', elementos)]
    return ''.join(f'<div><dt>{x}</dt><dd>{y}</dd></div>' for x, y in linhas)

def chamada_aspectos(item, origem):
    return f'''<a class="chamada" href="{link_existente(origem, 'mapa-natal')}"><b>Que aspectos há no seu céu?</b>
<span>O Mapa Natal lê os aspectos entre os seus planetas, um a um, com a natureza de cada um.</span></a>'''

# ---------------------------------------------------------------- cruzamentos (planeta em signo, planeta em casa)
FEM = {'lua', 'venus'}
POSICAO = {n: ('Angular' if n in (1, 4, 7, 10) else 'Sucedente' if n in (2, 5, 8, 11) else 'Cadente') for n in range(1, 13)}
ANGULO = {1: 'Ascendente', 4: 'Fundo do Céu', 7: 'Descendente', 10: 'Meio do Céu'}
NOMES_COND = {'D': 'Domicílio', 'E': 'Exaltação', 'X': 'Exílio', 'Q': 'Queda'}
ESQUELETOS = set()   # páginas que ainda não têm texto: na prévia aparecem; no site, ficam fora do índice
_META = {}

def adj(p, masc, fem):
    return fem if p['slug'] in FEM else masc

def minus(t):
    return t[0].lower() + t[1:] if t[:2] in ('O ', 'A ') else t

def contrai(frase):
    f = frase[0].lower() + frase[1:]
    for a, c in (('os ', 'dos '), ('as ', 'das '), ('o ', 'do '), ('a ', 'da ')):
        if f.startswith(a):
            return c + f[len(a):]
    return 'de ' + f

def negritar(texto, nome):
    return texto.replace(nome, f'**{nome}**', 1) if '**' not in texto else texto

def meta_de(tipo, slug):
    if (tipo, slug) not in _META:
        _META[(tipo, slug)] = ler_md(os.path.join(AQUI, 'conteudo', tipo, slug + '.md')) if existe(tipo, slug) else ({}, '')
    return _META[(tipo, slug)]

def imagem_signo(s):
    sec = secoes(meta_de('signos', s['slug'])[1])
    return sec[0] if sec else f'{s["elemento"]} {s["modo"].lower()}'

def idx_signo(s):
    return next(k for k, x in enumerate(D.SIGNOS) if x['slug'] == s['slug'])

def condicoes(p, i):
    d = D.DIGNIDADES[p['slug']].get(i)
    c = []
    if d == 'D': c.append('D')
    if D.EXALTACAO[p['slug']] == i: c.append('E')
    if d == 'X': c.append('X')
    if D.QUEDA[p['slug']] == i: c.append('Q')
    return c

def nome_condicao(p, c):
    if not c:
        return adj(p, 'Peregrino', 'Peregrina')
    return ' e '.join(NOMES_COND[x] if k == 0 else NOMES_COND[x].lower() for k, x in enumerate(c))

def rege_um(p):
    return sum(1 for v in D.DIGNIDADES[p['slug']].values() if v == 'D') == 1

def frase_condicao(p, s, c):
    P, S = p['titulo'], s['nome']
    if c == ['D', 'E']:
        return f'{P} está em casa em {S}, um dos signos que rege, e também se exalta ali: é a sua melhor condição.'
    if c == ['X', 'Q']:
        return f'{P} está em exílio e em queda em {S}: as duas condições contrárias se somam.'
    if c == ['D']:
        return f'{P} está em casa em {S}: é {"o único signo" if rege_um(p) else "um dos signos"} que rege, e ali a força se exprime como é.'
    if c == ['E']:
        return f'{P} se exalta em {S}: é como um hóspede de honra, num signo que não é o seu, mas o eleva.'
    if c == ['X']:
        return f'{P} está em exílio em {S}, o signo oposto {"ao seu domicílio" if rege_um(p) else "a um dos seus domicílios"}: é como um estrangeiro que não fala a língua.'
    if c == ['Q']:
        return f'{P} está em queda em {S}, o signo oposto ao da sua exaltação: é como um rei que perdeu o trono.'
    return f'{P} não tem em {S} nenhuma das quatro dignidades: está {adj(p, "peregrino", "peregrina")}, como quem está de passagem.'

def frase_senhor(p, s):
    r = PLANETA[s['regente']]
    if r['slug'] == p['slug']:
        return f'{p["titulo"]} é {adj(p, "o próprio senhor", "a própria senhora")} de {s["nome"]}: governa o signo em que está.'
    return (f'O senhor de {s["nome"]} é {minus(r["titulo"])}: para ver como {minus(p["titulo"])} age aqui, '
            f'olhe também onde {minus(r["titulo"])} está, e como está.')

def slug_ps(p, s): return f'{p["slug"]}-em-{s["slug"]}'
def slug_pc(p, n): return f'{p["slug"]}-na-casa-{n}'
def caminho_ps(p, s): return f'enciclopedia/planetas-nos-signos/{slug_ps(p, s)}/'
def caminho_pc(p, n): return f'enciclopedia/planetas-nas-casas/{slug_pc(p, n)}/'
def nome_ps(p, s): return f'{p["nome"]} em {s["nome"]}'
def nome_pc(p, n): return f'{p["nome"]} na Casa {D.ROMANOS[n - 1]}'

def grade_mini(origem, titulo, itens, rotulo='Cruzamentos'):
    """itens: (destino, marca_html, nome, etiqueta, atual)"""
    cel = ''
    for destino, marca, nome, etiqueta, atual in itens:
        cur = ' aria-current="page"' if atual else ''
        cel += f'<a href="{link(origem, destino)}"{cur}>{marca}<b>{nome}</b><i>{etiqueta}</i></a>'
    return f'<div class="bloco-mini"><p class="rotulo azul">{rotulo}</p><h2>{titulo}</h2><div class="mini-grade">{cel}</div></div>'

def numeral(n):
    return f'<span class="numeral" aria-hidden="true">{D.ROMANOS[n - 1]}</span>'

def grades_do_planeta(origem, p, sig_atual=None, casa_atual=None, so=None):
    out = ''
    if so in (None, 'signos'):
        itens = [(caminho_ps(p, s), G(s['glifo']), f'em {s["nome"]}', nome_condicao(p, condicoes(p, i)) if condicoes(p, i) else '·', s['slug'] == sig_atual)
                 for i, s in enumerate(D.SIGNOS)]
        out += grade_mini(origem, f'{p["titulo"]} nos doze signos', itens)
    if so in (None, 'casas'):
        itens = [(caminho_pc(p, n), numeral(n), f'na Casa {D.ROMANOS[n - 1]}', 'alegria' if p['casa_alegria'] == n else POSICAO[n].lower(), n == casa_atual)
                 for n in range(1, 13)]
        out += grade_mini(origem, f'{p["titulo"]} nas doze casas', itens)
    return out

def grade_do_signo(origem, s, plan_atual=None):
    i = idx_signo(s)
    itens = [(caminho_ps(p, s), G(p['glifo']), p['nome'], nome_condicao(p, condicoes(p, i)) if condicoes(p, i) else '·', p['slug'] == plan_atual)
             for p in D.PLANETAS]
    return grade_mini(origem, f'Os sete planetas em {s["nome"]}', itens)

def grade_da_casa(origem, n, plan_atual=None):
    itens = [(caminho_pc(p, n), G(p['glifo']), p['nome'], 'alegria' if p['casa_alegria'] == n else '·', p['slug'] == plan_atual)
             for p in D.PLANETAS]
    return grade_mini(origem, f'Os sete planetas na Casa {D.ROMANOS[n - 1]}', itens)

def em_preparo(titulo_secao):
    if PREVIA:
        txt = ('<b>Lugar do texto.</b> Aqui entra a leitura desta combinação: como a força age nesse modo e nessa condição, '
               'com exemplos. O que está acima sai dos dados e dos verbetes; esta parte é escrita à mão.')
    else:
        txt = '<b>Em preparo.</b> Este verbete ainda está sendo escrito.'
    ident = re.sub(r'[^a-z0-9]+', '-', titulo_secao.lower().translate(str.maketrans('áàâãéêíóôõúüç', 'aaaaeeiooouuc'))).strip('-')
    return f'<h2 id="{ident}">{esc(titulo_secao)}</h2>\n<div class="em-preparo">{txt}</div>'

def layout_cruzamento(origem, tipo, slug, corpo_html, secs, quadro_html, chamada_html, passos_html, grades_html):
    sumario = ''.join(f'<li><a href="#{re.sub(r"[^a-z0-9]+", "-", s.lower().translate(str.maketrans("áàâãéêíóôõúüç", "aaaaeeiooouuc"))).strip("-")}">{esc(s)}</a></li>' for s in secs)
    return f'''<div class="caixa verbete">
<article>{corpo_html}{passos_html}</article>
<aside>
<div><p class="rotulo azul">Quadro</p><dl class="quadro">{quadro_html}</dl></div>
<div><p class="rotulo azul">Neste verbete</p><ul class="lista-links">{sumario}</ul></div>
{chamada_html}
</aside></div>
<section class="secao branco cruzamentos"><div class="caixa">{grades_html}</div></section>
'''

def pagina_planeta_signo(p, s):
    i = idx_signo(s)
    slug = slug_ps(p, s)
    origem = caminho_ps(p, s)
    titulo = nome_ps(p, s)
    c = condicoes(p, i)
    mp, _ = meta_de('planetas', p['slug'])
    ms, _ = meta_de('signos', s['slug'])
    cond_curta = {(): f'está {adj(p, "peregrino", "peregrina")}', ('D',): 'está em casa', ('E',): 'se exalta', ('X',): 'está em exílio',
                  ('Q',): 'está em queda', ('D', 'E'): f'está em casa e {adj(p, "exaltado", "exaltada")}', ('X', 'Q'): 'está em exílio e em queda'}[tuple(c)]
    resumo = f'{p["titulo"]} em {s["nome"]}: a força que {p["verbo"]}, no modo {contrai(imagem_signo(s))}. Ali, {cond_curta}.'
    meta, corpo = meta_de('planetas-nos-signos', slug)
    escrito = bool(corpo)
    if escrito:
        resumo = meta.get('resumo', resumo)
        corpo_html = md(corpo, origem, ('planetas-nos-signos', slug))
        secs = secoes(corpo)
    else:
        ESQUELETOS.add(origem)
        partes = [
            ('A natureza', negritar(mp.get('resumo', ''), p['nome'])),
            ('O modo', negritar(ms.get('resumo', ''), s['nome'])),
            ('A condição', frase_condicao(p, s, c) + ' ' + frase_senhor(p, s)),
        ]
        corpo_html = ''
        for t, txt in partes:
            ident = re.sub(r'[^a-z0-9]+', '-', t.lower().translate(str.maketrans('áàâãéêíóôõúüç', 'aaaaeeiooouuc'))).strip('-')
            corpo_html += f'<h2 id="{ident}">{t}</h2>\n<p>{inline(txt, origem)}</p>\n'
        corpo_html += em_preparo(f'{titulo} no mapa')
        secs = [t for t, _ in partes] + [f'{titulo} no mapa']
    passos = [('enciclopedia/', 'Enciclopédia'), ('enciclopedia/planetas-nos-signos/', 'Planetas nos signos'), (origem, titulo)]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', 'headline': f'{titulo} na astrologia tradicional', 'description': resumo, 'inLanguage': 'pt-BR',
         'author': AUTOR, 'publisher': EDITORA, 'mainEntityOfPage': DOMINIO + '/' + origem, 'dateModified': HOJE,
         'isPartOf': {'@type': 'CreativeWorkSeries', 'name': 'Enciclopédia Via Simbólica'}},
        ld_trilha(passos)]}
    out = cabeca(origem, f'{titulo} na astrologia tradicional · Via Simbólica', resumo, ld, tipo='article', indexar=escrito) + topo(origem)
    out += trilha(origem, passos)
    selo = f'<span class="selo-glifo duplo" aria-hidden="true">{G(p["glifo"])}{G(s["glifo"])}</span>'
    out += capa(origem, 'Enciclopédia · Planetas nos signos', esc(titulo), esc(resumo), ms.get('figura'), antes=selo)
    ant, seg = D.SIGNOS[(i - 1) % 12], D.SIGNOS[(i + 1) % 12]
    passos_html = (f'<nav class="passos" aria-label="Outros verbetes"><a href="{link(origem, caminho_ps(p, ant))}">← {esc(nome_ps(p, ant))}</a>'
                   f'<a href="{link(origem, caminho_ps(p, seg))}">{esc(nome_ps(p, seg))} →</a></nav>')
    r = PLANETA[s['regente']]
    quadro = [('Planeta', ref(origem, 'planetas', p['slug'], p['nome'])), ('Signo', ref(origem, 'signos', s['slug'], s['nome'])),
              ('Condição', nome_condicao(p, c)), ('Senhor do signo', ref(origem, 'planetas', r['slug'], r['nome'])),
              ('Elemento', s['elemento']), ('Modo', s['modo']), ('Seita do planeta', p['seita'])]
    quadro_html = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in quadro)
    grades = grades_do_planeta(origem, p, sig_atual=s['slug'], so='signos') + grade_do_signo(origem, s, plan_atual=p['slug'])
    out += layout_cruzamento(origem, 'planetas-nos-signos', slug, corpo_html, secs, quadro_html, chamada_mapa(p, origem), passos_html, grades)
    out += inscricao(origem)
    out += rodape(origem)
    escrever(origem, out)

def pagina_planeta_casa(p, n):
    c = D.CASAS[n - 1]
    R = D.ROMANOS[n - 1]
    slug = slug_pc(p, n)
    origem = caminho_pc(p, n)
    titulo = nome_pc(p, n)
    mp, _ = meta_de('planetas', p['slug'])
    mc, _ = meta_de('casas', f'casa-{n}')
    resumo = f'{p["titulo"]} na Casa {R}: a força que {p["verbo"]}, no campo {contrai(c["campo"])}.'
    meta, corpo = meta_de('planetas-nas-casas', slug)
    escrito = bool(corpo)
    if escrito:
        resumo = meta.get('resumo', resumo)
        corpo_html = md(corpo, origem, ('planetas-nas-casas', slug))
        secs = secoes(corpo)
    else:
        ESQUELETOS.add(origem)
        if n in ANGULO:
            pos = f'A Casa {R} é angular: começa no {ANGULO[n]}, um dos quatro ângulos do mapa, e as casas angulares são as mais fortes.'
        elif POSICAO[n] == 'Sucedente':
            pos = f'A Casa {R} é sucedente: vem logo depois de um ângulo.'
        else:
            pos = f'A Casa {R} é cadente: fica entre a casa sucedente e o ângulo seguinte.'
        if p['casa_alegria'] == n:
            pos += f' E é aqui que {minus(p["titulo"])} tem a sua alegria: a casa em que se sente bem.'
        else:
            outro = next((q for q in D.PLANETAS if q['casa_alegria'] == n), None)
            if outro:
                pos += f' Quem tem a sua alegria nesta casa é {minus(outro["titulo"])}.'
        partes = [
            ('A natureza', negritar(mp.get('resumo', ''), p['nome'])),
            ('O campo', negritar(mc.get('resumo', c['resumo']), f'Casa {R}')),
            ('A posição', pos),
        ]
        corpo_html = ''
        for t, txt in partes:
            ident = re.sub(r'[^a-z0-9]+', '-', t.lower().translate(str.maketrans('áàâãéêíóôõúüç', 'aaaaeeiooouuc'))).strip('-')
            corpo_html += f'<h2 id="{ident}">{t}</h2>\n<p>{inline(txt, origem)}</p>\n'
        corpo_html += em_preparo(f'{titulo} no mapa')
        secs = [t for t, _ in partes] + [f'{titulo} no mapa']
    passos = [('enciclopedia/', 'Enciclopédia'), ('enciclopedia/planetas-nas-casas/', 'Planetas nas casas'), (origem, titulo)]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', 'headline': f'{titulo} na astrologia tradicional', 'description': resumo, 'inLanguage': 'pt-BR',
         'author': AUTOR, 'publisher': EDITORA, 'mainEntityOfPage': DOMINIO + '/' + origem, 'dateModified': HOJE,
         'isPartOf': {'@type': 'CreativeWorkSeries', 'name': 'Enciclopédia Via Simbólica'}},
        ld_trilha(passos)]}
    out = cabeca(origem, f'{titulo} na astrologia tradicional · Via Simbólica', resumo, ld, tipo='article', indexar=escrito) + topo(origem)
    out += trilha(origem, passos)
    selo = f'<span class="selo-glifo duplo" aria-hidden="true">{G(p["glifo"])}{numeral(n)}</span>'
    out += capa(origem, 'Enciclopédia · Planetas nas casas', esc(titulo), esc(resumo), mc.get('figura'), antes=selo)
    ant, seg = (n - 2) % 12 + 1, n % 12 + 1
    passos_html = (f'<nav class="passos" aria-label="Outros verbetes"><a href="{link(origem, caminho_pc(p, ant))}">← {esc(nome_pc(p, ant))}</a>'
                   f'<a href="{link(origem, caminho_pc(p, seg))}">{esc(nome_pc(p, seg))} →</a></nav>')
    afim = D.SIGNOS[n - 1]
    alegria = 'Sim' if p['casa_alegria'] == n else next((f'De {q["nome"]}' for q in D.PLANETAS if q['casa_alegria'] == n), 'De nenhum planeta')
    quadro = [('Planeta', ref(origem, 'planetas', p['slug'], p['nome'])), ('Casa', ref(origem, 'casas', f'casa-{n}', f'Casa {R}')),
              ('Campo', c['campo']), ('Posição', POSICAO[n]), ('Alegria', alegria),
              ('Signo afim', ref(origem, 'signos', afim['slug'], afim['nome'])), ('Seita do planeta', p['seita'])]
    quadro_html = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in quadro)
    grades = grades_do_planeta(origem, p, casa_atual=n, so='casas') + grade_da_casa(origem, n, plan_atual=p['slug'])
    out += layout_cruzamento(origem, 'planetas-nas-casas', slug, corpo_html, secs, quadro_html, chamada_mapa(p, origem), passos_html, grades)
    out += inscricao(origem)
    out += rodape(origem)
    escrever(origem, out)

def tabela_casas(origem):
    cab = ''.join(f'<th scope="col"{" class=ang" if n in ANGULO else ""}><a href="{link(origem, caminho_verbete("casas", f"casa-{n}"))}">{D.ROMANOS[n - 1]}</a></th>' for n in range(1, 13))
    linhas = ''
    for p in D.PLANETAS:
        cel = ''
        for n in range(1, 13):
            marca, cls = ('A', 'E') if p['casa_alegria'] == n else ('·', 'n')
            nome = nome_pc(p, n)
            cel += f'<td><a class="dig {cls}" href="{link(origem, caminho_pc(p, n))}" title="{nome}" aria-label="{nome}{": alegria" if cls == "E" else ""}">{marca}</a></td>'
        linhas += f'<tr><th scope="row"><span class="glifo" style="color:var(--azul);margin-right:8px">{p["glifo"]}{D.VS}</span>{ref(origem, "planetas", p["slug"], p["nome"])}</th>{cel}</tr>'
    return f'''<div class="tabela" role="region" aria-label="Tabela: os sete planetas nas doze casas" tabindex="0"><table>
<thead><tr><th></th>{cab}</tr></thead><tbody>{linhas}</tbody></table></div>
<div class="legenda"><span><b>A</b> a alegria do planeta</span><span>· as outras casas</span><span>Casas I, IV, VII e X: angulares</span><span>Cada casa da tabela abre o verbete</span></div>'''

def pagina_planetas_nos_signos():
    origem = 'enciclopedia/planetas-nos-signos/'
    passos = [('enciclopedia/', 'Enciclopédia'), (origem, 'Planetas nos signos')]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': 'Os planetas nos signos', 'url': DOMINIO + '/' + origem, 'inLanguage': 'pt-BR', 'publisher': EDITORA},
        ld_trilha(passos)]}
    out = cabeca(origem, 'Os planetas nos signos: as 84 combinações · Via Simbólica',
                 'Os sete planetas nos doze signos: a natureza de cada força, o modo de cada signo e a condição de cada planeta, em 84 verbetes.', ld) + topo(origem)
    out += trilha(origem, passos)
    out += capa(origem, 'Enciclopédia · Cruzamentos', 'Os planetas nos signos',
                'Natureza, modo e condição: a natureza vem do planeta; o modo e a condição, do signo. Sete forças em doze maneiras dão 84 combinações.',
                'anjos-musicos')
    blocos = ''
    for p in D.PLANETAS:
        itens = [(caminho_ps(p, s), G(s['glifo']), f'em {s["nome"]}', nome_condicao(p, condicoes(p, i)) if condicoes(p, i) else '·', False)
                 for i, s in enumerate(D.SIGNOS)]
        blocos += grade_mini(origem, f'{p["titulo"]} nos doze signos', itens, rotulo=p['nome'])
    out += f'''<section class="secao"><div class="caixa"><p class="rotulo azul">A tabela</p><h2>Sete planetas, doze signos</h2>
<p class="intro">Cada casa da tabela abre um verbete. As letras marcam as quatro condições: o planeta em casa, exaltado, em exílio ou em queda. Onde não há letra, o planeta está peregrino.</p>
{tabela_dignidades(origem, links=True)}</div></section>
<section class="secao branco cruzamentos"><div class="caixa">{blocos}</div></section>'''
    out += inscricao(origem)
    out += rodape(origem)
    escrever(origem, out)

def pagina_planetas_nas_casas():
    origem = 'enciclopedia/planetas-nas-casas/'
    passos = [('enciclopedia/', 'Enciclopédia'), (origem, 'Planetas nas casas')]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': 'Os planetas nas casas', 'url': DOMINIO + '/' + origem, 'inLanguage': 'pt-BR', 'publisher': EDITORA},
        ld_trilha(passos)]}
    out = cabeca(origem, 'Os planetas nas casas: as 84 combinações · Via Simbólica',
                 'Os sete planetas nas doze casas: cada força agindo num campo da vida, em 84 verbetes.', ld) + topo(origem)
    out += trilha(origem, passos)
    out += capa(origem, 'Enciclopédia · Cruzamentos', 'Os planetas nas casas',
                'Um planeta dentro de uma casa é uma força agindo naquele campo da vida, com a sua natureza, no tom do signo. Sete forças em doze campos dão 84 combinações.',
                'mulheres-com-ancinhos')
    blocos = ''
    for p in D.PLANETAS:
        itens = [(caminho_pc(p, n), numeral(n), f'na Casa {D.ROMANOS[n - 1]}', 'alegria' if p['casa_alegria'] == n else POSICAO[n].lower(), False)
                 for n in range(1, 13)]
        blocos += grade_mini(origem, f'{p["titulo"]} nas doze casas', itens, rotulo=p['nome'])
    out += f'''<section class="secao"><div class="caixa"><p class="rotulo azul">A tabela</p><h2>Sete planetas, doze casas</h2>
<p class="intro">Cada casa da tabela abre um verbete. A letra marca a alegria de cada planeta, a casa em que ele se sente bem: Mercúrio na I, a Lua na III, Vênus na V, Marte na VI, o Sol na IX, Júpiter na XI, Saturno na XII.</p>
{tabela_casas(origem)}</div></section>
<section class="secao branco cruzamentos"><div class="caixa">{blocos}</div></section>'''
    out += inscricao(origem)
    out += rodape(origem)
    escrever(origem, out)

# ---------------------------------------------------------------- índices
def cartao_item(origem, tipo, item, titulo, texto, glifo=None, rotulo=None):
    g = f'<span class="glifo" style="font-size:34px;color:var(--azul);line-height:1" aria-hidden="true">{glifo}{D.VS}</span>' if glifo else ''
    r = f'<span class="rotulo">{rotulo}</span>' if rotulo else ''
    if existe(tipo, item['slug']):
        return f'<a class="cartao" href="{link(origem, caminho_verbete(tipo, item["slug"]))}">{g}{r}<h3>{titulo}</h3><p>{texto}</p><span class="mais">Ler o verbete</span></a>'
    return f'<div class="cartao preparo">{g}{r}<h3>{titulo}</h3><p>{texto}</p><span class="selo">Em preparo</span></div>'

def tabela_dignidades(origem, links=False):
    cab = ''.join(f'<th scope="col"><a href="{link(origem, caminho_verbete("signos", s["slug"]))}"><span class="glifo">{s["glifo"]}{D.VS}</span>{s["nome"][:3]}</a></th>' for s in D.SIGNOS)
    linhas = ''
    for p in D.PLANETAS:
        cel = ''
        for i, s in enumerate(D.SIGNOS):
            c = condicoes(p, i)
            m = ''.join(c)
            nome = nome_condicao(p, c).lower()
            classe = c[0] if c else 'n'
            rot = f'{p["nome"]} em {s["nome"]}: {nome}'
            if links:
                cel += f'<td><a class="dig {classe}" href="{link(origem, caminho_ps(p, s))}" title="{rot}" aria-label="{rot}">{m or "·"}</a></td>'
            else:
                cel += f'<td><span class="dig {classe}" title="{rot}" aria-label="{rot}">{m or "·"}</span></td>'
        alvo = f'<a href="{link(origem, caminho_verbete("planetas", p["slug"]))}">{p["nome"]}</a>' if existe('planetas', p['slug']) else p['nome']
        linhas += f'<tr><th scope="row"><span class="glifo" style="color:var(--azul);margin-right:8px">{p["glifo"]}{D.VS}</span>{alvo}</th>{cel}</tr>'
    return f'''<div class="tabela" role="region" aria-label="Tabela das dignidades: planetas e signos" tabindex="0"><table>
<thead><tr><th></th>{cab}</tr></thead><tbody>{linhas}</tbody></table></div>
<div class="legenda"><span><b>D</b> domicílio</span><span><b>E</b> exaltação</span><span><b>X</b> exílio</span><span><b>Q</b> queda</span><span>· peregrino</span>{'<span>Cada casa da tabela abre o verbete</span>' if links else ''}</div>'''

def roda_svg(origem):
    import math
    cx = cy = 260; r1, r2, r3 = 112, 210, 236
    partes = []
    for i, s in enumerate(D.SIGNOS):
        # Áries começa à esquerda (no Ascendente) e o zodíaco corre no sentido anti-horário, como no mapa
        a0 = math.radians(180 + i * 30); a1 = math.radians(180 + (i + 1) * 30)
        def pt(r, a): return (cx + r * math.cos(a), cy - r * math.sin(a))
        p0, p1, p2, p3 = pt(r2, a0), pt(r2, a1), pt(r1, a1), pt(r1, a0)
        d = f'M{p0[0]:.1f},{p0[1]:.1f} A{r2},{r2} 0 0 1 {p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} A{r1},{r1} 0 0 0 {p3[0]:.1f},{p3[1]:.1f} Z'
        am = math.radians(180 + i * 30 + 15)
        gx, gy = pt(182, am); nx, ny = pt(138, am)
        forma = f'<path d="{d}" fill="#ffffff" stroke="#d5d0c8" stroke-width="1"/>' \
                f'<text x="{gx:.1f}" y="{gy + 9:.1f}" text-anchor="middle" font-family="Glifos" font-size="26" fill="#4f66a1">{s["glifo"]}{D.VS}</text>' \
                f'<text x="{nx:.1f}" y="{ny + 4:.1f}" text-anchor="middle" font-family="Satoshi, sans-serif" font-size="11.5" fill="#2e2e2e">{s["nome"]}</text>'
        if existe('signos', s['slug']):
            partes.append(f'<a href="{link(origem, caminho_verbete("signos", s["slug"]))}" aria-label="{s["nome"]}">{forma}</a>')
        else:
            partes.append(f'<g aria-label="{s["nome"]}">{forma}</g>')
    estacoes = []
    for k, (nome, ini) in enumerate([('primavera', 0), ('verão', 3), ('outono', 6), ('inverno', 9)]):
        am = math.radians(180 + ini * 30 + 45)
        x, y = cx + r3 * math.cos(am), cy - r3 * math.sin(am)
        estacoes.append(f'<text x="{x:.1f}" y="{y + 4:.1f}" text-anchor="middle" font-family="Satoshi, sans-serif" font-size="12" letter-spacing="2" fill="#5e5e5e">{nome.upper()}</text>')
    centro = f'<circle cx="{cx}" cy="{cy}" r="{r1 - 1}" fill="#17274f"/><text x="{cx}" y="{cy - 4}" text-anchor="middle" font-family="Chillax, sans-serif" font-size="19" fill="#f2f2f2">a roda</text><text x="{cx}" y="{cy + 20}" text-anchor="middle" font-family="Chillax, sans-serif" font-size="19" fill="#f2f2f2">do ano</text>'
    return f'<svg viewBox="0 0 520 520" role="img" aria-label="A roda do ano: os doze signos e as quatro estações">{"".join(estacoes)}{"".join(partes)}{centro}</svg>'

def pagina_enciclopedia():
    origem = 'enciclopedia/'
    passos = [(origem, 'Enciclopédia')]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': 'Enciclopédia de astrologia tradicional', 'url': DOMINIO + '/' + origem, 'inLanguage': 'pt-BR', 'publisher': EDITORA},
        ld_trilha(passos)]}
    out = cabeca(origem, 'Enciclopédia de astrologia tradicional · Via Simbólica',
                 'Os sete planetas, os doze signos, as doze casas e os cinco aspectos da astrologia tradicional, explicados um a um, de graça.', ld) + topo(origem)
    out += capa(origem, 'Enciclopédia', 'As letras do céu',
                'Sete planetas, doze signos, doze casas, cinco aspectos. Com eles se lê qualquer mapa. Cada verbete explica uma coisa só, do que se vê no céu ao que ela significa na sua vida.',
                'mulher-lendo')
    blocos = [
        ('planetas', 'Os sete planetas', '7', 'As forças que movem o homem, da Lua a Saturno, cada uma com o seu verbo.'),
        ('signos', 'Os doze signos', '12', 'As doze maneiras que uma força tem de ser, tiradas das estações do ano.'),
        ('casas', 'As doze casas', '12', 'Os campos da vida em que tudo acontece, da chegada ao mundo às provações.'),
        ('aspectos', 'Os cinco aspectos', '5', 'As relações entre os planetas, medidas pela distância entre eles.'),
    ]
    cards = ''.join(f'<a class="cartao" href="{link(origem, f"enciclopedia/{t}/")}"><span class="num">{n}</span><h3>{nome}</h3><p>{txt}</p><span class="mais">Abrir</span></a>' for t, nome, n, txt in blocos)
    out += f'<section class="secao"><div class="caixa"><p class="rotulo azul">Por onde começar</p><h2>Quatro partes</h2><p class="intro">Os planetas são as forças; os signos, o modo de cada uma; as casas, o campo da vida em que ela age; os aspectos, a relação entre elas.</p><div class="grade">{cards}</div></div></section>'
    out += secao_verbos(origem)
    cruz = [('enciclopedia/planetas-nos-signos/', 'Planetas nos signos', '84', 'Cada força em cada maneira: a Lua em Áries, Vênus em Touro, Saturno em Libra.'),
            ('enciclopedia/planetas-nas-casas/', 'Planetas nas casas', '84', 'Cada força em cada campo da vida: o Sol na Casa X, Marte na Casa VII.')]
    cards2 = ''.join(f'<a class="cartao" href="{link(origem, d)}"><span class="num">{n}</span><h3>{nome}</h3><p>{txt}</p><span class="mais">Abrir</span></a>' for d, nome, n, txt in cruz)
    out += f'''<section class="secao"><div class="caixa"><p class="rotulo azul">168 cruzamentos</p><h2>As combinações</h2>
<p class="intro">Com as quatro partes se leem as combinações: cada planeta em cada signo, cada planeta em cada casa. Um planeta está em casa em certos signos, exaltado num, em exílio noutros, em queda num último; a tabela mostra as quatro condições, e cada casa dela abre um verbete.</p>
<div class="grade" style="margin-bottom:34px">{cards2}</div>
{tabela_dignidades(origem, links=True)}</div></section>'''
    out += inscricao(origem)
    out += rodape(origem)
    escrever(origem, out)

def secao_verbos(origem, titulo='Sete forças, sete verbos'):
    itens = ''.join(
        f'<a href="{link(origem, caminho_verbete("planetas", p["slug"]))}">{G(p["glifo"])}<b>{p["nome"]}</b><i>{p["verbo"]}</i></a>'
        for p in D.PLANETAS)
    return f'''<section class="secao branco"><div class="caixa"><p class="rotulo azul">A escada dos planetas</p><h2>{titulo}</h2>
<p class="intro">A Lua recebe, Mercúrio liga, Vênus une, o Sol ordena, Marte corta, Júpiter expande, Saturno limita. Quem aprende a escada dos planetas aprende, sem perceber, a ordem das faculdades do homem.</p>
<div class="verbos">{itens}</div></div></section>'''

def pagina_planetas():
    origem = 'enciclopedia/planetas/'
    passos = [('enciclopedia/', 'Enciclopédia'), (origem, 'Os sete planetas')]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': 'Os sete planetas na astrologia tradicional', 'url': DOMINIO + '/' + origem, 'inLanguage': 'pt-BR', 'author': AUTOR, 'publisher': EDITORA},
        ld_trilha(passos)]}
    out = cabeca(origem, 'Os sete planetas na astrologia tradicional · Via Simbólica',
                 'A Lua, Mercúrio, Vênus, o Sol, Marte, Júpiter e Saturno: as sete forças que movem o homem, na ordem em que estão no céu.', ld) + topo(origem)
    out += trilha(origem, passos)
    out += capa(origem, 'Enciclopédia · Planetas', 'Os sete planetas',
                'No céu há sete astros errantes, visíveis sem instrumento nenhum. Cada um é a imagem de uma das sete forças que movem o homem, e cada força tem o seu verbo.',
                'anjo-anunciacao')
    degraus = ''.join(
        f'<li><a href="{link(origem, caminho_verbete("planetas", p["slug"]))}">{G(p["glifo"])}<span><b>{p["titulo"]}</b><i>{p["faculdade"]}</i></span><em>{p["infinitivo"]}</em></a></li>'
        for p in D.PLANETAS)
    out += f'''<section class="secao"><div class="caixa"><p class="rotulo azul">A escada</p><h2>Da Terra a Saturno</h2>
<p class="intro">Os planetas não estão uns ao lado dos outros, como bolas de gude sobre uma mesa. Estão em níveis, como numa escada que sobe da Terra. Você, enquanto corpo, é a Terra: o astro mais próximo, a Lua, figura a faculdade mais próxima das coisas enquanto corpo; o mais distante, Saturno, guarda o que há de menos corporal nelas, que é o conceito.</p>
<ol class="escada">{degraus}</ol>
<p class="escada terra">A Terra · o seu corpo</p>
</div></section>'''
    espelho = [('Câncer', 'Lua', 'Leão', 'Sol'), ('Gêmeos', 'Mercúrio', 'Virgem', 'Mercúrio'), ('Touro', 'Vênus', 'Libra', 'Vênus'),
               ('Áries', 'Marte', 'Escorpião', 'Marte'), ('Peixes', 'Júpiter', 'Sagitário', 'Júpiter'), ('Aquário', 'Saturno', 'Capricórnio', 'Saturno')]
    linhas = ''.join(f'<div><dt>{a} · {b}</dt><dd>{c} · {d}</dd></div>' for a, b, c, d in espelho)
    out += f'''<section class="secao"><div class="caixa verbete" style="padding-block:0">
<article>
<h2 id="a-ordem-caldaica">A ordem caldaica e as casas dos planetas</h2>
<p>A ordem das esferas, da Lua a Saturno, chama-se <strong>ordem caldaica</strong>. E dela não sai só o significado das forças: sai também o dos signos, por meio daquilo que a tradição chama regência, ou domicílio, isto é, o signo em que cada planeta está em casa.</p>
<p>Faça a conta. Ponha as duas luzes no centro: a Lua em Câncer, o Sol em Leão, dois signos vizinhos, os do alto verão. Agora caminhe para os dois lados ao mesmo tempo, subindo a escada das esferas. Os signos vizinhos das luzes são de Mercúrio: Gêmeos, antes de Câncer, e Virgem, depois de Leão. Os seguintes são de Vênus: Touro e Libra. Depois, de Marte: Áries e Escorpião. Depois, de Júpiter: Peixes e Sagitário. E, nas pontas, de Saturno: Aquário e Capricórnio. As luzes regem um signo cada; os cinco errantes regem dois, um de cada lado, em espelho. O significado dos signos não é arbitrário: deriva do simbolismo dos planetas, que deriva da ordem em que os planetas estão no céu em relação a nós.</p>
<h2 id="a-seita">Forças do dia e da noite</h2>
<p>A tradição reparte ainda as forças pela hora. O Sol, Júpiter e Saturno são forças do dia; a Lua, Vênus e Marte, forças da noite; Mercúrio acompanha a hora em que estiver. A isso a tradição chama <strong>seita</strong>.</p>
<h2 id="sete-movimentos">Sete movimentos num só ato</h2>
<p>Os sete não trabalham em fila, um de cada vez, como numa repartição em que cada guichê espera o anterior. Trabalham juntos, num só ato. Há um bolo sobre a mesa. Que ele está ali, deste tamanho e com este cheiro, quem percebe é a Lua. Se é grande ou pequeno, se dá para todos, quem mede é Mercúrio. Quem o deseja é Vênus. E quem decide comê-lo ou deixá-lo onde está é o Sol. Esse quadro é fixo: não há um único ser humano que não funcione segundo esta dinâmica. O que varia de um para outro é o arranjo, e é o arranjo o que o céu do nascimento de cada um insinua.</p>
<h2 id="as-idades">As idades do homem</h2>
<p>Ptolomeu, no <em>Tetrabiblos</em>, distribui as idades do homem pelos sete planetas, na mesma ordem. O bebê só tem Lua: recebe, e mais nada. A criança aprende o nome das coisas: Mercúrio. O adolescente descobre do que gosta: Vênus. O jovem quer ser alguém, quer ter um centro: o Sol. O homem feito sai ao mundo e se gasta pelo que quer: Marte. Mais tarde, goza do fruto do que fez: Júpiter. E o velho se contrai e guarda: Saturno. Nenhuma idade morre: a Lua do bebê continua no velho.</p>
</article>
<aside><div><p class="rotulo azul">O espelho das casas</p><dl class="quadro">{linhas}</dl></div>
<a class="chamada" href="{link(origem, 'cartas/5-sete-planetas-sete-faculdades/')}"><b>Leia a carta nº 5</b><span>Sete planetas, sete faculdades: a carta em que esta escada foi apresentada aos leitores das Correspondências.</span></a>
</aside></div></section>'''
    out += inscricao(origem)
    out += rodape(origem)
    escrever(origem, out)

def pagina_signos():
    origem = 'enciclopedia/signos/'
    passos = [('enciclopedia/', 'Enciclopédia'), (origem, 'Os doze signos')]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': 'Os doze signos na astrologia tradicional', 'url': DOMINIO + '/' + origem, 'inLanguage': 'pt-BR', 'publisher': EDITORA},
        ld_trilha(passos)]}
    out = cabeca(origem, 'Os doze signos na astrologia tradicional · Via Simbólica',
                 'Áries, Touro, Gêmeos, Câncer, Leão, Virgem, Libra, Escorpião, Sagitário, Capricórnio, Aquário e Peixes: as doze maneiras de ser, tiradas das estações do ano.', ld) + topo(origem)
    out += trilha(origem, passos)
    out += capa(origem, 'Enciclopédia · Signos', 'Os doze signos',
                'O signo não muda a força, mas dá forma ao seu ser. Os doze signos são as doze maneiras de uma força agir, e cada uma é tirada de um momento do ano.',
                'mulheres-com-ancinhos')
    cards = ''.join(cartao_item(origem, 'signos', s, s['nome'], f'{s["elemento"]} {s["modo"].lower()} · {s["estacao"].lower()} · regido por {PLANETA[s["regente"]]["titulo"].replace("O ", "o ").replace("A ", "a ")}', s['glifo']) for s in D.SIGNOS)
    out += f'''<section class="secao"><div class="caixa roda"><div><p class="rotulo azul">A roda do ano</p><h2>Doze momentos do ano</h2>
<p class="intro">Cada signo é um momento das estações, na convenção do hemisfério norte, onde a astrologia nasceu: Áries abre a primavera, Câncer o verão, Libra o outono, Capricórnio o inverno. Cada estação tem três signos: o que começa, o que mantém, o que adapta.</p></div>
{roda_svg(origem)}</div></section>
<section class="secao"><div class="caixa"><p class="rotulo azul">Os doze</p><h2>Signo por signo</h2><div class="grade">{cards}</div></div></section>'''
    out += inscricao(origem)
    out += rodape(origem)
    escrever(origem, out)

def pagina_casas():
    origem = 'enciclopedia/casas/'
    passos = [('enciclopedia/', 'Enciclopédia'), (origem, 'As doze casas')]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': 'As doze casas na astrologia tradicional', 'url': DOMINIO + '/' + origem, 'inLanguage': 'pt-BR', 'publisher': EDITORA},
        ld_trilha(passos)]}
    out = cabeca(origem, 'As doze casas do mapa natal · Via Simbólica',
                 'As doze casas da astrologia tradicional: os campos da vida em que os planetas agem, da Casa I à Casa XII.', ld) + topo(origem)
    out += trilha(origem, passos)
    out += capa(origem, 'Enciclopédia · Casas', 'As doze casas',
                'Se os planetas são os personagens e os signos o figurino, as casas são o cenário: os campos da vida em que tudo acontece.',
                'casal-na-roca')
    cards = ''.join(cartao_item(origem, 'casas', dict(slug=f'casa-{c["n"]}'), f'Casa {D.ROMANOS[c["n"] - 1]}', c['resumo']) for c in D.CASAS)
    out += f'''<section class="secao"><div class="caixa"><p class="rotulo azul">Os doze campos</p><h2>Casa por casa</h2><div class="grade">{cards}</div></div></section>
<section class="secao branco"><div class="caixa"><p class="rotulo azul">Laboratório</p><h2>A esfera das casas em três dimensões</h2>
<p class="intro">Como o céu é dividido em doze setores? Uma página para girar a esfera com as mãos e ver as casas pelos sistemas de Regiomontano, Campanus e Plácido.</p>
<a class="botao primario" href="{link_existente(origem, 'aula/esfera-das-casas/')}">Abrir a esfera</a></div></section>'''
    out += inscricao(origem)
    out += rodape(origem)
    escrever(origem, out)

def pagina_aspectos():
    origem = 'enciclopedia/aspectos/'
    passos = [('enciclopedia/', 'Enciclopédia'), (origem, 'Os cinco aspectos')]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': 'Os cinco aspectos da astrologia tradicional', 'url': DOMINIO + '/' + origem, 'inLanguage': 'pt-BR', 'publisher': EDITORA},
        ld_trilha(passos)]}
    out = cabeca(origem, 'Os cinco aspectos na astrologia tradicional · Via Simbólica',
                 'Conjunção, sextil, quadratura, trígono e oposição: as cinco relações entre os planetas na astrologia tradicional.', ld) + topo(origem)
    out += trilha(origem, passos)
    out += capa(origem, 'Enciclopédia · Aspectos', 'Os cinco aspectos',
                'Os aspectos são a relação entre dois planetas, medida pela distância entre eles no zodíaco. A astrologia tradicional conta cinco, e cada um tem a natureza de um planeta.',
                'concerto')
    cards = ''.join(cartao_item(origem, 'aspectos', a, a['nome'], f'{a["graus"]} · {a["natureza"]}', a['glifo']) for a in D.ASPECTOS)
    out += f'<section class="secao"><div class="caixa"><p class="rotulo azul">As cinco relações</p><h2>Aspecto por aspecto</h2><div class="grade">{cards}</div></div></section>'
    out += inscricao(origem)
    out += rodape(origem)
    escrever(origem, out)

# ---------------------------------------------------------------- cartas
def pagina_cartas():
    origem = 'cartas/'
    passos = [(origem, 'Cartas')]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': 'Correspondências', 'url': DOMINIO + '/' + origem, 'inLanguage': 'pt-BR', 'author': AUTOR, 'publisher': EDITORA},
        ld_trilha(passos)]}
    out = cabeca(origem, 'Correspondências: as cartas de Guilherme Santana · Via Simbólica',
                 'Uma carta por dia, no seu e-mail, às 18h, sobre astrologia, literatura e a vida. As cartas já enviadas, e como recebê-las.', ld) + topo(origem)
    out += trilha(origem, passos)
    out += capa(origem, 'Correspondências', 'As cartas',
                'Todos os dias, às 18h, uma carta no e-mail de cada leitor. Quem chega começa pela primeira: quando termina de ler, responde, e recebe a seguinte, uma a uma, até alcançar a carta do dia.',
                'mulher-escrevendo', acoes=f'<a class="botao ouro" href="#inscricao">Quero receber</a>')
    itens = ''
    for c in D.CARTAS:
        dentro = f'<span class="rotulo">Carta nº {c["n"]}</span><h3>{esc(c["titulo"])}</h3><p><q>{esc(c["trecho"])}</q></p>'
        if c.get('inteira'):
            itens += f'<li><a class="cartao" href="{link(origem, f"cartas/{c["n"]}-{c["slug"]}/")}">{dentro}<span class="mais">Ler a carta inteira</span></a></li>'
        else:
            itens += f'<li><div class="cartao">{dentro}<span class="selo">Chega por e-mail</span></div></li>'
    out += f'''<section class="secao"><div class="caixa"><p class="rotulo azul">Até aqui</p><h2>As cartas já enviadas</h2>
<p class="intro">Cada carta é escrita como se fosse só para quem a recebe, e chega inteira por e-mail. Aqui fica o começo de cada uma; a nº 5 está aberta para quem quiser conhecê-las.</p>
<ol class="cartas">{itens}</ol></div></section>'''
    out += inscricao(origem, botao_ouro=False)
    out += rodape(origem)
    escrever(origem, out)

def pagina_carta_inteira(c):
    origem = f'cartas/{c["n"]}-{c["slug"]}/'
    passos = [('cartas/', 'Cartas'), (origem, f'Carta nº {c["n"]}')]
    with open(os.path.join(AQUI, 'conteudo', 'cartas', f'{c["n"]}.md'), encoding='utf-8') as f:
        corpo = f.read()
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', 'headline': f'Carta nº {c["n"]} · {c["titulo"]}', 'inLanguage': 'pt-BR', 'author': AUTOR, 'publisher': EDITORA,
         'mainEntityOfPage': DOMINIO + '/' + origem, 'isPartOf': {'@type': 'CreativeWorkSeries', 'name': 'Correspondências'}},
        ld_trilha(passos)]}
    out = cabeca(origem, f'{c["titulo"]} · Carta nº {c["n"]} · Via Simbólica', c['trecho'], ld, tipo='article') + topo(origem)
    out += trilha(origem, passos)
    out += capa(origem, f'Correspondências · Carta nº {c["n"]}', esc(c['titulo']), '', 'mulher-escrevendo')
    out += f'''<div class="caixa verbete"><article>{md(corpo, origem)}
<nav class="passos" aria-label="Cartas"><a href="{link(origem, 'cartas/')}">← Todas as cartas</a><a href="#inscricao">Receber as próximas →</a></nav></article>
<aside><div><p class="rotulo azul">Para continuar</p><ul class="lista-links">
<li><a href="{link(origem, 'enciclopedia/planetas/')}">Os sete planetas</a></li>{''.join(f'<li><a href="{link(origem, caminho_verbete("planetas", p["slug"]))}">{p["titulo"]}</a></li>' for p in D.PLANETAS)}
</ul></div></aside></div>'''
    out += inscricao(origem)
    out += rodape(origem)
    escrever(origem, out)

# ---------------------------------------------------------------- aulas
def miniatura(v, origem):
    play = '<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30" fill="none" stroke="#f2f2f2" stroke-width="2"/><path d="M26 20 L46 32 L26 44 Z" fill="#f2f2f2"/></svg>'
    img = '' if PREVIA else f'<img src="https://i.ytimg.com/vi/{v["id"]}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360">'
    return f'<div class="miniatura">{img}{play}</div>'

def pagina_aulas():
    origem = 'aulas/'
    passos = [(origem, 'Aulas')]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': 'Aulas e vídeos da Via Simbólica', 'url': DOMINIO + '/' + origem, 'inLanguage': 'pt-BR', 'publisher': EDITORA},
        ld_trilha(passos)]}
    out = cabeca(origem, 'Aulas e vídeos de astrologia tradicional · Via Simbólica',
                 'As aulas e os programas ao vivo da Via Simbólica, com o vídeo do YouTube e os verbetes de cada assunto.', ld) + topo(origem)
    out += trilha(origem, passos)
    out += capa(origem, 'Aulas e vídeos', 'As aulas',
                'Os vídeos do canal da Via Simbólica, cada um na sua página, com o assunto ligado aos verbetes da enciclopédia.', 'evangelista-grisalha')
    def bloco(lista, rot, tit):
        cards = ''.join(f'<a class="cartao" href="{link(origem, "aulas/" + v["slug"] + "/")}">{miniatura(v, origem)}<span class="rotulo">{v["tipo"]} · {v["duracao"]}</span><h3>{esc(v["titulo"])}</h3></a>' for v in lista)
        return f'<section class="secao"><div class="caixa"><p class="rotulo azul">{rot}</p><h2>{tit}</h2><div class="grade">{cards}</div></div></section>'
    out += bloco([v for v in D.AULAS if v['tipo'] == 'Vídeo'], 'Vídeos', 'Aulas curtas')
    out += bloco([v for v in D.AULAS if v['tipo'] != 'Vídeo'], 'Ao vivo', 'Terceira Via')
    out += inscricao(origem)
    out += rodape(origem)
    escrever(origem, out)

def pagina_aula(v):
    origem = f'aulas/{v["slug"]}/'
    passos = [('aulas/', 'Aulas'), (origem, v['titulo'])]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'VideoObject', 'name': v['titulo'], 'description': v['texto'], 'embedUrl': f'https://www.youtube-nocookie.com/embed/{v["id"]}',
         'thumbnailUrl': f'https://i.ytimg.com/vi/{v["id"]}/hqdefault.jpg', 'inLanguage': 'pt-BR', 'author': AUTOR, 'publisher': EDITORA},
        ld_trilha(passos)]}
    out = cabeca(origem, f'{v["titulo"]} · Aulas · Via Simbólica', v['texto'], ld, tipo='video.other') + topo(origem)
    out += trilha(origem, passos)
    url_yt = f'https://www.youtube.com/watch?v={v["id"]}'
    play = '<svg viewBox="0 0 76 76" aria-hidden="true"><circle cx="38" cy="38" r="36" fill="none" stroke="#f2f2f2" stroke-width="2"/><path d="M31 24 L55 38 L31 52 Z" fill="#f2f2f2"/></svg>'
    if PREVIA:
        player = f'<a class="video" href="{url_yt}"><span class="tocar">{play}<span>Na prévia, o vídeo abre no YouTube. No site, ele toca aqui mesmo.</span></span></a>'
    else:
        player = (f'<a class="video" href="{url_yt}" data-yt="{v["id"]}"><img src="https://i.ytimg.com/vi/{v["id"]}/hqdefault.jpg" alt="" width="480" height="360">'
                  f'<span class="tocar">{play}<span>Assistir</span></span></a>')
    def escrito(d):
        m = re.match(r'enciclopedia/(\w+)/([\w-]+)/$', d)
        return existe(m.group(1), m.group(2)) if m else True
    ver = ''.join(f'<li><a href="{link(origem, d)}">{esc(n)}</a></li>' for d, n in v['ver'] if escrito(d))
    ver = ver or f'<li><a href="{link(origem, "enciclopedia/")}">A enciclopédia</a></li>'
    outras = [w for w in D.AULAS if w['id'] != v['id']][:4]
    out += f'''<section class="noite"><div class="caixa" style="padding-block:40px 48px;display:flex;flex-direction:column;gap:18px">
<p class="rotulo">{v["tipo"]} · {v["duracao"]}</p>{player}<h1 style="font-size:clamp(30px,4vw,46px)">{esc(v["titulo"])}</h1></div></section>
<div class="caixa verbete"><article><h2 id="sobre-a-aula">Sobre o vídeo</h2><p>{esc(v["texto"])}</p>
<p><a href="{url_yt}">Assistir no YouTube</a> · <a href="{YOUTUBE_CANAL}">Inscrever-se no canal</a></p>
<nav class="passos" aria-label="Aulas"><a href="{link(origem, 'aulas/')}">← Todas as aulas</a><span></span></nav></article>
<aside><div><p class="rotulo azul">Para ler junto</p><ul class="lista-links">{ver}</ul></div>
<div><p class="rotulo azul">Outros vídeos</p><ul class="lista-links">{''.join(f'<li><a href="{link(origem, "aulas/" + w["slug"] + "/")}">{esc(w["titulo"])}</a></li>' for w in outras)}</ul></div></aside></div>'''
    out += inscricao(origem)
    out += rodape(origem)
    escrever(origem, out)

# ---------------------------------------------------------------- biblioteca, a casa, sobre
def pagina_biblioteca():
    origem = 'biblioteca/'
    passos = [(origem, 'Biblioteca')]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': 'Biblioteca de clássicos da astrologia', 'url': DOMINIO + '/' + origem, 'inLanguage': 'pt-BR', 'publisher': EDITORA},
        ld_trilha(passos)]}
    out = cabeca(origem, 'Biblioteca: os clássicos da astrologia em tradução própria · Via Simbólica',
                 'Os tratados clássicos da astrologia, em domínio público, traduzidos e comentados por Guilherme Santana.', ld) + topo(origem)
    out += trilha(origem, passos)
    out += capa(origem, 'Biblioteca', 'Os clássicos, traduzidos e comentados',
                'Os tratados que fundaram a astrologia, lidos na fonte. Só entram obras em domínio público, na tradução de Guilherme Santana, com o comentário ao lado do texto.',
                'sao-jeronimo')
    def partes(b):
        n_caps = contar_caps(b)
        return f'{len(b["livros"])} {"livros" if len(b["livros"]) > 1 else "texto"}' + (f' · {n_caps} capítulos' if n_caps else '')
    itens = ''.join(f'<li><a href="{link(origem, caminho_obra(b))}"><b>{esc(b["titulo"])}</b></a><span class="selo">Tradução prevista</span><span>{esc(b["autor"])} · {esc(b["epoca"])} · do {esc(b["lingua"])} · {partes(b)}</span><p>{esc(b["nota"])}</p></li>' for b in D.BIBLIOTECA)
    out += f'''<section class="secao"><div class="caixa"><p class="rotulo azul">A estante</p><h2>O que vai entrar</h2>
<p class="intro">Cada obra vai sair aos poucos, capítulo por capítulo: o texto na tradução de cá, o comentário ao lado de cada parágrafo, e as remissões aos verbetes da enciclopédia. Cada obra tem a sua página, com a ficha e o sumário; <a href="{link(origem, caminho_cap(D.BIBLIOTECA[0], 1, 1))}">veja a página-modelo de um capítulo</a>.</p>
<ul class="estante">{itens}</ul></div></section>'''
    out += inscricao(origem)
    out += rodape(origem)
    escrever(origem, out)

def pagina_casa():
    origem = 'a-casa/'
    passos = [(origem, 'A casa')]
    ld = {'@context': 'https://schema.org', '@graph': [ld_trilha(passos)]}
    out = cabeca(origem, 'Mapa Natal, Escola LiterAstro e Correspondências · Via Simbólica',
                 'O Mapa Natal, a Sinastria, o Mapa Natal Infantil, a Escola LiterAstro e as Correspondências da Via Simbólica.', ld) + topo(origem)
    out += trilha(origem, passos)
    out += capa(origem, 'A casa', 'Para ir além do portal',
                'O estudo, aqui, é aberto. Quem quiser o próprio céu lido, ou estudar com ordem, encontra os trabalhos da Via Simbólica.', 'casal-de-velhos')
    principal = next(p for p in D.PRODUTOS if p['destaque'])
    outros = [p for p in D.PRODUTOS if not p['destaque']]
    cards = ''.join(f'<a class="cartao" href="{link_existente(origem, p["link"])}"><h3>{esc(p["nome"])}</h3><p>{esc(p["frase"])}</p><span class="mais">Conhecer</span></a>' for p in outros)
    out += f'''<section class="secao"><div class="caixa"><p class="rotulo azul">O trabalho principal</p>
<a class="chamada" href="{link_existente(origem, principal['link'])}" style="padding:40px;gap:14px"><span class="rotulo" style="color:var(--azul-claro)">{esc(principal['nome'])}</span><b style="font-size:clamp(28px,3.4vw,40px)">{esc(principal['frase'])}</b><span style="font-size:17px;max-width:40em">{esc(principal['texto'])}</span><span class="botao claro" style="align-self:flex-start;margin-top:8px">Quero o meu mapa</span></a>
</div></section>
<section class="secao"><div class="caixa"><p class="rotulo azul">E também</p><h2>Os outros trabalhos</h2><div class="grade">{cards}</div></div></section>'''
    out += rodape(origem)
    escrever(origem, out)

def pagina_sobre():
    origem = 'sobre/'
    passos = [(origem, 'Sobre')]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'AboutPage', 'name': 'Sobre a Via Simbólica', 'url': DOMINIO + '/' + origem, 'inLanguage': 'pt-BR', 'publisher': EDITORA,
         'mainEntity': {'@type': 'Person', 'name': 'Guilherme Santana', 'jobTitle': 'Astrólogo', 'worksFor': EDITORA, 'sameAs': [INSTAGRAM, YOUTUBE_CANAL]}},
        ld_trilha(passos)]}
    out = cabeca(origem, 'Sobre a Via Simbólica e Guilherme Santana', 'O que é a Via Simbólica, quem a conduz e por que a astrologia tradicional é uma gramática do real.', ld) + topo(origem)
    out += trilha(origem, passos)
    out += capa(origem, 'Sobre', 'Uma gramática do real',
                'A Via Simbólica é uma pesquisa sobre o simbolismo, a astrologia e a literatura, conduzida por Guilherme Santana. A finalidade dela é oferecer uma visão sólida do que é o mundo e do que é o homem.', 'sibila-cumana')
    out += f'''<div class="caixa verbete"><article>
<h2 id="o-mundo-nao-e-aleatorio">O mundo não é aleatório</h2>
<p>O que a Via Simbólica quer mostrar é que o mundo não é aleatório: há princípios que norteiam o real, e conhecê-los ajuda a tomar melhores decisões. As coisas têm essência, e a essência se apreende por um processo ordenado, que é o simbolismo. A astrologia é o sistema simbólico adotado aqui, porque articula uma visão de mundo e uma visão de homem.</p>
<h2 id="uma-partitura">Uma partitura que pode ser lida</h2>
<p>Na primeira das Correspondências, Guilherme Santana contou de onde isso vem: desde criança, por trás de tudo o que via, parecia haver um fio condutor, como a partitura por trás das notas de um concerto. "Foi ao estudar astrologia que aprendi que essa partitura pode ser lida. As coisas não estão aí soltas e mudas; cada uma aponta para além de si, cada uma diz alguma coisa, como um símbolo aponta para o que simboliza, e de símbolo em símbolo se sobe até Aquele que todos eles significam."</p>
<p>O nome da casa vem daí, e do <em>Tratado de Simbólica</em> de Mário Ferreira dos Santos: uma via, de símbolo em símbolo, rumo ao que todos eles significam.</p>
<h2 id="astrologia-tradicional">Que astrologia se faz aqui</h2>
<p>A astrologia tradicional: os sete planetas que se veem no céu sem instrumento, os doze signos, as doze casas e os cinco aspectos. O mapa mostra tendências, nunca sentenças. O céu inclina; quem decide é o homem. E o lema é um só: aprenda como pensar, não o que pensar.</p>
<h2 id="quem-escreve">Quem escreve</h2>
<p>Guilherme Santana é astrólogo. Escreve os mapas natais da Via Simbólica, as Correspondências e os livros em que a doutrina da casa vai sendo fixada, e dá as aulas da Escola LiterAstro.</p>
</article>
<aside><img src="{link(origem, 'assets/guilherme/guilherme-frente.jpg')}" alt="Guilherme Santana" style="width:100%;height:auto;border-radius:8px" loading="lazy">
<div><p class="rotulo azul">Por onde seguir</p><ul class="lista-links">
<li><a href="{link(origem, 'enciclopedia/')}">A enciclopédia</a></li><li><a href="{link(origem, 'cartas/')}">As cartas</a></li>
<li><a href="{link(origem, 'aulas/apresentacao-da-via-simbolica/')}">O vídeo de apresentação</a></li><li><a href="{YOUTUBE_CANAL}">O canal no YouTube</a></li></ul></div></aside></div>'''
    out += inscricao(origem)
    out += rodape(origem)
    escrever(origem, out)

# ---------------------------------------------------------------- início
def pagina_inicio():
    origem = ''
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebSite', 'name': 'Via Simbólica', 'url': DOMINIO + '/', 'inLanguage': 'pt-BR', 'publisher': EDITORA},
        EDITORA]}
    out = cabeca(origem, 'Via Simbólica · Astrologia tradicional explicada: planetas, signos, casas e aspectos',
                 'Portal gratuito de astrologia tradicional: os planetas, os signos, as casas e os aspectos explicados um a um, os clássicos em tradução própria, as cartas e as aulas de Guilherme Santana.', ld) + topo(origem)
    out += capa(origem, 'Portal gratuito de astrologia tradicional', 'O céu é a primeira página do livro do mundo',
                'Aqui você aprende a lê-la. Os planetas, os signos, as casas e os aspectos explicados um a um; os clássicos em tradução própria; as cartas e as aulas da semana. Tudo aberto, de graça.',
                'sibila-eritreia',
                acoes=f'<a class="botao ouro" href="{link(origem, "enciclopedia/")}">Começar pela enciclopédia</a><a class="botao contorno" href="#inscricao">Receber as cartas</a>')
    blocos = [('planetas', 'Planetas', '7', 'As sete forças que movem o homem, cada uma com o seu verbo.'),
              ('signos', 'Signos', '12', 'As doze maneiras de uma força ser, tiradas das estações do ano.'),
              ('casas', 'Casas', '12', 'Os doze campos da vida em que tudo acontece.'),
              ('aspectos', 'Aspectos', '5', 'As cinco relações entre os planetas.')]
    cards = ''.join(f'<a class="cartao" href="{link(origem, f"enciclopedia/{t}/")}"><span class="num">{n}</span><h3>{nome}</h3><p>{txt}</p><span class="mais">Abrir</span></a>' for t, nome, n, txt in blocos)
    out += f'''<section class="secao"><div class="caixa"><p class="rotulo azul">A enciclopédia</p><h2>Por onde começar</h2>
<p class="intro">Com quatro coisas se lê qualquer mapa: os planetas, os signos, as casas e os aspectos. Cada verbete explica uma delas, do que se vê no céu ao que ela significa na sua vida.</p>
<div class="grade">{cards}</div>
<p class="combinacoes">E as combinações: <a href="{link(origem, 'enciclopedia/planetas-nos-signos/')}">os planetas nos signos</a> e <a href="{link(origem, 'enciclopedia/planetas-nas-casas/')}">os planetas nas casas</a>, 168 verbetes.</p>
<form class="campo-busca" role="search" action="{link(origem, 'busca/')}" method="get" style="margin-top:34px"><label for="q-inicio" class="rotulo azul">Ou procure direto</label>
<div><input id="q-inicio" name="q" type="search" placeholder="Ex.: Vênus na Casa VII, Saturno em Libra, exílio"><button class="botao primario" type="submit">Buscar</button></div></form>
</div></section>'''
    out += secao_verbos(origem)
    estante = ''.join(f'<li><a href="{link(origem, caminho_obra(b))}"><b>{esc(b["titulo"])}</b></a><span class="selo">Tradução prevista</span><span>{esc(b["autor"])} · {esc(b["epoca"])}</span></li>' for b in D.BIBLIOTECA[:4])
    out += f'''<section class="secao"><div class="caixa" style="display:flex;flex-wrap:wrap;gap:48px">
<div style="flex:1 1 300px"><p class="rotulo azul">Biblioteca</p><h2>Os clássicos, lidos na fonte</h2>
<p class="intro">Ptolomeu, Manílio, Vétio Valente, Fírmico Materno: os tratados que fundaram a astrologia, em tradução própria e com comentário. Só obras em domínio público.</p>
<a class="botao contorno" href="{link(origem, 'biblioteca/')}">Ver a estante</a></div>
<ul class="estante" style="flex:2 1 480px">{estante}</ul></div></section>'''
    cartas = ''.join(f'<li><a class="cartao" href="{link(origem, "cartas/")}"><span class="rotulo">Carta nº {c["n"]}</span><h3>{esc(c["titulo"])}</h3><p><q>{esc(c["trecho"])}</q></p></a></li>' for c in list(reversed(D.CARTAS))[:3])
    out += f'''<section class="secao noite"><div class="caixa"><p class="rotulo">Correspondências</p><h2>As cartas mais recentes</h2>
<p class="intro">Uma carta por dia, às 18h, no e-mail de cada leitor. Escritas como se fossem só para você, e você pode responder a cada uma.</p>
<ol class="cartas">{cartas}</ol></div></section>'''
    aulas = ''.join(f'<a class="cartao" href="{link(origem, "aulas/" + v["slug"] + "/")}">{miniatura(v, origem)}<span class="rotulo">{v["tipo"]} · {v["duracao"]}</span><h3>{esc(v["titulo"])}</h3></a>' for v in D.AULAS[1:4])
    out += f'''<section class="secao"><div class="caixa"><p class="rotulo azul">Aulas e vídeos</p><h2>Para assistir</h2>
<p class="intro">Os vídeos do canal, cada um ligado aos verbetes do seu assunto.</p><div class="grade">{aulas}</div>
<p style="margin-top:28px"><a class="botao contorno" href="{link(origem, 'aulas/')}">Todas as aulas</a></p></div></section>'''
    prods = ''.join(f'<a class="cartao" href="{link_existente(origem, p["link"])}"><h3>{esc(p["nome"])}</h3><p>{esc(p["frase"])}</p><span class="mais">Conhecer</span></a>' for p in D.PRODUTOS)
    out += f'''<section class="secao branco"><div class="caixa"><p class="rotulo azul">A casa</p><h2>Para ir além do portal</h2>
<p class="intro">O estudo, aqui, é aberto. Quem quiser o próprio céu lido, ou estudar com ordem, encontra os trabalhos da Via Simbólica.</p>
<div class="grade">{prods}</div></div></section>'''
    out += inscricao(origem, botao_ouro=False)
    out += rodape(origem)
    escrever(origem, out)

# ---------------------------------------------------------------- arquivos de apoio
def copiar_estaticos():
    base = os.path.join(SAIDA, 'assets')
    os.makedirs(os.path.join(base, 'portal', 'figuras'), exist_ok=True)
    shutil.copy(os.path.join(AQUI, 'estatico', 'portal.css'), os.path.join(base, 'portal', 'portal.css'))
    shutil.copy(os.path.join(AQUI, 'estatico', 'portal.js'), os.path.join(base, 'portal', 'portal.js'))
    shutil.copy(os.path.join(AQUI, 'estatico', 'favicon.svg'), os.path.join(base, 'portal', 'favicon.svg'))
    for f in os.listdir(os.path.join(AQUI, 'estatico', 'figuras')):
        shutil.copy(os.path.join(AQUI, 'estatico', 'figuras', f), os.path.join(base, 'portal', 'figuras', f))
    os.makedirs(os.path.join(base, 'marcas'), exist_ok=True)
    for f in ('principal-azul.svg',):
        shutil.copy(os.path.join(AQUI, 'estatico', 'marcas', f), os.path.join(base, 'marcas', f))
    os.makedirs(os.path.join(base, 'fontes'), exist_ok=True)
    shutil.copy(os.path.join(AQUI, 'estatico', 'fontes', 'Glifos-DejaVu.woff2'), os.path.join(base, 'fontes', 'Glifos-DejaVu.woff2'))
    if PREVIA:  # na prévia vão também os arquivos que o site já tem
        for f in ('Chillax-Variable.woff2', 'Satoshi-Variable.woff2', 'Satoshi-VariableItalic.woff2'):
            shutil.copy(os.path.join(AQUI, 'estatico', 'fontes', f), os.path.join(base, 'fontes', f))
        shutil.copy(os.path.join(AQUI, 'estatico', 'marcas', 'assinatura-claro.svg'), os.path.join(base, 'marcas', 'assinatura-claro.svg'))
        os.makedirs(os.path.join(base, 'guilherme'), exist_ok=True)
        shutil.copy(os.path.join(AQUI, 'estatico', 'guilherme-frente.jpg'), os.path.join(base, 'guilherme', 'guilherme-frente.jpg'))

# ---------------------------------------------------------------- biblioteca: obra, livro, capítulo
def caminho_obra(b): return f'biblioteca/{b["slug"]}/'
def caminho_cap(b, livro, cap): return f'biblioteca/{b["slug"]}/livro-{livro}/capitulo-{cap}/'
CAP_MODELO = ('tetrabiblos', 1, 1)   # o capítulo que serve de modelo da página de leitura

def arquivo_cap(b, livro, cap):
    return os.path.join(AQUI, 'conteudo', 'biblioteca', b['slug'], f'livro-{livro}', f'capitulo-{cap}.md')

def cap_existe(b, livro, cap):
    return os.path.exists(arquivo_cap(b, livro, cap))

def contar_caps(b):
    total = 0
    for l in b['livros']:
        c = l.get('capitulos')
        total += len(c) if isinstance(c, list) else (c or 0)
    return total

def pagina_obra(b):
    origem = caminho_obra(b)
    passos = [('biblioteca/', 'Biblioteca'), (origem, b['titulo'])]
    ESQUELETOS.add(origem)
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Book', 'name': b['titulo'], 'author': {'@type': 'Person', 'name': b['autor']}, 'inLanguage': 'pt-BR',
         'translator': AUTOR, 'publisher': EDITORA, 'url': DOMINIO + '/' + origem},
        ld_trilha(passos)]}
    out = cabeca(origem, f'{b["titulo"]}, de {b["autor"]}: tradução e comentário · Via Simbólica', b['nota'], ld, indexar=False) + topo(origem)
    out += trilha(origem, passos)
    out += capa(origem, f'Biblioteca · {esc(b["autor"])}', esc(b['titulo']), esc(b['nota']), 'sao-jeronimo')
    blocos = ''
    for l in b['livros']:
        nome_livro = f'Livro {D.ROMANOS[l["n"] - 1]}' if len(b['livros']) > 1 else 'O texto'
        tit = f' · {esc(l["titulo"])}' if l.get('titulo') and len(b['livros']) > 1 else ''
        caps = l.get('capitulos')
        if isinstance(caps, list):
            lis = ''
            for k, nome in enumerate(caps, 1):
                if cap_existe(b, l['n'], k):
                    lis += f'<li><a href="{link(origem, caminho_cap(b, l["n"], k))}"><span class="n">{k}</span>{esc(nome)}</a></li>'
                elif (b['slug'], l['n'], k) == CAP_MODELO:
                    lis += f'<li><a href="{link(origem, caminho_cap(b, l["n"], k))}"><span class="n">{k}</span>{esc(nome)}</a><span class="selo">modelo da página</span></li>'
                else:
                    lis += f'<li><span class="n">{k}</span>{esc(nome)}<span class="selo">em preparo</span></li>'
            corpo = f'<ol class="capitulos">{lis}</ol>'
        elif isinstance(caps, int):
            corpo = f'<p class="nota-livro">{caps} capítulos. O sumário entra com a tradução.</p>'
        else:
            corpo = '<p class="nota-livro">O sumário entra com a tradução.</p>'
        blocos += f'<div class="livro" id="livro-{l["n"]}"><h3>{nome_livro}{tit}</h3>{corpo}</div>'
    n_caps = contar_caps(b)
    ficha = [('Autor', esc(b['autor'])), ('Época', esc(b['epoca'])), ('Língua original', esc(b['lingua']).capitalize()),
             ('Livros', str(len(b['livros']))), ('Capítulos', str(n_caps) if n_caps else 'a definir'), ('Estado', 'Tradução prevista')]
    ficha_html = ''.join(f'<div><dt>{a}</dt><dd>{v}</dd></div>' for a, v in ficha)
    intro = (em_preparo_txt('Lugar da introdução do tradutor: quem foi o autor, o que a obra é, de que edição sai a tradução e como ler o comentário.'))
    out += f'''<div class="caixa verbete">
<article><h2 id="a-obra">A obra</h2>{intro}
<h2 id="sumario">Sumário</h2><div class="sumario-obra">{blocos}</div></article>
<aside><div><p class="rotulo azul">Ficha</p><dl class="quadro">{ficha_html}</dl></div>
<a class="chamada" href="{link(origem, 'biblioteca/')}"><b>A estante inteira</b><span>As obras que vão entrar na biblioteca, em tradução própria e com comentário.</span></a></aside></div>
'''
    out += inscricao(origem)
    out += rodape(origem)
    escrever(origem, out)

def em_preparo_txt(guia, final='Em preparo.'):
    return f'<div class="em-preparo">{"<b>Lugar do texto.</b> " + guia if PREVIA else "<b>" + final + "</b>"}</div>'

def ler_capitulo(caminho):
    meta, corpo = ler_md(caminho) if open(caminho, encoding='utf-8').read().find('\n---\n') > -1 else ({}, open(caminho, encoding='utf-8').read())
    texto, _, notas = corpo.partition('## Notas')
    pares = []
    for bloco in re.split(r'\n\s*\n', texto.strip()):
        b = bloco.strip()
        if not b:
            continue
        if b.startswith('>'):
            com = ' '.join(l.lstrip('> ').strip() for l in b.splitlines())
            if pares:
                pares[-1][1] = (pares[-1][1] + ' ' + com).strip()
        else:
            pares.append([' '.join(b.split()), ''])
    itens = [re.sub(r'^\d+\.\s*', '', l.strip()) for l in notas.strip().splitlines() if l.strip()]
    return meta, pares, itens

def pagina_capitulo_modelo():
    b = next(x for x in D.BIBLIOTECA if x['slug'] == CAP_MODELO[0])
    if not cap_existe(b, CAP_MODELO[1], CAP_MODELO[2]):
        pagina_capitulo(b, CAP_MODELO[1], CAP_MODELO[2], modelo=True)
    for obra in D.BIBLIOTECA:
        for l in obra['livros']:
            caps = l.get('capitulos')
            n = len(caps) if isinstance(caps, list) else (caps or 1)
            for k in range(1, n + 1):
                if cap_existe(obra, l['n'], k):
                    pagina_capitulo(obra, l['n'], k)

def pagina_capitulo(b, livro, cap, modelo=False):
    caps = next(l for l in b['livros'] if l['n'] == livro).get('capitulos')
    origem = caminho_cap(b, livro, cap)
    if modelo:
        ESQUELETOS.add(origem)
        meta, pares_arq, notas_arq = {}, None, None
    else:
        meta, pares_arq, notas_arq = ler_capitulo(arquivo_cap(b, livro, cap))
    titulo_cap = meta.get('titulo') or (caps[cap - 1] if isinstance(caps, list) and cap <= len(caps) else f'Capítulo {cap}')
    L = D.ROMANOS[livro - 1]
    passos = [('biblioteca/', 'Biblioteca'), (caminho_obra(b), b['titulo']), (caminho_obra(b) + f'#livro-{livro}', f'Livro {L}'), (origem, f'Capítulo {cap}')]
    out = cabeca(origem, f'{b["titulo"]}, Livro {L}, capítulo {cap}: {titulo_cap} · Via Simbólica',
                 f'{b["titulo"]}, de {b["autor"]}, Livro {L}, capítulo {cap}, em tradução e comentário de Guilherme Santana.', indexar=not modelo) + topo(origem)
    out += trilha(origem, passos)
    out += capa(origem, f'Biblioteca · {esc(b["autor"])}, {esc(b["titulo"])}', f'Livro {L}, capítulo {cap}<br>{esc(titulo_cap)}',
                'Tradução e comentário de Guilherme Santana.', 'sao-jeronimo')
    pars = ''
    exemplos = pares_arq if pares_arq is not None else [
        ('Lugar do primeiro parágrafo traduzido. O texto corre nesta coluna, parágrafo por parágrafo, numerado como na edição de base.',
         'Lugar do comentário a este parágrafo: o que a passagem diz, como se liga ao resto da obra e aos verbetes, por exemplo à **Lua** ou à **Casa I**.'),
        ('Lugar do segundo parágrafo. Cada parágrafo tem a sua linha, e o comentário fica ao lado dele, não no fim do capítulo.',
         'O comentário pode ser curto, ou pode faltar quando o texto fala por si.'),
        ('Lugar do terceiro parágrafo. As notas de tradução, sobre uma palavra grega ou latina, vão numeradas no fim[1].',
         ''),
    ]
    for k, (txt, com) in enumerate(exemplos, 1):
        com_html = f'<div class="com">{inline(com, origem)}</div>' if com else '<div class="com vazio"></div>'
        pars += f'<div class="par" id="p{k}"><a class="num" href="#p{k}">§ {k}</a><div class="txt">{inline(txt, origem)}</div>{com_html}</div>'
    prox = caps[cap] if isinstance(caps, list) and cap < len(caps) else None
    if prox and cap_existe(b, livro, cap + 1):
        nav = f'<nav class="passos" aria-label="Capítulos"><span></span><a href="{link(origem, caminho_cap(b, livro, cap + 1))}">Capítulo {cap + 1} · {esc(prox)} →</a></nav>'
    elif prox:
        nav = f'<nav class="passos" aria-label="Capítulos"><span></span><span>Capítulo {cap + 1} · {esc(prox)} (em preparo) →</span></nav>'
    else:
        nav = ''
    notas_html = ''.join(f'<li>{inline(n, origem)}</li>' for n in (notas_arq if notas_arq is not None else ['Lugar das notas de tradução: a palavra do original, o que ela diz à letra e por que se traduziu assim.']))
    out += f'''<section class="secao"><div class="caixa leitura">
<div class="aviso-modelo">{em_preparo_txt('Esta é a página-modelo de leitura: o texto à esquerda, o comentário de cada parágrafo à direita, as notas no fim. No celular, o comentário desce para baixo do parágrafo.') if (PREVIA and modelo) else ''}</div>
<div class="leitura-cab" aria-hidden="true"><span></span><span>Texto</span><span>Comentário</span></div>
{pars}
{'<h2 class="notas-tit">Notas</h2><ol class="notas">' + notas_html + '</ol>' if notas_html else ''}
{nav}
</div></section>'''
    out += inscricao(origem)
    out += rodape(origem)
    escrever(origem, out)

# ---------------------------------------------------------------- busca e mapa do portal
def pagina_busca():
    origem = 'busca/'
    out = cabeca(origem, 'Busca · Via Simbólica', 'Procure nos verbetes, nas cartas, nas aulas e na biblioteca da Via Simbólica.', indexar=False) + topo(origem)
    out += trilha(origem, [(origem, 'Busca')])
    out += capa(origem, 'Busca', 'Procurar no portal',
                'Digite um planeta, um signo, uma casa ou qualquer palavra. A busca percorre os verbetes, as cartas, as aulas e a biblioteca.', 'mulher-lendo')
    out += f'''<section class="secao"><div class="caixa busca" data-indice="{link(origem, 'busca/indice.json')}">
<form role="search" class="campo-busca"><label for="q" class="rotulo azul">O que você procura?</label>
<div><input id="q" name="q" type="search" autocomplete="off" placeholder="Ex.: Lua em Áries, Casa VII, exaltação"><button class="botao primario" type="submit">Buscar</button></div></form>
<p class="busca-estado" role="status" aria-live="polite"></p>
<ol class="resultados"></ol>
</div></section>'''
    out += rodape(origem)
    escrever(origem, out)

def escrever_indice():
    os.makedirs(os.path.join(SAIDA, 'busca'), exist_ok=True)
    itens = [dict(e, h=link('busca/', e['u'])) for e in INDICE if e['u'] not in ('busca/',)]
    if not PREVIA:
        itens = [e for e in itens if not e['e']]
    with open(os.path.join(SAIDA, 'busca', 'indice.json'), 'w', encoding='utf-8') as f:
        json.dump(itens, f, ensure_ascii=False, separators=(',', ':'))

def pagina_mapa():
    origem = 'mapa-do-site/'
    out = cabeca(origem, 'Mapa do portal · Via Simbólica', 'Todas as páginas do portal da Via Simbólica, seção por seção.') + topo(origem)
    out += trilha(origem, [(origem, 'Mapa do portal')])
    escritos = sum(1 for t in ('planetas', 'signos', 'casas', 'aspectos') for f in os.listdir(os.path.join(AQUI, 'conteudo', t)) if f.endswith('.md'))
    cruz_escritos = sum(1 for t in ('planetas-nos-signos', 'planetas-nas-casas') if os.path.isdir(os.path.join(AQUI, 'conteudo', t))
                        for f in os.listdir(os.path.join(AQUI, 'conteudo', t)) if f.endswith('.md'))
    estado = (f'<p class="intro">Enciclopédia: {escritos + cruz_escritos} de 204 verbetes escritos; '
              f'{204 - escritos - cruz_escritos} em esqueleto, com o lugar do texto marcado.</p>') if PREVIA else ''
    out += capa(origem, 'Mapa do portal', 'Tudo o que há aqui',
                'O portal inteiro numa página: a enciclopédia, os cruzamentos, a biblioteca, as cartas e as aulas.', 'mulher-escrevendo')
    def lista(pares):
        return '<ul>' + ''.join(f'<li class="{"" if ok else "preparo"}"><a href="{link(origem, d)}">{esc(n)}</a></li>' for d, n, ok in pares) + '</ul>'
    enc = '<h3>As quatro partes</h3>'
    enc += lista([('enciclopedia/planetas/', 'Os sete planetas', True)] + [(caminho_verbete('planetas', p['slug']), p['nome'], existe('planetas', p['slug'])) for p in D.PLANETAS])
    enc += lista([('enciclopedia/signos/', 'Os doze signos', True)] + [(caminho_verbete('signos', s['slug']), s['nome'], existe('signos', s['slug'])) for s in D.SIGNOS])
    enc += lista([('enciclopedia/casas/', 'As doze casas', True)] + [(caminho_verbete('casas', f'casa-{c["n"]}'), f'Casa {D.ROMANOS[c["n"] - 1]}', existe('casas', f'casa-{c["n"]}')) for c in D.CASAS])
    enc += lista([('enciclopedia/aspectos/', 'Os cinco aspectos', True)] + [(caminho_verbete('aspectos', a['slug']), a['nome'], existe('aspectos', a['slug'])) for a in D.ASPECTOS])
    ps = ''.join(f'<div class="linha-cruz"><b>{p["nome"]}</b>' + lista([(caminho_ps(p, s), s['nome'], existe('planetas-nos-signos', slug_ps(p, s))) for s in D.SIGNOS]) + '</div>' for p in D.PLANETAS)
    pc = ''.join(f'<div class="linha-cruz"><b>{p["nome"]}</b>' + lista([(caminho_pc(p, n), f'Casa {D.ROMANOS[n - 1]}', existe('planetas-nas-casas', slug_pc(p, n))) for n in range(1, 13)]) + '</div>' for p in D.PLANETAS)
    bib = lista([('biblioteca/', 'A estante', True)] + [(caminho_obra(b), f'{b["titulo"]}, de {b["autor"]}', False) for b in D.BIBLIOTECA])
    cartas = lista([('cartas/', 'Todas as cartas', True)] + [(f'cartas/{c["n"]}-{c["slug"]}/', f'Carta nº {c["n"]}: {c["titulo"]}', True) for c in D.CARTAS if c.get('inteira')])
    aulas = lista([('aulas/', 'Todas as aulas', True)] + [(f'aulas/{v["slug"]}/', v['titulo'], True) for v in D.AULAS])
    outras = lista([('', 'Início', True), ('a-casa/', 'A casa: mapas, cursos e a Escola', True), ('sobre/', 'Sobre a Via Simbólica', True), ('busca/', 'Busca', True)])
    out += f'''<section class="secao"><div class="caixa mapa">{estado}
<div><p class="rotulo azul">Enciclopédia</p><h2><a href="{link(origem, 'enciclopedia/')}">As letras do céu</a></h2>{enc}</div>
<div><p class="rotulo azul">84 cruzamentos</p><h2><a href="{link(origem, 'enciclopedia/planetas-nos-signos/')}">Planetas nos signos</a></h2>{ps}</div>
<div><p class="rotulo azul">84 cruzamentos</p><h2><a href="{link(origem, 'enciclopedia/planetas-nas-casas/')}">Planetas nas casas</a></h2>{pc}</div>
<div><p class="rotulo azul">Biblioteca</p><h2><a href="{link(origem, 'biblioteca/')}">Os clássicos</a></h2>{bib}</div>
<div><p class="rotulo azul">Correspondências</p><h2><a href="{link(origem, 'cartas/')}">As cartas</a></h2>{cartas}</div>
<div><p class="rotulo azul">Aulas e vídeos</p><h2><a href="{link(origem, 'aulas/')}">As aulas</a></h2>{aulas}</div>
<div><p class="rotulo azul">E mais</p><h2>O resto do portal</h2>{outras}</div>
</div></section>'''
    out += rodape(origem)
    escrever(origem, out)

def mapa_do_site():
    urls = ''.join(f'<url><loc>{DOMINIO}/{p}</loc><lastmod>{HOJE}</lastmod></url>' for p in PAGINAS
                   if p not in ESQUELETOS and (p.endswith('/') or p == ''))
    for p in ('mapa-natal', 'sinastria', 'mapa-infantil', 'correspondencias', 'escola'):
        urls += f'<url><loc>{DOMINIO}/{p}</loc></url>'
    with open(os.path.join(SAIDA, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    with open(os.path.join(SAIDA, 'robots.txt'), 'w', encoding='utf-8') as f:
        f.write(f'User-agent: *\nAllow: /\nDisallow: /aula/\nDisallow: /literastro/teste-de-fontes/\n\nSitemap: {DOMINIO}/sitemap.xml\n')

def main():
    if os.path.exists(SAIDA):
        shutil.rmtree(SAIDA)
    os.makedirs(SAIDA)
    copiar_estaticos()
    pagina_inicio()
    pagina_enciclopedia()
    pagina_planetas(); pagina_signos(); pagina_casas(); pagina_aspectos()
    for p in D.PLANETAS:
        if existe('planetas', p['slug']):
            pagina_verbete('planetas', p['slug'], 'Planetas', D.PLANETAS, quadro_planeta, chamada_mapa)
    for tipo, itens, nome, quadro in (('signos', D.SIGNOS, 'Signos', 'quadro_signo'), ('casas', [dict(slug=f'casa-{c["n"]}', nome=f'Casa {D.ROMANOS[c["n"] - 1]}', **c) for c in D.CASAS], 'Casas', 'quadro_casa'),
                                      ('aspectos', D.ASPECTOS, 'Aspectos', 'quadro_aspecto')):
        for it in itens:
            if existe(tipo, it['slug']):
                pagina_verbete(tipo, it['slug'], nome, itens, globals()[quadro], globals().get('chamada_' + tipo, chamada_mapa))
    pagina_planetas_nos_signos(); pagina_planetas_nas_casas()
    for p in D.PLANETAS:
        for s in D.SIGNOS:
            pagina_planeta_signo(p, s)
        for n in range(1, 13):
            pagina_planeta_casa(p, n)
    pagina_cartas()
    for c in D.CARTAS:
        if c.get('inteira'):
            pagina_carta_inteira(c)
    pagina_aulas()
    for v in D.AULAS:
        pagina_aula(v)
    pagina_biblioteca()
    for b in D.BIBLIOTECA:
        pagina_obra(b)
    pagina_capitulo_modelo()
    pagina_casa(); pagina_sobre(); pagina_busca(); pagina_mapa()
    escrever_indice()
    if not PREVIA:
        mapa_do_site()
    print(f'{MODO}: {len(PAGINAS)} páginas em {SAIDA}')

if __name__ == '__main__':
    main()
