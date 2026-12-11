#!/usr/bin/env python3
"""Writes index.html (EN) and pt/index.html (PT-BR) from one template. Run: python3 tools/build_home.py"""
import pathlib
R=pathlib.Path(__file__).resolve().parent.parent
SLAB='''<svg viewBox="0 0 520 400" role="img" aria-label="%(svgalt)s"><rect width="520" height="400" rx="22" fill="#08283a"/>
<g class="co2" fill="#7ee0a5" font-size="15" font-weight="700"><text x="90" y="62">CO₂</text></g><g class="co2" fill="#7ee0a5" font-size="15" font-weight="700"><text x="240" y="50">CO₂</text></g><g class="co2" fill="#7ee0a5" font-size="15" font-weight="700"><text x="390" y="66">CO₂</text></g>
<path d="M60 130h400l-46 150H14z" transform="translate(23 0)" fill="#cfd5d0"/><path d="M37 280h446v50H37z" fill="#9aa39d"/>
<g fill="#2e3132"><ellipse cx="130" cy="170" rx="14" ry="9"/><ellipse cx="215" cy="205" rx="18" ry="11"/><ellipse cx="300" cy="165" rx="13" ry="8"/><ellipse cx="370" cy="215" rx="17" ry="10"/><ellipse cx="180" cy="248" rx="12" ry="8"/><ellipse cx="335" cy="255" rx="15" ry="9"/><ellipse cx="420" cy="170" rx="11" ry="7"/><ellipse cx="95" cy="235" rx="11" ry="7"/></g>
<g fill="#7ee0a5"><circle cx="130" cy="170" r="4"/><circle cx="215" cy="205" r="5"/><circle cx="370" cy="215" r="5"/><circle cx="335" cy="255" r="4"/><circle cx="300" cy="165" r="3.5"/></g>
<g fill="#fff" font-size="14"><text x="40" y="372">%(l1)s</text><text x="290" y="372" fill="#7ee0a5">%(l2)s</text></g></svg>'''
def step(n,body):
    return '<svg viewBox="0 0 200 130" aria-hidden="true">'+body+'</svg>'
