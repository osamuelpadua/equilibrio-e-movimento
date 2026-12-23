# Gera dorivaldo/index.html (Dr. Dorivaldo) e geovana/index.html (Dra. Geovana)
# a partir da estrutura da LP do Dr. Augusto (jose-augusto/index.html).
# Uso: python _build/build.py
import os
import re, html, json
from urllib.parse import quote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(os.path.dirname(RAIZ), 'jose-augusto', 'index.html')
ref = open(REF, encoding='utf8').read()

# Trecho reaproveitado sem mudança: modal de depoimento + script (carrossel, FAQ, animações)
i_modal = ref.index('  <!-- Modal de depoimento completo -->')
i_end = ref.index('</body>')
MODAL_E_SCRIPT = ref[i_modal:i_end]
# ícones reaproveitados
WPP_SVG = re.search(r'<a [^>]*class="whatsapp-float".*?(<svg.*?</svg>)', ref, re.S).group(1)
# Ícones próprios dos 3 cards (traço dourado): avaliação, tratamento, retorno ao movimento.
_ICO = '<svg viewBox="0 0 24 24" fill="none" stroke="#9A7B22" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{}</svg>'
CARD_ICONS = [_ICO.format(p) for p in (
    '<rect width="8" height="4" x="8" y="2" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="m9 14 2 2 4-4"/>',
    '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/><path d="M3.22 12H9.5l.5-1 2 4.5 2-7 1.5 3.5h5.27"/>',
    '<circle cx="12" cy="4.5" r="1.6"/><path d="m9 21 3-7 3 7"/><path d="m5.5 8.5 6.5 2 6.5-2"/><path d="M12 10.5V14"/>',
)]
BADGE = '<span class="rc-badge" aria-hidden="true"><svg width="10" height="8" viewBox="0 0 10 8" fill="none"><path d="M1 4l3 3 5-6" stroke="white" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'
FAQ_ICON = '''<span class="faq-icon" aria-hidden="true">
              <svg width="22" height="22" viewBox="0 0 22 22" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M5.5 8.5L11 14L16.5 8.5" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
              </svg>
            </span>'''
POS_ICON = '<span class="pos-card-icon"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 10 12 5 2 10l10 5 10-5Z"/><path d="M6 12v5c3 2.5 9 2.5 12 0v-5"/><path d="M22 10v6"/></svg></span>'
ICON_PIN = '''<svg width="28" height="28" viewBox="0 0 28 28" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M14 24C17.5 19.7 21 16.5 21 11.8C21 7.9 17.9 5 14 5C10.1 5 7 7.9 7 11.8C7 16.5 10.5 19.7 14 24Z" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/><circle cx="14" cy="12" r="2.6" fill="currentColor"/></svg>'''
ICON_TEL = re.search(r'(<svg width="28" height="28" viewBox="0 0 28 28" fill="none" xmlns="http://www.w3.org/2000/svg">\s*<path d="M20.7149.*?</svg>)', ref, re.S).group(1)
ICON_IG = '''<svg width="28" height="28" viewBox="0 0 28 28" fill="none" xmlns="http://www.w3.org/2000/svg"><rect x="4.25" y="4.25" width="19.5" height="19.5" rx="5.75" stroke="currentColor" stroke-width="2.1"/><circle cx="14" cy="14" r="4.65" stroke="currentColor" stroke-width="2.1"/><circle cx="20.2" cy="7.8" r="1.4" fill="currentColor"/></svg>'''

ENDERECO = 'R. Margarida, 30 - Jardim das Paineiras, Chavantes - SP'
CEP = '18970-150'
GEO = (-23.0436647, -49.7092004)
MAPA_EMBED = 'https://www.google.com/maps?q=Cl%C3%ADnica%20Equil%C3%ADbrio%20e%20Movimento%2C%20R.%20Margarida%2C%2030%2C%20Chavantes%20-%20SP&z=17&output=embed'


def iniciais(nome):
    p = [x for x in re.split(r'\s+', nome) if x[:1].isalpha()]
    return (p[0][0] + (p[-1][0] if len(p) > 1 else '')).upper()


def stamp_svg(texto):
    # Selo circular: texto num círculo, girando como o stamp-txt da referência.
    return f'''<svg class="stamp-txt" viewBox="0 0 600 600" width="600" height="600" aria-hidden="true">
              <defs><path id="stamp-circulo" d="M300,300 m-250,0 a250,250 0 1,1 500,0 a250,250 0 1,1 -500,0"/></defs>
              <text><textPath href="#stamp-circulo" textLength="1560" lengthAdjust="spacing">{texto}</textPath></text>
            </svg>'''


