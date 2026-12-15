# Página geral da Clínica Equilíbrio & Movimento: especialidades, equipe,
# como agendar, dúvidas e contato. Usa o CSS base (paleta original marsala e
# dourado), sem tema pessoal. Chamada pelo build.py, que passa os seus globais
# (ícones, endereço, script compartilhado).
import json
from urllib.parse import quote


def pagina_clinica(c, g):
    CARD_ICONS, FAQ_ICON, ICON_PIN, ICON_TEL, WPP_SVG = g['CARD_ICONS'], g['FAQ_ICON'], g['ICON_PIN'], g['ICON_TEL'], g['WPP_SVG']
    CEP, GEO, ENDERECO, MAPA_EMBED, MODAL_E_SCRIPT = g['CEP'], g['GEO'], g['ENDERECO'], g['MAPA_EMBED'], g['MODAL_E_SCRIPT']

    def wa_msg(m):
        return f"https://wa.me/{c['whats']}?text={quote(m)}"
    wa = wa_msg(c['msg'])

    def btn(txt='Agendar consulta', extra=''):
        return f'<a href="{wa}" class="btn-cta{extra}" target="_blank" rel="noopener">{txt}</a>'

    h1 = ' '.join(f'<span class="h1-l{" gradient-text" if k == len(c["h1"]) - 1 else ""}">{l}</span>' for k, l in enumerate(c['h1']))
    chips = '\n'.join(f'          <li><a href="#especialidades">{t}</a></li>' for t, _, _ in c['especialidades'])
    esp = []
    for k, (t, p, links) in enumerate(c['especialidades']):
        pro = ''.join(f'<a class="esp-perfil" href="{u}">Conheça {n} &rsaquo;</a>' for n, u in links)
        agendar = wa_msg(f'Olá! Vim pelo site da clínica e gostaria de agendar: {t}.')
        esp.append(f'''        <li class="recurso">
          <span class="recurso-num">{k + 1:02d}</span>
          <h3>{t}</h3>
          <p>{p}</p>
          <div class="esp-acoes">{pro}<a class="esp-agendar" href="{agendar}" target="_blank" rel="noopener">Agendar {t.lower()} &rsaquo;</a></div>
        </li>''')
    equipe = '\n'.join(f'''        <a class="eq-card" href="{u}">
          <img src="{foto}" loading="lazy" decoding="async" width="400" height="400" alt="{n}">
          <span class="eq-info"><strong>{n}</strong><small>{reg}</small><span>{area}</span><em>Ver página &rsaquo;</em></span>
        </a>''' for n, reg, area, foto, u in c['equipe'])
    cards = '\n'.join(f'''        <div class="card">
          <div class="card-icon">{CARD_ICONS[k]}</div>
          <h3>{t}</h3>
          <p>{p}</p>
        </div>''' for k, (t, p) in enumerate(c['etapas']))
    faqs = '\n'.join(f'''        <article class="faq-item{' is-open' if k == 0 else ''}">
          <button class="faq-question" type="button" aria-expanded="{'true' if k == 0 else 'false'}">
            <span>{q}</span>
            {FAQ_ICON}
          </button>
          <div class="faq-answer">
            <div class="faq-answer-inner">
              <p>{r}</p>
            </div>
          </div>
        </article>''' for k, (q, r) in enumerate(c['faq']))
    ld = {"@context": "https://schema.org", "@type": "MedicalClinic", "name": "Clínica Equilíbrio & Movimento", "url": c['url'],
          "description": c['description'],
          "availableService": [{"@type": "MedicalTherapy", "name": t} for t, _, _ in c['especialidades']],
          "address": {"@type": "PostalAddress", "streetAddress": "Rua Margarida, 30 – Jardim das Paineiras", "addressLocality": "Chavantes",
                      "addressRegion": "SP", "postalCode": CEP, "addressCountry": "BR"},
          "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]}}
    maps = 'https://www.google.com/maps/search/?api=1&query=' + quote('Clínica Equilíbrio e Movimento, R. Margarida, 30, Chavantes - SP')
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{c['title']}</title>
  <meta name="description" content="{c['description']}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <link rel="canonical" href="{c['url']}">
  <meta name="theme-color" content="#3A0618">
  <meta name="format-detection" content="telephone=no">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Clínica Equilíbrio &amp; Movimento">
  <meta property="og:title" content="{c['title']}">
  <meta property="og:description" content="{c['description']}">
  <meta property="og:url" content="{c['url']}">
  <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
  </script>
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500;1,600&display=swap">
  <link rel="stylesheet" href="/assets/style.css">
  <style>
    .logo-clinica {{ display: inline-block; line-height: 0; }}
    .logo-clinica img {{ height: 72px; width: auto; }}
    @media (max-width: 820px) {{ .logo-clinica img {{ height: 58px; }} }}
    .ch {{ position: relative; overflow: hidden; background: radial-gradient(120% 90% at 85% 10%, #F4E9DA 0%, #FBF6EF 55%, #FBF6EF 100%); color: #3A0618; border-bottom: 1px solid rgba(138, 106, 28, .18); }}
    .ch-simbolo {{ position: absolute; right: -60px; top: 50%; transform: translateY(-46%); width: min(520px, 42vw); height: auto; opacity: .07; pointer-events: none; }}
    .ch-inner {{ position: relative; max-width: 1200px; margin: 0 auto; padding: 28px 48px 96px; }}
    .ch-topo {{ display: flex; align-items: center; justify-content: space-between; gap: 20px; }}
    .ch-topo-link {{ font-size: 13px; font-weight: 600; letter-spacing: .06em; color: #8A6A1C; text-decoration: none; }}
    .ch-conteudo {{ max-width: 780px; margin: 84px auto 0; text-align: center; }}
    .ch-kicker {{ display: inline-block; font-size: 12px; font-weight: 700; letter-spacing: .2em; text-transform: uppercase; color: #8A6A1C; }}
    .ch h1 {{ margin-top: 20px; font-family: 'Playfair Display', Georgia, serif; font-size: clamp(38px, 5.4vw, 64px); font-weight: 600; line-height: 1.1; color: #3A0618; }}
    .ch h1 em {{ font-style: italic; color: #9A7B22; }}
    .ch-sub {{ max-width: 620px; margin: 22px auto 0; font-size: 18px; line-height: 1.7; color: #5A3A3F; }}
    .ch-acoes {{ display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 14px 28px; margin-top: 34px; }}
    .ch-sec {{ font-size: 14px; font-weight: 600; letter-spacing: .06em; color: #6E0B2F; text-decoration: none; border-bottom: 1px solid rgba(110, 11, 47, .35); padding-bottom: 3px; }}
    .ch-sec:hover {{ border-color: #6E0B2F; }}
    .ch-chips {{ list-style: none; display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; margin-top: 48px; }}
    .ch-chips a {{ display: inline-block; padding: 9px 18px; border-radius: 999px; font-size: 13px; font-weight: 600; color: #3A0618; text-decoration: none; background: #FFFFFF; border: 1px solid rgba(138, 106, 28, .25); transition: background .2s, color .2s; }}
    .ch-chips a:hover {{ background: #3A0618; color: #FBF6EF; }}
    @media (max-width: 820px) {{
      .ch-inner {{ padding: 20px 22px 64px; }}
      .ch-topo-link {{ display: none; }}
      .ch-conteudo {{ margin-top: 48px; }}
      .ch-sub {{ font-size: 16px; }}
      .ch-simbolo {{ width: 300px; right: -90px; top: 30%; }}
    }}
    .esp-acoes {{ display: flex; flex-wrap: wrap; gap: 8px 18px; margin-top: 18px; }}
    .esp-acoes a {{ font-size: 13px; font-weight: 600; letter-spacing: .04em; text-decoration: none; color: #E3CB86; border-bottom: 1px solid rgba(227, 203, 134, .35); padding-bottom: 2px; }}
    .esp-acoes a:hover {{ color: #FFFFFF; border-color: #FFFFFF; }}
    .equipe-block {{ padding: 96px 0; background: #FBF6EF; }}
    .equipe-inner {{ max-width: 1100px; margin: 0 auto; padding: 0 48px; text-align: center; }}
    .equipe-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 340px)); justify-content: center; gap: 24px; margin-top: 40px; }}
    .eq-card {{ display: flex; flex-direction: column; text-align: left; text-decoration: none; color: inherit; border-radius: 18px; overflow: hidden; background: #FFFFFF; box-shadow: 0 18px 40px -24px rgba(58, 6, 24, .35); transition: transform .3s; }}
    .eq-card:hover {{ transform: translateY(-4px); }}
    .eq-card img {{ width: 100%; height: 300px; object-fit: cover; object-position: top; }}
    .eq-info {{ display: grid; gap: 6px; padding: 22px 24px 26px; }}
    .eq-info strong {{ font-family: 'Playfair Display', Georgia, serif; font-size: 22px; color: #3A0618; }}
    .eq-info small {{ font-size: 11px; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: #8A6A1C; }}
    .eq-info em {{ font-style: normal; font-size: 13px; font-weight: 600; color: #6E0B2F; margin-top: 6px; }}
    .equipe-pendente {{ margin-top: 32px; font-size: 15px; line-height: 1.7; }}
    @media (max-width: 820px) {{ .equipe-block {{ padding: 64px 0; }} .equipe-inner {{ padding: 0 22px; }} }}
    .contact-brand .contact-logo {{ height: 52px; width: auto; }}
  </style>
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo</a>

  <div class="top-bar"></div>

  <main id="conteudo">
  <!-- ======================== HERO ======================== -->
  <section class="ch" aria-labelledby="ch-titulo">
    <img class="ch-simbolo" src="/assets/img/simbolo-maca-equilibrio-movimento.svg" alt="" aria-hidden="true" width="530" height="614">
    <div class="ch-inner">
      <header class="ch-topo">
        <a class="logo-clinica" href="#" aria-label="Clínica Equilíbrio &amp; Movimento">
          <img src="/assets/img/logo-horizontal-fundo-claro.svg" alt="Clínica Equilíbrio &amp; Movimento" width="1021" height="272">
        </a>
        <a class="ch-topo-link" href="#contato">Rua Margarida, 30 · Chavantes-SP</a>
      </header>

      <div class="ch-conteudo">
        <span class="ch-kicker">{c['kicker']}</span>
        <h1 id="ch-titulo">{c['h1'][0]} {c['h1'][1]} <em>{c['h1'][2]}</em></h1>
        <p class="ch-sub">{c['subtext']}</p>
        <div class="ch-acoes">
          {btn('Agende sua consulta')}
          <a class="ch-sec" href="#especialidades">Ver especialidades</a>
        </div>
        <ul class="ch-chips" aria-label="Especialidades">
{chips}
        </ul>
      </div>
    </div>
  </section>

  <!-- ======================== ESPECIALIDADES ======================== -->
  <section class="recursos-block" id="especialidades">
    <div class="recursos-inner">
      <div class="recursos-header">
        <span class="condition-tag">Especialidades</span>
        <h2 class="recursos-title">Tudo o que a clínica <em>atende</em></h2>
        <p class="recursos-intro">Profissionais de diferentes áreas da saúde no mesmo endereço, em Chavantes.</p>
      </div>
      <ul class="recursos-grid">
{chr(10).join(esp)}
      </ul>
    </div>
  </section>

  <!-- ======================== EQUIPE ======================== -->
  <section class="equipe-block" id="equipe">
    <div class="equipe-inner">
      <span class="tagline">Equipe</span>
      <h2 class="treatment-title">Quem cuida de você</h2>
      <div class="equipe-grid">
{equipe}
      </div>
      <p class="equipe-pendente">{c['equipe_pendente']}</p>
    </div>
  </section>

  <!-- ======================== COMO FUNCIONA ======================== -->
  <section class="treatment-block" id="como-funciona">
    <div class="treatment-inner">
      <div class="treatment-header">
        <span class="tagline">Como funciona</span>
        <h2 class="treatment-title">Agendar é simples</h2>
      </div>
      <div class="cards-grid">
{cards}
      </div>
      <div class="treatment-footer">
        {btn('Agendar consulta', ' btn-cta--center')}
      </div>
    </div>
  </section>

  <!-- ======================== FAQ ======================== -->
  <section class="faq-block" id="duvidas">
    <div class="faq-inner">
      <div class="faq-header">
        <span class="faq-tagline">Perguntas frequentes</span>
        <h2 class="faq-title">Ainda com dúvidas?</h2>
      </div>
      <div class="faq-list">
{faqs}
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
          <a href="{maps}" class="contact-card contact-card--featured" target="_blank" rel="noopener" aria-label="Abrir endereço no Google Maps">
            <span class="contact-card-icon" aria-hidden="true">{ICON_PIN}</span>
            <span class="contact-card-text">{ENDERECO}<br><small style="font-weight:500">Clínica Equilíbrio &amp; Movimento</small></span>
          </a>
          <a href="{wa}" class="contact-card" target="_blank" rel="noopener" aria-label="Agendar pelo WhatsApp">
            <span class="contact-card-icon" aria-hidden="true">{ICON_TEL}</span>
            <span class="contact-card-text">{c['tel']} · WhatsApp</span>
          </a>
        </div>
        <p class="contact-hours"><strong>{c['horario']}</strong></p>
        <div class="contact-brand">
          <img src="/assets/img/logo-horizontal-fundo-claro.svg" loading="lazy" decoding="async" width="360" height="96" alt="Clínica Equilíbrio &amp; Movimento" class="contact-logo">
        </div>
      </div>
      <div class="contact-map-wrap">
        <iframe class="contact-map" title="Mapa da Clínica Equilíbrio &amp; Movimento em Chavantes" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{MAPA_EMBED}"></iframe>
      </div>
    </div>
  </section>
  </main>

  <!-- ======================== RODAPÉ ======================== -->
  <footer class="site-footer">
    <div class="site-footer-grain"></div>
    <div class="site-footer-inner">
      <p class="site-footer-copy">© <span id="footer-year"></span> - Clínica Equilíbrio &amp; Movimento<span class="site-footer-sep"> · </span><span class="site-footer-reg">Todos os direitos reservados.</span></p>
      <a href="https://samuelpadua.com.br/" class="site-footer-credit" target="_blank" rel="noopener" aria-label="Design e Desenvolvimento por Samuel Pádua Web Designer">
        <span class="site-footer-credit-text">Design e Desenvolvimento:</span>
        <img src="/assets/img/logo-samuel.svg" loading="lazy" decoding="async" alt="Samuel Pádua Web Designer" class="site-footer-credit-logo" width="114" height="23">
      </a>
    </div>
  </footer>

  <a href="{wa}" class="whatsapp-float" target="_blank" rel="noopener" aria-label="Agendar pelo WhatsApp">
    <span class="wpp-badge">Agende sua consulta</span>
    {WPP_SVG}
  </a>

{MODAL_E_SCRIPT}</body>
</html>
'''