S1=step(1,'<path d="M100 105V60" stroke="#316745" stroke-width="5"/><circle cx="100" cy="42" r="26" fill="#4fae77"/><circle cx="78" cy="58" r="16" fill="#316745"/><circle cx="124" cy="58" r="16" fill="#316745"/>')
S2=step(2,'<rect x="55" y="40" width="90" height="60" rx="8" fill="#1d2321"/><path d="M80 30c8-14-8-14 0-26M105 30c8-14-8-14 0-26M130 30c8-14-8-14 0-26" stroke="#8a948d" stroke-width="4" fill="none"/><text x="100" y="78" font-size="14" text-anchor="middle" fill="#7ee0a5" font-weight="700">~600 °C</text>')
S3=step(3,'<g fill="#1d2321"><circle cx="70" cy="80" r="14"/><circle cx="105" cy="60" r="9"/><circle cx="130" cy="90" r="12"/><circle cx="95" cy="98" r="5"/><circle cx="148" cy="62" r="5"/></g><path d="M40 112h120" stroke="#316745" stroke-width="4"/>')
S4=step(4,'<path d="M30 96l16-46h130l-16 46z" fill="#cfd5d0"/><rect x="30" y="96" width="146" height="14" fill="#9aa39d"/><g fill="#1d2321"><circle cx="75" cy="76" r="5"/><circle cx="112" cy="68" r="4"/><circle cx="140" cy="82" r="5"/></g>')
T={
'en':dict(lang='en',loc='en_GB',a='',home='index.html',alt='pt/index.html',altlbl='PT',cur='EN',title='PaveCarbon — Low-carbon concrete with biochar | A Hub Carbon initiative',
desc='Biochar can lock carbon inside concrete and replace part of the cement. See the evidence, estimate the CO₂ stored in your concrete and learn how projects can become eligible for carbon removal credits.',
tag='Low-carbon concrete with biochar, with a verified carbon pathway. An initiative of Hub Carbon.',pv='Privacy',nav=['For producers','Buyers & partners','Evidence & status','About','Calculator','Talk to us'],skip='Skip to content',
pill='In development · Pilot stage',h1='Concrete that keeps carbon locked in.',
lead='Cement causes about 8% of global greenhouse-gas emissions. Biochar is carbon that plants captured and heat made stable. Mixed into concrete, it replaces part of the cement and stays sealed in the material for the life of the structure. PaveCarbon helps concrete producers do this and measure it.',
b1='Estimate your CO₂ storage',b2='See the evidence',svgalt='Cross-section of concrete with biochar particles holding carbon',l1='Concrete cross-section',l2='Biochar locks carbon in',
f=[('8%','of global CO₂ emissions come from cement and concrete'),('88%','of concrete’s CO₂ comes from the cement, only ~11% of the mix'),('−3.3 kg','CO₂e per kg of biochar, at best (varies by feedstock and process)')],
facts_src='Sources: Puro.earth (2025) and the studies it cites.',
h_how='From waste biomass to concrete that stores carbon',how='The carbon stays where it was put. Concrete is not burned, composted or ploughed, so the carbon in the biochar is not released back.',
steps=[('Biomass','Wood or crop residue that would otherwise rot or burn.'),('Pyrolysis','Heated without oxygen, the biomass becomes stable biochar.'),('Fine milling','Ground to a powder as fine as cement.'),('Concrete','Biochar replaces part of the cement in the concrete mix.')],
h_who='Where we start, and who it is for',prod=[('Conventional concrete mix','The first focus. Biochar replaces part of the cement in the mix you already produce. Stage: laboratory.'),('Interlocking pavers','Under study. They follow the first concrete results and have no recipe yet.')],who=[('Concrete producers','Use less cement and add a documented carbon story to the product you already sell.'),('Builders and developers','Specify concrete designed for lower embodied carbon, with batch records you can show to clients and auditors.'),('Carbon buyers and funders','Support projects designed for traceable, durable storage, subject to independent verification.')],
h_ev='What the research already shows',
ev=[('606 comparisons, 51 papers','A 2024 meta-analysis found that small amounts of biochar (under 2.5% of binder) can keep or improve compressive strength. Plant-based biochars raised 28-day strength by 3–13%.','Zhao et al., Biochar 2024','https://doi.org/10.1007/s42773-024-00309-2'),
('First projects: Thailand and Kenya','Biochar concrete has been used in more than 2,500 m³ of pavements in Thailand, holding over 100 tonnes of biochar. In Kenya, a pilot for affordable housing links it to carbon finance.','Puro.earth, 2025','https://puro.earth/insights/post/biochar-in-concrete-a-sustainable-solution-for-the-construction-industry/'),
('Brazil’s cement sector is moving','Brazilian cement emits about 580 kg of CO₂ per tonne and the industry has a Net Zero 2050 roadmap. Using less cement per cubic metre is a direct lever.','S&P Global, 2025','https://www.spglobal.com/energy/en/news-research/latest-news/fertilizers/111025-cement-sales-in-brazil-rise-in-october-2025-snic'),
('A named place in carbon markets','Biochar made up most durable carbon removal delivered in recent years, and Puro.earth discusses biochar in concrete as a durable storage route.','Puro.earth · CDR.fyi','https://puro.earth/insights/post/biochar-in-concrete-a-sustainable-solution-for-the-construction-industry/')],
lim='What we do not claim. Gains are clearest at low doses; with sand and gravel the effect can become insignificant. Replacing 20–30% of cement is still research-stage, and interlocking pavers are under study. PaveCarbon has no certified results yet and no standard has approved it. We will publish our own tests, including those that do not support the idea.',
more='Further reading',
h_calc='How much CO₂ can your concrete store?',calc_p='Enter your volume and mix. The result is an indicative estimate built from published ranges, not a certificate. Change the advanced values if you have measured data.',
lab=dict(vol='Concrete volume (m³)',cem='Cement in the mix (kg/m³)',rep='Share of cement replaced by biochar',adv='Advanced assumptions',car='Carbon in the biochar (%)',per='Share that stays stored long term (%)',ded='Deduction for production and transport (%)',ef='Cement emission factor (t CO₂ per t)',prc='Carbon removal price (US$/t CO₂)'),
res='CO₂ stored in the biochar (t CO₂e)',rows=[('Biochar used','o-bio'),('Cement emissions avoided (t CO₂e)','o-av'),('Total climate benefit','o-tot'),('Stored per m³ of concrete','o-m3'),('Indicative value if credited','o-rev'),('Volume per year to reach 1,000 t CO₂e/yr','o-yr')],
warn='Above about 10% replacement the performance is still experimental. Test strength and durability before relying on this number.',
fine='Storage = biochar mass × carbon % × 44/12 × permanence × (1 − deduction). Cement avoided uses 0.58 t CO₂/t, close to Brazil’s industry average. Only the stored carbon, not the avoided cement emissions, is the basis of a removal credit. Strength loss may require extra cement, which would reduce the benefit.',
h_cr='Could your project earn carbon credits?',cr_p='Concrete with biochar can be eligible for durable carbon removal credits, as an individual project that meets a registry’s requirements. Nothing is guaranteed: each project must be measured, verified and approved.',
cr=[('Durable removal projects','Biochar, direct air capture and enhanced weathering sell credits in the premium market. Biochar traded around US$100–210 per tonne in 2025–26 (average about US$136); direct air capture sells above US$500. Projects of 1,000–3,000 t CO₂e a year can already cover their costs, depending on certification and monitoring.'),('Grouped projects','If your volume is below a registry’s minimum, join other producers under one umbrella project run by an integrator. Audit and certification costs are shared. Each member still needs measured data on its own biochar and mix.')],
cr_src='Prices: CDR.fyi, Puro.earth CORC index, Senken (2026). Check current figures before you plan.',
h_cta='Produce or specify lower-carbon concrete with us',cta_p='We are in the pilot stage. Tell us about your plant or your project and we will reply with next steps.',cta1='Talk to us',cta2='Evidence & status',
ct='pages/contact.html',ev_page='pages/evidence.html'),
'pt':dict(lang='pt-BR',loc='pt_BR',a='../',home='pt/index.html',alt='../index.html',altlbl='EN',cur='PT',title='PaveCarbon — Concreto de baixo carbono com biochar | Uma iniciativa da Hub Carbon',
desc='O biochar pode fixar carbono dentro do concreto e substituir parte do cimento. Veja as evidências, estime o CO₂ armazenado no seu concreto e entenda como projetos podem ser elegíveis a créditos de remoção de carbono.',
tag='Concreto de baixo carbono com biochar, com caminho para remoção de carbono verificada. Uma iniciativa da Hub Carbon.',pv='Privacidade',nav=['Para produtores','Compradores e parceiros','Evidências e status','Sobre','Calculadora','Fale conosco'],skip='Ir para o conteúdo',
pill='Em desenvolvimento · Fase piloto',h1='Concreto que mantém o carbono preso.',
lead='O cimento causa cerca de 8% das emissões globais de gases de efeito estufa. O biochar é carbono que as plantas captaram e o calor tornou estável. Misturado ao concreto, ele substitui parte do cimento e fica selado no material durante toda a vida da estrutura. A PaveCarbon ajuda produtores de concreto a fazer isso e a medir o resultado.',
b1='Estime o CO₂ armazenado',b2='Veja as evidências',svgalt='Corte de concreto com partículas de biochar guardando carbono',l1='Corte do concreto',l2='O biochar prende o carbono',
f=[('8%','das emissões globais de CO₂ vêm do cimento e do concreto'),('88%','do CO₂ do concreto vem do cimento, apenas ~11% da mistura'),('−3,3 kg','de CO₂e por kg de biochar, no melhor caso (varia com matéria-prima e processo)')],
facts_src='Fontes: Puro.earth (2025) e os estudos que ele cita.',
h_how='Da biomassa residual ao concreto que armazena carbono',how='O carbono fica onde foi colocado. O concreto não é queimado, compostado nem arado, então o carbono do biochar não volta à atmosfera.',
steps=[('Biomassa','Madeira ou resíduo agrícola que, de outra forma, apodreceria ou seria queimado.'),('Pirólise','Aquecida sem oxigênio, a biomassa vira biochar estável.'),('Moagem fina','Moído até um pó tão fino quanto o cimento.'),('Concreto','O biochar substitui parte do cimento no traço do concreto.')],
h_who='Por onde começamos e para quem é',prod=[('Mistura de concreto convencional','O primeiro foco. O biochar substitui parte do cimento no traço que você já produz. Fase: laboratório.'),('Piso intertravado','Em estudo. Acompanha os primeiros resultados do concreto e ainda não tem traço.')],who=[('Produtores de concreto','Use menos cimento e acrescente uma história de carbono documentada ao produto que você já vende.'),('Construtoras e incorporadoras','Especifique concreto pensado para menor carbono incorporado, com registros por lote que você pode mostrar a clientes e auditores.'),('Compradores e financiadores de carbono','Apoie projetos pensados para armazenamento rastreável e durável, sujeitos a verificação independente.')],
h_ev='O que a pesquisa já mostra',
ev=[('606 comparações, 51 artigos','Uma meta-análise de 2024 mostrou que pequenas doses de biochar (menos de 2,5% do ligante) podem manter ou melhorar a resistência à compressão. Biochars de origem vegetal elevaram em 3–13% a resistência aos 28 dias.','Zhao et al., Biochar 2024','https://doi.org/10.1007/s42773-024-00309-2'),
('Primeiros projetos: Tailândia e Quênia','O concreto com biochar já foi usado em mais de 2.500 m³ de pavimentos na Tailândia, guardando mais de 100 toneladas de biochar. No Quênia, um piloto de moradia acessível o associa a financiamento de carbono.','Puro.earth, 2025','https://puro.earth/insights/post/biochar-in-concrete-a-sustainable-solution-for-the-construction-industry/'),
('O cimento brasileiro está em movimento','O cimento brasileiro emite cerca de 580 kg de CO₂ por tonelada e o setor tem um roteiro Net Zero 2050. Usar menos cimento por metro cúbico é uma alavanca direta.','S&P Global, 2025','https://www.spglobal.com/energy/en/news-research/latest-news/fertilizers/111025-cement-sales-in-brazil-rise-in-october-2025-snic'),
('Um lugar reconhecido nos mercados de carbono','O biochar respondeu pela maior parte da remoção durável de carbono entregue nos últimos anos, e a Puro.earth trata o biochar no concreto como uma rota de armazenamento durável.','Puro.earth · CDR.fyi','https://puro.earth/insights/post/biochar-in-concrete-a-sustainable-solution-for-the-construction-industry/')],
lim='O que não afirmamos. Os ganhos são mais claros em doses baixas; com areia e brita o efeito pode deixar de ser significativo. Substituir 20–30% do cimento ainda está em fase de pesquisa, e o piso intertravado está em estudo. A PaveCarbon ainda não tem resultados certificados e nenhum padrão a aprovou. Vamos publicar nossos próprios ensaios, inclusive os que não sustentarem a ideia.',
more='Para ler mais',
h_calc='Quanto CO₂ o seu concreto pode armazenar?',calc_p='Informe o volume e o traço. O resultado é uma estimativa indicativa, feita com faixas publicadas, e não um certificado. Altere as premissas avançadas se tiver dados medidos.',
lab=dict(vol='Volume de concreto (m³)',cem='Cimento no traço (kg/m³)',rep='Parcela do cimento substituída por biochar',adv='Premissas avançadas',car='Carbono no biochar (%)',per='Parcela que permanece armazenada a longo prazo (%)',ded='Dedução por produção e transporte (%)',ef='Fator de emissão do cimento (t CO₂ por t)',prc='Preço da remoção de carbono (US$/t CO₂)'),
res='CO₂ armazenado no biochar (t CO₂e)',rows=[('Biochar utilizado','o-bio'),('Emissões de cimento evitadas (t CO₂e)','o-av'),('Benefício climático total','o-tot'),('Armazenado por m³ de concreto','o-m3'),('Valor indicativo se creditado','o-rev'),('Volume por ano para atingir 1.000 t CO₂e/ano','o-yr')],
warn='Acima de cerca de 10% de substituição o desempenho ainda é experimental. Ensaie resistência e durabilidade antes de confiar neste número.',
fine='Armazenamento = massa de biochar × % de carbono × 44/12 × permanência × (1 − dedução). O cimento evitado usa 0,58 t CO₂/t, próximo da média da indústria brasileira. Somente o carbono armazenado, e não as emissões de cimento evitadas, é a base de um crédito de remoção. Perda de resistência pode exigir mais cimento e reduzir o benefício.',
h_cr='Seu projeto pode gerar créditos de carbono?',cr_p='O concreto com biochar pode ser elegível a créditos de remoção durável de carbono, como projeto individual que cumpra os requisitos de um registro. Nada é garantido: cada projeto precisa ser medido, verificado e aprovado.',
cr=[('Projetos de remoção durável','Biochar, captura direta do ar e intemperismo acelerado vendem créditos no mercado premium. O biochar foi negociado entre US$ 100 e 210 por tonelada em 2025–26 (média em torno de US$ 136); a captura direta do ar passa de US$ 500. Projetos de 1.000 a 3.000 t CO₂e por ano já podem cobrir seus custos, conforme a certificação e o monitoramento.'),('Projetos agrupados','Se o seu volume for menor que o mínimo do registro, una-se a outros produtores sob um projeto guarda-chuva gerido por uma integradora. Os custos de auditoria e certificação são divididos. Cada participante ainda precisa de dados medidos do próprio biochar e traço.')],
cr_src='Preços: CDR.fyi, índice CORC da Puro.earth, Senken (2026). Confirme os valores atuais antes de planejar.',
h_cta='Produza ou especifique concreto de menor carbono conosco',cta_p='Estamos na fase piloto. Conte sobre sua fábrica ou seu projeto e responderemos com os próximos passos.',cta1='Fale conosco',cta2='Evidências e status',
ct='pages/contact.html',ev_page='pages/evidence.html')}
def page(k):
    t=T[k];a=t['a'];base='https://www.pavecarbon.com/'
    canon=base+('pt/' if k=='pt' else '');en=base;pt=base+'pt/'
    nav=t['nav'];lab=t['lab']
    ev=''.join(f'<article><h3>{h}</h3><p>{p}</p><a href="{u}" rel="noopener">{s}</a></article>' for h,p,s,u in t['ev'])
    st=''.join(f'<figure>{svg}<figcaption><b>{n}</b>{d}</figcaption></figure>' for svg,(n,d) in zip([S1,S2,S3,S4],t['steps']))
    fa=''.join(f'<div><b>{n}</b><span>{d}</span></div>' for n,d in t['f'])
    rows=''.join(f'<dt>{l}</dt><dd id="{i}">–</dd>' for l,i in t['rows'])
    cr=''.join(f'<article><h3>{h}</h3><p>{p}</p></article>' for h,p in t['cr'])
    who=''.join(f'<article><h3>{h}</h3><p>{p}</p></article>' for h,p in t['who'])
    prod=''.join(f'<div><b>{h}</b><span>{p}</span></div>' for h,p in t['prod'])
    slab=SLAB%dict(svgalt=t['svgalt'],l1=t['l1'],l2=t['l2'])
    def num(i,l,v,mn,mx,s):return f'<label for="{i}">{l}</label><input id="{i}" type="number" inputmode="decimal" min="{mn}" max="{mx}" step="{s}" value="{v}">'
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{canon}"><link rel="alternate" hreflang="en" href="{en}"><link rel="alternate" hreflang="pt-BR" href="{pt}"><link rel="alternate" hreflang="x-default" href="{en}">
<meta property="og:title" content="{t['title']}"><meta property="og:description" content="{t['desc']}"><meta property="og:type" content="website"><meta property="og:url" content="{canon}"><meta property="og:site_name" content="PaveCarbon"><meta property="og:locale" content="{t['loc']}"><meta property="og:image" content="{base}assets/og-image.png"><meta property="og:image:alt" content="PaveCarbon"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{base}assets/og-image.png">
<meta name="theme-color" content="#316745">
<link rel="icon" type="image/svg+xml" href="{a}favicon.svg?v=2"><link rel="icon" type="image/png" sizes="32x32" href="{a}favicon.png?v=2"><link rel="icon" href="{a}favicon.ico?v=2" sizes="any"><link rel="apple-touch-icon" href="{a}apple-touch-icon.png?v=2">
<link rel="stylesheet" href="{a}css/style.css?v=2"><link rel="stylesheet" href="{a}css/home.css?v=2">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"PaveCarbon","url":"{base}","logo":"{base}assets/logo.png","parentOrganization":{{"@type":"Organization","name":"Hub Carbon Limited","url":"https://www.hubcarbon.com/"}},"email":"info@hubcarbon.com"}}</script>
</head>
<body class="home">
<a class="skip" href="#main">{t['skip']}</a>
<header class="site-header"><div class="container nav"><a class="brand" href="index.html" aria-label="PaveCarbon"><img src="{a}assets/logo.png" alt="PaveCarbon" width="176" height="34"></a>
<button class="menu-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
<nav id="site-nav" class="site-nav"><a href="pages/makers.html">{nav[0]}</a><a href="pages/carbon.html">{nav[1]}</a><a href="pages/evidence.html">{nav[2]}</a><a href="pages/about.html">{nav[3]}</a><a href="#calculator">{nav[4]}</a><a class="nav-button" href="pages/contact.html">{nav[5]}</a></nav>
<div class="lang"><span>{t['cur']}</span><a href="{t['alt']}" hreflang="{'pt-BR' if k=='en' else 'en'}">{t['altlbl']}</a></div></div></header>
<main id="main">
<div class="container"><section class="hero2"><div><span class="pill">{t['pill']}</span><h1>{t['h1']}</h1><p class="lead">{t['lead']}</p><a class="btn" href="#calculator">{t['b1']}</a><a class="btn o" href="#evidence">{t['b2']}</a></div><div class="slab">{slab}</div></section>
<div class="facts">{fa}</div><p class="cap">{t['facts_src']}</p></div>
<section class="s"><div class="container"><h2>{t['h_how']}</h2><p style="margin-top:16px">{t['how']}</p><div class="flow">{st}</div></div></section>
<section class="s alt" id="solutions"><div class="container"><h2>{t['h_who']}</h2><div class="who">{who}</div><div class="prod">{prod}</div></div></section>
<section class="s dark" id="evidence"><div class="container"><h2>{t['h_ev']}</h2><div class="ev">{ev}</div><p class="limits">{t['lim']}</p></div></section>
<section class="s alt" id="calculator"><div class="container"><h2>{t['h_calc']}</h2><p style="margin-top:16px">{t['calc_p']}</p>
<div class="calc"><div>{num('vol',lab['vol'],100,1,1000000,1)}{num('cem',lab['cem'],320,150,600,5)}<label for="rep">{lab['rep']}: <span class="rv" id="repv">5%</span></label><input id="rep" type="range" min="1" max="30" step="1" value="5">
<details><summary>{lab['adv']}</summary>{num('car',lab['car'],75,40,95,1)}{num('per',lab['per'],90,50,100,1)}{num('ded',lab['ded'],20,0,60,1)}{num('ef',lab['ef'],0.58,0.3,1,0.01)}{num('prc',lab['prc'],136,20,600,1)}</details></div>
<div class="out" aria-live="polite"><div>{t['res']}</div><div class="big" id="o-st">–</div><dl>{rows}</dl><div class="warn" id="w">{t['warn']}</div><p class="fine">{t['fine']}</p></div></div></div></section>
<section class="s"><div class="container"><h2>{t['h_cr']}</h2><p style="margin-top:16px">{t['cr_p']}</p><div class="cr">{cr}</div><p class="src">{t['cr_src']}</p></div></section>
<section class="s alt final"><div class="container"><h2>{t['h_cta']}</h2><p style="margin:16px 0 24px">{t['cta_p']}</p><a class="btn" href="{t['ct']}">{t['cta1']}</a><a class="btn o" href="{t['ev_page']}">{t['cta2']}</a></div></section>
</main>
<footer class="footer"><div class="container footer-top"><div><img src="{a}assets/logo.png" alt="PaveCarbon" width="176" height="34"><p>{t['tag']}</p></div><div class="footer-links"><a href="pages/makers.html">{nav[0]}</a><a href="pages/carbon.html">{nav[1]}</a><a href="pages/evidence.html">{nav[2]}</a><a href="pages/about.html">{nav[3]}</a><a href="pages/contact.html">{nav[5]}</a><a href="pages/privacy.html">{t['pv']}</a><a href="https://www.hubcarbon.com/" rel="noopener noreferrer">Hub Carbon ↗</a></div></div><div class="container footer-bottom"><div>PaveCarbon · Hub Carbon Limited · England and Wales no. 15657271 · 71–75 Sheldon Street, London WC2H 9JQ</div><div>© 2026 Hub Carbon</div></div></footer>
<script src="{a}js/main.js?v=2"></script><script src="{a}js/calc.js?v=2"></script>
</body></html>'''
(R/'index.html').write_text(page('en'),encoding='utf-8');(R/'pt'/'index.html').write_text(page('pt'),encoding='utf-8');print('ok')