def questionario(d):
    """Perguntas de qualificação que aparecem antes de abrir o WhatsApp.
    O script intercepta qualquer link para wa.me na página (botões, ícone flutuante,
    contato) e só libera o WhatsApp para quem pode vir presencialmente e seguir particular.
    Sem JavaScript, os links continuam indo direto para o WhatsApp."""
    q = d['quali']
    return f'''  <!-- Perguntas de qualificação antes do WhatsApp -->
  <div class="quali" id="quali" hidden role="dialog" aria-modal="true" aria-labelledby="quali-t1">
    <div class="quali__backdrop" data-quali-fechar></div>
    <div class="quali__painel" tabindex="-1">
      <button class="quali__fechar" type="button" data-quali-fechar aria-label="Fechar">&times;</button>
      <p class="quali__passo">Antes de agendar <span data-quali-n>· 1 de 2</span></p>
      <div class="quali__barra" aria-hidden="true"><span></span></div>

      <div data-etapa="1">
        <h3 class="quali__titulo" id="quali-t1">O tratamento é presencial em <span class="nowrap">Chavantes-SP</span>. Você consegue comparecer?</h3>
        <div class="quali__opcoes">
          <button class="quali__opcao" type="button" data-ir="2" data-resp="mora-em-chavantes"><span>Sim, moro em <span class="nowrap">Chavantes-SP</span></span></button>
          <button class="quali__opcao" type="button" data-ir="2" data-resp="vem-de-outra-cidade"><span>Sim, venho de outra cidade</span></button>
          <button class="quali__opcao" type="button" data-ir="fora" data-resp="nao-pode-presencial"><span>Não consigo ir presencialmente</span></button>
        </div>
      </div>

      <div data-etapa="2" hidden>
        <h3 class="quali__titulo" id="quali-t2">O atendimento é particular</h3>
        <p class="quali__texto">{q['particular']}</p>
        <div class="quali__opcoes">
          <a class="quali__opcao quali__opcao--whats" href="#" target="_blank" rel="noopener" data-quali-whats data-resp="segue-particular"><span>Sim, consigo seguir particular</span></a>
          <button class="quali__opcao" type="button" data-ir="particular" data-resp="nao-pode-particular"><span>Hoje não consigo pagar particular</span></button>
        </div>
        <button class="quali__voltar" type="button" data-ir="1">Voltar</button>
      </div>

      <div data-etapa="fora" hidden>
        <h3 class="quali__titulo" id="quali-tfora">Obrigado pela sinceridade</h3>
        <p class="quali__texto">Nosso tratamento é presencial, em <span class="nowrap">Chavantes-SP</span>. Como você não consegue comparecer, talvez a gente não seja o ideal para o seu caso agora.</p>
        <button class="quali__voltar" type="button" data-ir="1">Voltar</button>
      </div>

      <div data-etapa="particular" hidden>
        <h3 class="quali__titulo" id="quali-tparticular">Tudo bem</h3>
        <p class="quali__texto">Como o atendimento é particular, talvez a gente não seja o ideal para o seu momento agora.</p>
        <button class="quali__voltar" type="button" data-ir="2">Voltar</button>
      </div>
    </div>
  </div>
  <script>
    /* Perguntas de qualificação: abrem no lugar do WhatsApp e só liberam o link no fim */
    (function () {{
      var modal = document.getElementById('quali');
      if (!modal) return;
      var painel = modal.querySelector('.quali__painel');
      var barra = modal.querySelector('.quali__barra span');
      var passo = modal.querySelector('[data-quali-n]');
      var whats = modal.querySelector('[data-quali-whats]');
      var ultimoFoco = null;

      function registrar(resp) {{
        if (window.dataLayer && resp) window.dataLayer.push({{ event: 'qualificacao', resposta: resp }});
      }}
      function etapa(nome) {{
        Array.prototype.forEach.call(modal.querySelectorAll('[data-etapa]'), function (el) {{
          el.hidden = el.getAttribute('data-etapa') !== nome;
        }});
        modal.setAttribute('aria-labelledby', 'quali-t' + nome);
        passo.textContent = nome === '1' ? '· 1 de 2' : nome === '2' ? '· 2 de 2' : '';
        barra.style.width = nome === '1' ? '50%' : '100%';
        var alvo = modal.querySelector('[data-etapa="' + nome + '"] .quali__opcao, [data-etapa="' + nome + '"] .quali__voltar');
        if (alvo) alvo.focus();
      }}
      function abrir(link) {{
        ultimoFoco = link;
        whats.href = link.href;
        modal.hidden = false;
        document.documentElement.style.overflow = 'hidden';
        etapa('1');
      }}
      function fechar() {{
        modal.hidden = true;
        document.documentElement.style.overflow = '';
        if (ultimoFoco) ultimoFoco.focus();
      }}

      document.addEventListener('click', function (e) {{
        var link = e.target.closest('a[href^="https://wa.me/"]');
        if (!link || modal.contains(link)) return;
        e.preventDefault();
        abrir(link);
      }});
      modal.addEventListener('click', function (e) {{
        var alvo = e.target.closest('[data-ir], [data-quali-whats], [data-quali-fechar]');
        if (!alvo) return;
        registrar(alvo.getAttribute('data-resp'));
        if (alvo.hasAttribute('data-quali-whats')) {{ setTimeout(fechar, 0); return; }}
        if (alvo.hasAttribute('data-quali-fechar')) {{ fechar(); return; }}
        etapa(alvo.getAttribute('data-ir'));
      }});
      modal.addEventListener('keydown', function (e) {{
        if (e.key === 'Escape') {{ fechar(); return; }}
        if (e.key !== 'Tab') return;
        var focaveis = Array.prototype.filter.call(painel.querySelectorAll('a[href], button'), function (el) {{ return el.offsetParent !== null; }});
        if (!focaveis.length) return;
        var primeiro = focaveis[0], ultimo = focaveis[focaveis.length - 1];
        if (e.shiftKey && document.activeElement === primeiro) {{ e.preventDefault(); ultimo.focus(); }}
        else if (!e.shiftKey && document.activeElement === ultimo) {{ e.preventDefault(); primeiro.focus(); }}
      }});
    }})();
  </script>'''


def pagina(d):
    wa = f"https://wa.me/{d['whats']}?text={quote(d['msg'])}"
    btn = lambda txt='Agendar consulta', extra='': f'''<a href="{wa}" class="btn-cta{extra}" target="_blank" rel="noopener">
            {txt}
          </a>'''
    a = d['assets']  # prefixo de caminho, sempre absoluto
    SITE = d['url'].rstrip('/')  # domínio próprio de cada profissional
    # ---------- condições ----------
    conds = []
    for k, c in enumerate(d['condicoes']):
        mod = ' condition-block--dark' if c.get('dark') else (' condition-block--gray' if k % 2 else '')
        if c.get('video'):
            midia = f'''<div class="condition-media condition-media--video">
        <video autoplay loop muted playsinline preload="metadata" aria-label="{c['alt']}">
          <source src="{c['video']}" type="video/mp4">
        </video>
      </div>'''
        else:
            midia = f'''<div class="condition-media">
        <img src="{c['img']}" loading="lazy" decoding="async" width="1200" height="900" class="condition-img" alt="{c['alt']}">
      </div>'''
        tag = f'\n        <span class="condition-tag">{c["tag"]}</span>' if c.get('tag') else ''
        corpo = '\n'.join(f'        <p class="condition-body">{p}</p>' for p in c['textos'])
        pts = '\n'.join(f'          <li>{p}</li>' for p in c['pontos'])
        conds.append(f'''  <section class="condition-block{mod}" id="{c['id']}">
    <div class="condition-inner">

      {midia}

      <div class="condition-text">{tag}
        <h2 class="condition-title">{c['titulo']}</h2>
{corpo}
        <ul class="condition-points">
{pts}
        </ul>
        {btn()}
      </div>

    </div>
  </section>''')
    # ---------- recursos (bloco escuro com os recursos usados no tratamento) ----------
    recursos_html = ''
    if d.get('recursos'):
        r = d['recursos']
        itens = '\n'.join(f'''        <li class="recurso">
          <span class="recurso-num">{k + 1:02d}</span>
          <h3>{t}</h3>
          <p>{p}</p>
        </li>''' for k, (t, p) in enumerate(r['itens']))
        recursos_html = f'''  <section class="recursos-block" id="recursos">
    <div class="recursos-inner">
      <div class="recursos-header">
        <span class="condition-tag">{r['tag']}</span>
        <h2 class="recursos-title">{r['titulo']}</h2>
        <p class="recursos-intro">{r['intro']}</p>
      </div>
      <ul class="recursos-grid">
{itens}
      </ul>
      <div class="recursos-footer">
        <p>{r['rodape']}</p>
        {btn()}
      </div>
    </div>
  </section>'''
    # ---------- depoimentos ----------
    reviews = []
    for r in d['depoimentos']:
        t = html.escape(r['texto'])
        reviews.append(f'''            <article class="review-card">
              <div class="rc-header">
                <div class="rc-avatar">{iniciais(r['nome'])}</div>
                <div class="rc-info">
                  <strong class="rc-name">{r['nome']}</strong>
                  <span class="rc-count">Avaliação no Google</span>
                </div>
              </div>
              <div class="rc-stars" aria-label="5 estrelas">
                <span class="rc-stars-icons" aria-hidden="true">★★★★★</span>
                <span class="rc-rating">5,0</span>
                {BADGE}
              </div>
              <p class="rc-text is-clamped">{t}</p>
              <button class="rc-read-more" type="button" data-review-open>Ler depoimento completo</button>
              <div class="rc-full-text" hidden>
                <p>{html.escape(' '.join(r.get('completo', [r['texto']])))}</p>
              </div>
            </article>''')
    # ---------- formação ----------
    pos = '\n'.join(f'''        <li class="pos-card">
          {POS_ICON}
          <span class="pos-card-text">
            <span class="pos-card-label">{p[0]}</span>
            <span class="pos-card-name">{p[1]}</span>
          </span>
        </li>''' for p in d['formacao'])
    # bloco de formação só aparece se houver itens
    formacao_html = f'''
    <div class="profile-pos">
      <div class="profile-pos-head">
        <span class="profile-pos-kicker">Formação</span>
        <h3 class="profile-pos-title">{d.get('formacao_titulo', 'Formação e cursos')}</h3>
      </div>
      <ul class="pos-grid">
{pos}
      </ul>
    </div>''' if d['formacao'] else ''
    # ---------- FAQ ----------
    faqs = []
    for k, (q, r) in enumerate(d['faq']):
        faqs.append(f'''        <article class="faq-item{' is-open' if k == 0 else ''}">
          <button class="faq-question" type="button" aria-expanded="{'true' if k == 0 else 'false'}">
            <span>{q}</span>
            {FAQ_ICON}
          </button>
          <div class="faq-answer">
            <div class="faq-answer-inner">
              <p>{r}</p>
            </div>
          </div>
        </article>''')
    cards = '\n'.join(f'''        <div class="card">
          <div class="card-icon">{CARD_ICONS[k]}</div>
          <h3>{t}</h3>
          <p>{p}</p>
        </div>''' for k, (t, p) in enumerate(d['etapas']))
    h1 = ' '.join(f'<span class="h1-l{" gradient-text" if k == len(d["h1"]) - 1 else ""}">{l}</span>' for k, l in enumerate(d['h1']))
    faq_ld = [{"@type": "Question", "name": html.unescape(re.sub('<[^>]+>', '', q)), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub('<[^>]+>', '', r))}} for q, r in d['faq'] if 'CONFIRMAR' not in r]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "MedicalWebPage", "@id": d['url'] + "#webpage", "url": d['url'], "name": d['title'], "inLanguage": "pt-BR",
         "about": {"@id": d['url'] + "#profissional"}, "specialty": "https://schema.org/Physiotherapy"},
        {"@type": "Person", "@id": d['url'] + "#profissional", "name": d['nome_ld'], "honorificPrefix": d['prefixo'], "jobTitle": "Fisioterapeuta",
         "image": SITE + a + d['foto'] + '-1000.webp', "knowsAbout": d['knows'], "sameAs": [d['instagram_url']],
         "worksFor": {"@id": d['url'] + "#consultorio"}},
        {"@type": ["MedicalClinic", "Physiotherapy"], "@id": d['url'] + "#consultorio", "name": d['nome_consultorio'], "url": d['url'],
         "telephone": d['tel_ld'], "medicalSpecialty": "Physiotherapy", "priceRange": "$$",
         "address": {"@type": "PostalAddress", "streetAddress": "Rua Margarida, 30 – Jardim das Paineiras", "addressLocality": "Chavantes", "addressRegion": "SP", "postalCode": CEP, "addressCountry": "BR"},
         "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
         "areaServed": [{"@type": "City", "name": c} for c in ("Chavantes", "Ourinhos", "Santa Cruz do Rio Pardo", "Ipaussu", "Bernardino de Campos")],
         "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "18:00"}],
         "aggregateRating": {"@type": "AggregateRating", "ratingValue": "5.0", "reviewCount": str(len(d['depoimentos'])), "bestRating": "5"},
         "hasMap": d['maps']},
        {"@type": "FAQPage", "@id": d['url'] + "#duvidas", "mainEntity": faq_ld}]}
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{d['title']}</title>
  <meta name="description" content="{d['description']}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
  <link rel="canonical" href="{d['url']}">
  <meta name="author" content="{d['nome']}">
  <meta name="theme-color" content="#3A0618">
  <meta name="format-detection" content="telephone=no">
  <meta name="geo.region" content="BR-SP">
  <meta name="geo.placename" content="Chavantes">
  <meta name="geo.position" content="{GEO[0]};{GEO[1]}">
  <meta name="ICBM" content="{GEO[0]}, {GEO[1]}">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{d['nome']}">
  <meta property="og:title" content="{d['title']}">
  <meta property="og:description" content="{d['og_desc']}">
  <meta property="og:url" content="{d['url']}">
  <meta property="og:image" content="{SITE}{a}og-image.jpg">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{d['nome']}, fisioterapeuta em Chavantes">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{d['title']}">
  <meta name="twitter:description" content="{d['og_desc']}">
  <meta name="twitter:image" content="{SITE}{a}og-image.jpg">
  <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
  </script>
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500;1,600&display=swap">
  <link rel="preload" as="image" href="{a}{d['foto']}-recorte-1000.webp" imagesrcset="{a}{d['foto']}-recorte-600.webp 600w, {a}{d['foto']}-recorte-1000.webp 1000w, {a}{d['foto']}-recorte-1600.webp 1600w" imagesizes="(max-width: 820px) min(460px, 100vw), (max-width: 1100px) 720px, 830px" fetchpriority="high">
  <link rel="stylesheet" href="{a}style.css">
  <style>
    .logo-clinica {{ display: inline-block; line-height: 0; }}
    .logo-clinica img {{ height: 72px; width: auto; }}
    @media (max-width: 820px) {{ .logo-clinica img {{ height: 58px; }} }}
    /* etiqueta de vidro sobre a foto: nome + profissão e registro */
    .foto-etiqueta {{ position: absolute; z-index: 3; right: -40%; bottom: 174px; margin: 0; display: inline-flex; align-items: center; gap: 14px;
      padding: 15px 32px 15px 20px; border-left: 3px solid #D4B05A; white-space: nowrap; color: #EADCCB;
      background: rgba(40, 26, 22, .46); -webkit-backdrop-filter: blur(22px) saturate(55%); backdrop-filter: blur(22px) saturate(55%);
      box-shadow: 0 18px 40px -18px rgba(0, 0, 0, .5); animation: entrance 1s var(--ease-out) .5s backwards; }}
    .foto-etiqueta .et-ponto {{ position: relative; flex: none; width: 8px; height: 8px; border-radius: 50%; background: #D4B05A; box-shadow: 0 0 0 4px rgba(212, 176, 90, .2); }}
    .foto-etiqueta .et-ponto::after {{ content: ""; position: absolute; inset: 0; border-radius: 50%; background: #D4B05A; animation: et-pulso 2.8s cubic-bezier(.22, .61, .36, 1) infinite; }}
    @keyframes et-pulso {{ 0% {{ transform: scale(1); opacity: .55; }} 70%, 100% {{ transform: scale(3.4); opacity: 0; }} }}
    .foto-etiqueta .et-texto {{ display: flex; flex-direction: column; gap: 6px; }}
    .foto-etiqueta strong {{ font-family: 'Playfair Display', Georgia, serif; font-size: 17px; font-weight: 600; line-height: 1.35; color: #FBF6EF; }}
    .foto-etiqueta small {{ font-family: 'Montserrat', Arial, sans-serif; font-size: 10.5px; font-weight: 600; line-height: 1.5; letter-spacing: .16em; text-transform: uppercase; color: #E3CB86; }}
    @media (prefers-reduced-motion: reduce) {{ .foto-etiqueta, .foto-etiqueta .et-ponto::after {{ animation: none; }} }}
    @media (max-width: 1100px) {{ .foto-etiqueta {{ display: none; }} }}
    /* ambientação da foto: cores um pouco mais quentes + luz dourada lateral vinda da direita.
       A .doctor-luz é a mesma foto, virada em silhueta dourada, mostrada só no lado direito. */
    .hero .doctor-img {{ filter: sepia(.1) saturate(1.04) drop-shadow(0 30px 60px rgba(20, 6, 8, .45)) drop-shadow(26px -10px 46px rgba(214, 170, 96, .28)); }}
    /* camadas de luz recortadas no formato da foto (mask = o próprio recorte) */
    .hero .doctor-luz, .hero .doctor-sombra, .hero .doctor-brilho {{ width: auto; z-index: 2; pointer-events: none; filter: none;
      -webkit-mask: var(--recorte) center / 100% 100% no-repeat; mask: var(--recorte) center / 100% 100% no-repeat; }}
    .hero .doctor-luz {{ mix-blend-mode: multiply; opacity: .55; background: linear-gradient(to left, rgba(214, 160, 80, .9) 0%, rgba(214, 160, 80, .35) 35%, rgba(214, 160, 80, 0) 65%); }}
    .hero .doctor-sombra {{ mix-blend-mode: multiply; opacity: .45; background: linear-gradient(to right, rgba(60, 14, 24, .9) 0%, rgba(60, 14, 24, .3) 30%, rgba(60, 14, 24, 0) 55%); }}
    .hero .doctor-brilho {{ mix-blend-mode: screen; opacity: .5; background: linear-gradient(to left, rgba(255, 226, 170, .9) 0%, rgba(255, 226, 170, 0) 18%); }}
    @media (max-width: 820px) {{ .hero .doctor-luz, .hero .doctor-sombra, .hero .doctor-brilho {{ display: none; }} }}
    .logo-assinatura {{ display: inline-flex; align-items: center; gap: 12px; text-decoration: none; }}
    .logo-assinatura img {{ height: 46px; width: auto; }}
    .logo-assinatura span {{ display: grid; gap: 4px; font-family: 'Playfair Display', Georgia, serif; font-size: 21px; font-weight: 600; line-height: 1; color: #FBF6EF; }}
    .logo-assinatura small {{ font-family: 'Montserrat', Arial, sans-serif; font-size: 10.5px; font-weight: 600; letter-spacing: .2em; text-transform: uppercase; color: #E3CB86; }}
    .contact-brand {{ display: flex; flex-wrap: wrap; align-items: center; gap: 18px 28px; }}
    .contact-brand .logo-assinatura span {{ color: #3A0618; }}
    .contact-brand .logo-assinatura small {{ color: #8A6A1C; }}
    .contact-brand .contact-logo {{ height: 52px; width: auto; }}
    .pos-grid {{ grid-template-columns: repeat(auto-fit, minmax(180px, 220px)); justify-content: center; }}
  </style>
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo</a>

  <div class="top-bar"></div>

  <main id="conteudo">
  <!-- ======================== HERO ======================== -->
  <section class="hero">
    <div class="hero-bg" aria-hidden="true">
      <div class="hero-ambient"><img src="{d.get('ambiente', '/assets/img/hero-ambiente-v2')}.webp" srcset="{d.get('ambiente', '/assets/img/hero-ambiente-v2')}-900.webp 900w, {d.get('ambiente', '/assets/img/hero-ambiente-v2')}.webp 1600w" sizes="(max-width: 820px) 100vw, 64vw" alt="" width="1600" height="905"></div>
      <div class="hero-spine"></div>
      <div class="hero-light"></div>
    </div>

    <div class="hero-inner">
      <header class="hero-header">
        <a class="logo-clinica" href="{d['home']}" aria-label="Clínica Equilíbrio &amp; Movimento, {d['nome']}">
          <img src="/assets/img/logo-horizontal-fundo-escuro.svg" alt="Clínica Equilíbrio &amp; Movimento" width="1021" height="272">
        </a>
      </header>

      <div class="hero-content">
        <div class="hero-left">
          <span class="hero-kicker">{d['kicker']}</span>
          <h1>
            {h1}
          </h1>

          <p class="subtext">
            {d['subtext']}
          </p>

          {btn('Agende sua consulta')}

          <p class="crefito"><span class="nowrap">{d['nome'].upper()}</span><span class="sep-meta"> &middot; </span><span class="nowrap">{d['registro']}</span></p>
        </div>

        <div class="hero-right">
          <div class="stamp-wrapper" aria-hidden="true">
            {stamp_svg(d['selo'])}
            <img src="/assets/img/stamp-iso.svg" class="stamp-iso" width="600" height="600" alt="">
          </div>
          <p class="foto-etiqueta" style="bottom: {d.get('etiqueta_bottom', 174)}px"><span class="et-ponto" aria-hidden="true"></span><span class="et-texto"><strong>{d['nome']}</strong><small>{d['etiqueta']}</small></span></p>
          <img src="{a}{d['foto']}-recorte-1000.webp" srcset="{a}{d['foto']}-recorte-600.webp 600w, {a}{d['foto']}-recorte-1000.webp 1000w, {a}{d['foto']}-recorte-1600.webp 1600w" sizes="(max-width: 820px) min(460px, 100vw), (max-width: 1100px) 720px, 830px" class="doctor-img" width="1000" height="{d['foto_h']}" alt="{d['foto_alt']}" fetchpriority="high">
          <div class="doctor-img doctor-luz" aria-hidden="true" style="--recorte: url({a}{d['foto']}-recorte-1000.webp); aspect-ratio: 1000 / {d['foto_h']}"></div>
          <div class="doctor-img doctor-sombra" aria-hidden="true" style="--recorte: url({a}{d['foto']}-recorte-1000.webp); aspect-ratio: 1000 / {d['foto_h']}"></div>
          <div class="doctor-img doctor-brilho" aria-hidden="true" style="--recorte: url({a}{d['foto']}-recorte-1000.webp); aspect-ratio: 1000 / {d['foto_h']}"></div>
        </div>
      </div>
    </div>

    <!-- faixa de vidro sobre a base do hero -->
    <div class="hero-bar glass">
      <div class="hero-bar-inner">
        <h2 class="hero-bar-title"><span>{d.get('faixa', ('Volte a', 'se movimentar', 'sem dor'))[0]}</span> <span>{d.get('faixa', ('Volte a', 'se movimentar', 'sem dor'))[1]}</span> <strong>{d.get('faixa', ('Volte a', 'se movimentar', 'sem dor'))[2]}</strong></h2>
        <p class="hero-bar-text">{d['hero_bar']}</p>
      </div>
    </div>
  </section>

  <!-- ======================== TRATAMENTO ======================== -->
  <section class="treatment-block" id="tratamento">
    <div class="treatment-inner">

      <div class="treatment-header">
        <span class="tagline">Tratamento</span>
        <h2 class="treatment-title">{d.get('treatment_title', 'Veja como você pode voltar a ter qualidade de vida')}</h2>
        <p class="treatment-desc">{d['treatment_desc']}</p>
      </div>

      <div class="cards-grid">
{cards}
      </div>

      <div class="treatment-footer">
        <p>{d['treatment_footer']}</p>
        {btn('Agendar consulta', ' btn-cta--center')}
      </div>

    </div>
  </section>

  <!-- ======================== PROBLEMAS ======================== -->
  <section class="problems-block">
    <div class="problems-grain"></div>

    <div class="problems-inner">
      <div class="problems-img-col">
        <img src="{d['problems_img']}" loading="lazy" decoding="async" width="{d['problems_wh'][0]}" height="{d['problems_wh'][1]}" class="problems-img" alt="{d['problems_alt']}">
      </div>

      <h2 class="problems-headline">{d['problems_title']}</h2>

      <p class="problems-body">{d['problems_body']}</p>
    </div>
  </section>

{chr(10).join(conds)}
{recursos_html}

  <!-- ======================== DEPOIMENTOS ======================== -->
  <section class="reviews-block" id="depoimentos">
    <div class="reviews-grain"></div>
    <div class="reviews-inner">

      <div class="reviews-header">
        <span class="reviews-tagline">Depoimentos</span>
        <h2 class="reviews-title"><strong>O que dizem</strong> os pacientes</h2>
        <a class="reviews-summary" href="{d['maps']}" target="_blank" rel="noopener" aria-label="Ver as avaliações no Google">
          <span class="stars" aria-hidden="true">★★★★★</span>
          <span>Avaliações no Google</span>
        </a>
      </div>

      <div class="reviews-carousel" role="region" aria-roledescription="carrossel" aria-label="Depoimentos de pacientes" tabindex="0">
        <button class="carousel-btn carousel-btn--prev" aria-label="Anterior">
          <svg width="48" height="48" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg">
            <circle cx="24" cy="24" r="23" stroke="rgba(255,255,255,0.45)" stroke-width="1.5"/>
            <path d="M27 16l-8 8 8 8" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </button>

        <div class="carousel-viewport">
          <div class="reviews-track">

{chr(10).join(reviews)}

          </div>
        </div>

        <button class="carousel-btn carousel-btn--next" aria-label="Próximo">
          <svg width="48" height="48" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg">
            <circle cx="24" cy="24" r="23" stroke="rgba(255,255,255,0.45)" stroke-width="1.5"/>
            <path d="M21 16l8 8-8 8" stroke="white" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </button>
      </div>

      <div class="reviews-pagination" aria-label="Navegação dos depoimentos"></div>

      <div class="reviews-footer">
        <div class="reviews-divider"></div>
        <div class="reviews-cta-row">
          <p class="reviews-cta-text">Se identificou com<br>algum desses relatos?</p>
          {btn()}
        </div>
      </div>

    </div>
  </section>

  <!-- ======================== PERFIL ======================== -->
  <section class="profile-block" id="sobre">
    <div class="profile-inner">
      <div class="profile-media">
        <img src="{a}{d['perfil_img']}" loading="lazy" decoding="async" width="800" height="1000" alt="{d['perfil_alt']}" class="profile-image">
      </div>

      <div class="profile-content">
        <h2 class="profile-title">{d['nome']}</h2>
        <p class="profile-meta">{d['profile_meta']}</p>

        <div class="profile-body">
{chr(10).join(f'          <p>{p}</p>' for p in d['perfil'])}
        </div>


        <div class="profile-socials" aria-label="Redes sociais de {d['nome']}">
          <a href="{d['instagram_url']}" class="profile-social-btn" target="_blank" rel="noopener" aria-label="Instagram de {d['nome']}">
            <img src="/assets/img/ig-icon.svg" alt="" class="profile-social-icon" width="24" height="24" aria-hidden="true">
          </a>

          <a href="{wa}" class="profile-social-btn" target="_blank" rel="noopener" aria-label="WhatsApp de {d['nome']}">
            <img src="/assets/img/wpp-icon.svg" alt="" class="profile-social-icon" width="24" height="24" aria-hidden="true">
          </a>
        </div>
      </div>
    </div>
{formacao_html}
  </section>

  <!-- ======================== FAQ ======================== -->
  <section class="faq-block" id="duvidas">
    <div class="faq-inner">
      <div class="faq-header">
        <span class="faq-tagline">Perguntas frequentes</span>
        <h2 class="faq-title">Ainda com dúvidas?</h2>
        <p class="faq-subtitle">As perguntas que os pacientes mais fazem antes da primeira consulta.</p>
      </div>

      <div class="faq-list">

{chr(10).join(faqs)}
      </div>

      <div class="faq-footer">
        <div class="faq-divider"></div>
        <div class="faq-cta-row">
          <p class="faq-cta-text"><strong>Ficou alguma dúvida?</strong> Chame no WhatsApp e agende sua consulta.</p>
          {btn('Falar no WhatsApp')}
        </div>
      </div>
    </div>
  </section>

  <!-- ======================== CONTATO ======================== -->
  <section class="contact-block" id="contato">
    <div class="contact-inner">
      <div class="contact-panel">
        <div class="contact-header">
          <span class="contact-tagline">Onde estamos</span>
          <h2 class="contact-title">Contato</h2>
        </div>

        <div class="contact-cards">
          <a href="{d['maps']}" class="contact-card contact-card--featured" target="_blank" rel="noopener" aria-label="Abrir endereço no Google Maps">
            <span class="contact-card-icon" aria-hidden="true">
              {ICON_PIN}
            </span>
            <span class="contact-card-text">{ENDERECO}<br><small style="font-weight:500">Clínica Equilíbrio &amp; Movimento</small></span>
          </a>

          <a href="{wa}" class="contact-card" target="_blank" rel="noopener" aria-label="Agendar pelo WhatsApp">
            <span class="contact-card-icon" aria-hidden="true">
              {ICON_TEL}
            </span>
            <span class="contact-card-text">{d['tel']} · WhatsApp</span>
          </a>

          <a href="{d['instagram_url']}" class="contact-card" target="_blank" rel="noopener" aria-label="Abrir Instagram">
            <span class="contact-card-icon" aria-hidden="true">
              {ICON_IG}
            </span>
            <span class="contact-card-text">{d['instagram']}</span>
          </a>
        </div>

        <p class="contact-hours"><strong>Segunda a sexta, das 8h às 18h, com hora marcada.</strong> Agende pelo WhatsApp; não é preciso encaminhamento médico.</p>

        <div class="contact-brand">
          <img src="/assets/img/logo-horizontal-fundo-claro.svg" loading="lazy" decoding="async" width="360" height="96" alt="Clínica Equilíbrio &amp; Movimento" class="contact-logo">
        </div>
      </div>

      <div class="contact-map-wrap">
        <iframe
          class="contact-map"
          title="Mapa da Clínica Equilíbrio &amp; Movimento em Chavantes"
          loading="lazy"
          referrerpolicy="no-referrer-when-downgrade"
          src="{MAPA_EMBED}">
        </iframe>
      </div>
    </div>
  </section>
  </main>

  <!-- ======================== RODAPÉ ======================== -->
  <footer class="site-footer">
    <div class="site-footer-grain"></div>
    <div class="site-footer-inner">
      <p class="site-footer-copy">© <span id="footer-year"></span> - {d['nome']}<span class="site-footer-sep"> · </span><span class="site-footer-reg">{d['registro']}.</span> <span class="site-footer-reg">Todos os direitos reservados.</span> <a href="https://clinicaequilibriomovimento.com.br/" style="color: inherit; text-decoration: underline; text-underline-offset: 3px;">Conheça a Clínica Equilíbrio &amp; Movimento</a></p>

      <a href="https://samuelpadua.com.br/" class="site-footer-credit" target="_blank" rel="noopener" aria-label="Design e Desenvolvimento por Samuel Pádua Web Designer">
        <span class="site-footer-credit-text">Design e Desenvolvimento:</span>
        <img src="/assets/img/logo-samuel.svg" loading="lazy" decoding="async" alt="Samuel Pádua Web Designer" class="site-footer-credit-logo" width="114" height="23">
      </a>
    </div>
  </footer>

  <!-- WhatsApp flutuante -->
  <a href="{wa}" class="whatsapp-float" target="_blank" rel="noopener" aria-label="Agendar pelo WhatsApp">
    <span class="wpp-badge">Agende sua consulta</span>
    {WPP_SVG}
  </a>

{questionario(d)}
{MODAL_E_SCRIPT}</body>
</html>
'''


import sys  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conteudo import DORIVALDO, GEOVANA, CLINICA  # noqa: E402
import clinica  # noqa: E402
import links  # noqa: E402


def relativo(pag, prefixo):
    """Troca caminhos da raiz do site (/assets/..., /favicon...) por caminhos
    relativos, para a página funcionar na raiz de um domínio (Vercel) e numa
    subpasta (GitHub Pages: /equilibrio-e-movimento/). URLs com // ficam como estão."""
    return re.sub(r'''(?<=["'(, ])/(?=(?:assets|favicon|apple-touch-icon|icon-512)[/.])''', prefixo, pag)


import temas  # noqa: E402

# Google Tag Manager: um container por domínio (cada um tem sua conta de anúncios).
# Deixe vazio enquanto o gestor de tráfego não mandar o ID; a página sai sem GTM.
GTM = {
    'dorivaldo': '',              # drdorivaldojunior.com.br
    'geovana': 'GTM-NDTJKCCT',    # drageovananunes.com.br
    'clinica': '',                # clinicaequilibriomovimento.com.br
}


def com_gtm(pag, pasta):
    """Coloca o snippet oficial do GTM no início do <head> e o <noscript> logo após o <body>."""
    gid = GTM.get(pasta)
    if not gid:
        return pag
    head = ("<head>\n  <!-- Google Tag Manager -->\n"
            "  <script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
            "var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;"
            "j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);"
            f"}})(window,document,'script','dataLayer','{gid}');</script>\n  <!-- End Google Tag Manager -->")
    body = ("<body>\n  <!-- Google Tag Manager (noscript) -->\n"
            f'  <noscript><iframe src="https://www.googletagmanager.com/ns.html?id={gid}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>\n'
            "  <!-- End Google Tag Manager (noscript) -->")
    return pag.replace('<head>', head, 1).replace('<body>', body, 1)

# CSS de cada profissional: a base (assets/style.css) com a paleta pessoal aplicada.
# Edite sempre a base; os arquivos assets/<pessoa>/style.css são gerados.
base_css = open(os.path.join(RAIZ, 'assets', 'style.css'), encoding='utf8').read()
for d, mapa in ((DORIVALDO, temas.DORIVALDO), (GEOVANA, temas.GEOVANA)):
    destino = os.path.join(RAIZ, d['assets'].strip('/').replace('/', os.sep), 'style.css')
    open(destino, 'w', encoding='utf8').write('/* GERADO por _build/build.py a partir de assets/style.css. Não edite. */\n' + temas.tematizar(base_css, mapa))

# Cada página fica na sua pasta; o vercel.json liga cada domínio à pasta certa.
for pasta, d, mapa in (('dorivaldo', DORIVALDO, temas.DORIVALDO), ('geovana', GEOVANA, temas.GEOVANA)):
    os.makedirs(os.path.join(RAIZ, pasta), exist_ok=True)
    open(os.path.join(RAIZ, pasta, 'index.html'), 'w', encoding='utf8').write(com_gtm(relativo(temas.tematizar(pagina(d), mapa), '../'), pasta))
    # Página de links da bio (abre em /links e /bio no domínio da pessoa)
    os.makedirs(os.path.join(RAIZ, pasta, 'links'), exist_ok=True)
    open(os.path.join(RAIZ, pasta, 'links', 'index.html'), 'w', encoding='utf8').write(com_gtm(relativo(temas.tematizar(links.pagina_links(d, globals()), mapa), '../../'), pasta))
# Página da clínica: CSS base, sem paleta pessoal.
os.makedirs(os.path.join(RAIZ, 'clinica'), exist_ok=True)
open(os.path.join(RAIZ, 'clinica', 'index.html'), 'w', encoding='utf8').write(com_gtm(relativo(clinica.pagina_clinica(CLINICA, globals()), '../'), 'clinica'))
print('ok')
