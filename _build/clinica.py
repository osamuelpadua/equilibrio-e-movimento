# Página geral da Clínica Equilíbrio & Movimento: especialidades, equipe,
# como agendar, dúvidas e contato. Usa o CSS base (paleta original marsala e
# dourado), sem tema pessoal, mais os componentes próprios desta página (prefixo cl-).
# Chamada pelo build.py, que passa os seus globais (ícones, endereço, script).
import json
from urllib.parse import quote

# Ícones das especialidades, na mesma ordem de CLINICA['especialidades'].
_I = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{}</svg>'
ICONES = [_I.format(p) for p in (
    '<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>',
    '<circle cx="12" cy="12" r="10"/><path d="M8 14s1.5 2 4 2 4-2 4-2"/><path d="M9 9h.01"/><path d="M15 9h.01"/>',
    '<path d="M11 2v2"/><path d="M5 2v2"/><path d="M5 3H4a2 2 0 0 0-2 2v4a6 6 0 0 0 12 0V5a2 2 0 0 0-2-2h-1"/><path d="M8 15a6 6 0 0 0 12 0v-3"/><circle cx="20" cy="10" r="2"/>',
    '<path d="M2 10v3"/><path d="M6 6v11"/><path d="M10 3v18"/><path d="M14 8v7"/><path d="M18 5v13"/><path d="M22 10v3"/>',
    '<path d="M12 20.94c1.5 0 2.75 1.06 4 1.06 3 0 6-8 6-12.22A4.91 4.91 0 0 0 17 5c-2.22 0-4 1.44-5 2-1-.56-2.78-2-5-2a4.9 4.9 0 0 0-5 4.78C2 14 5 22 8 22c1.25 0 2.5-1.06 4-1.06Z"/><path d="M10 2c1 .5 2 2 2 5"/>',
    '<path d="M9.94 15.5A2 2 0 0 0 8.5 14.06l-6.14-1.58a.5.5 0 0 1 0-.96L8.5 9.94A2 2 0 0 0 9.94 8.5l1.58-6.14a.5.5 0 0 1 .96 0l1.58 6.14a2 2 0 0 0 1.44 1.44l6.14 1.58a.5.5 0 0 1 0 .96l-6.14 1.58a2 2 0 0 0-1.44 1.44l-1.58 6.14a.5.5 0 0 1-.96 0z"/>',
)]
I_WPP = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.080c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.69.63.71.23 1.36.19 1.870.12.57-.09 1.76-.72 2.01-1.41.25-.69.25-1.29.17-1.41-.07-.12-.27-.2-.57-.35M12.05 21.5h-.01a9.4 9.4 0 0 1-4.8-1.31l-.34-.2-3.56.93.95-3.47-.22-.36A9.4 9.4 0 0 1 2.63 12C2.64 6.8 6.86 2.6 12.05 2.6c2.52 0 4.88.98 6.66 2.76A9.35 9.35 0 0 1 21.46 12c0 5.2-4.22 9.5-9.41 9.5m8.02-17.48A11.270 11.270 0 0 0 12.05.7C5.8.7.71 5.78.7 12.04c0 2 .52 3.95 1.52 5.67L.6 23.4l5.82-1.53a11.3 11.3 0 0 0 5.42 1.38h.01c6.25 0 11.34-5.08 11.34-11.34 0-3.03-1.18-5.88-3.32-8.020"/></svg>'
I_SETA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
I_PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg>'
I_RELOGIO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>'
I_GRADE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>'

CSS = '''
    html { scroll-padding-top: 92px; }
    .cl-wrap { max-width: 1200px; margin: 0 auto; padding: 0 40px; }
    .cl-eyebrow { display: inline-flex; align-items: center; gap: 10px; font-size: 12px; font-weight: 700; letter-spacing: .18em; text-transform: uppercase; color: var(--cobre-texto); }
    .cl-eyebrow::before { content: ""; width: 26px; height: 1.5px; background: currentColor; }
    .cl-eyebrow--claro { color: var(--cobre-claro); }
    .cl-h2 { font-family: var(--font-display); font-size: clamp(30px, 3.4vw, 44px); font-weight: 600; line-height: 1.15; color: var(--marinho); margin-top: 14px; }
    .cl-h2 em { font-style: italic; color: var(--cobre-texto); }
    .cl-lead { margin-top: 16px; font-size: 17px; line-height: 1.7; color: var(--texto); }
    .cl-head { max-width: 640px; margin: 0 auto 52px; text-align: center; }
    .cl-head .cl-eyebrow::after { content: ""; width: 26px; height: 1.5px; background: currentColor; }

    /* botões */
    .cl-btn { display: inline-flex; align-items: center; justify-content: center; gap: 10px; min-height: 54px; padding: 0 28px; border-radius: 999px;
      font-family: 'Montserrat', Arial, sans-serif; font-size: 13px; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; text-decoration: none; white-space: nowrap;
      color: var(--marinho-3); background: linear-gradient(135deg, #E6CC85 0%, #D4B05A 55%, #BE9A45 100%);
      box-shadow: 0 10px 24px -10px rgba(154, 123, 34, .7), inset 0 1px 0 rgba(255, 255, 255, .45); transition: transform .25s var(--ease-out), box-shadow .25s; }
    .cl-btn:hover { transform: translateY(-2px); box-shadow: 0 16px 30px -12px rgba(154, 123, 34, .8), inset 0 1px 0 rgba(255, 255, 255, .45); }
    .cl-btn svg { width: 19px; height: 19px; flex: none; }
    .cl-btn--escuro { color: var(--areia); background: var(--marinho); box-shadow: 0 10px 24px -12px rgba(58, 6, 24, .6); }
    .cl-btn--escuro:hover { background: var(--marinho-2); box-shadow: 0 16px 30px -14px rgba(58, 6, 24, .7); }
    .cl-btn--linha { color: var(--marinho); background: transparent; box-shadow: inset 0 0 0 1.5px rgba(58, 6, 24, .25); }
    .cl-btn--linha:hover { box-shadow: inset 0 0 0 1.5px var(--marinho); }
    .cl-btn--sm { min-height: 44px; padding: 0 20px; font-size: 12px; }
    .cl-btn:focus-visible, .cl-link:focus-visible, .cl-nav a:focus-visible, .cl-tile:focus-visible { outline: 2px solid var(--cobre); outline-offset: 3px; }

    /* cabeçalho fixo */
    .cl-header { position: sticky; top: 0; z-index: 50; background: rgba(251, 246, 239, .88); -webkit-backdrop-filter: blur(14px) saturate(140%); backdrop-filter: blur(14px) saturate(140%);
      border-bottom: 1px solid rgba(58, 6, 24, .08); }
    .cl-header .cl-wrap { display: flex; align-items: center; justify-content: space-between; gap: 24px; height: 80px; }
    .cl-logo { line-height: 0; flex: none; }
    .cl-logo img { height: 50px; width: auto; }
    .cl-nav { display: flex; gap: 32px; }
    .cl-nav a { font-size: 14px; font-weight: 600; color: var(--marinho); text-decoration: none; opacity: .8; transition: opacity .2s; }
    .cl-nav a:hover { opacity: 1; }

    /* hero */
    .cl-hero { position: relative; overflow: hidden; background: radial-gradient(90% 80% at 100% 0%, #F1E3CF 0%, rgba(241, 227, 207, 0) 60%), var(--areia); }
    .cl-hero::after { content: ""; position: absolute; right: -180px; bottom: -220px; width: 560px; height: 560px; border-radius: 50%; background: radial-gradient(circle, rgba(212, 176, 90, .22), rgba(212, 176, 90, 0) 70%); pointer-events: none; }
    .cl-hero .cl-wrap { position: relative; z-index: 1; display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, .9fr); align-items: center; gap: 64px; padding-top: 72px; padding-bottom: 96px; }
    .cl-hero h1 { margin-top: 22px; font-family: var(--font-display); font-size: clamp(40px, 5vw, 64px); font-weight: 600; line-height: 1.06; letter-spacing: -.01em; color: var(--marinho); }
    .cl-hero h1 em { display: block; font-style: italic; color: var(--cobre-texto); }
    .cl-hero .cl-lead { max-width: 520px; font-size: 18px; }
    .cl-acoes { display: flex; flex-wrap: wrap; gap: 14px; margin-top: 34px; }
    .cl-fatos { list-style: none; display: flex; flex-wrap: wrap; gap: 14px 28px; margin-top: 40px; padding-top: 28px; border-top: 1px solid rgba(58, 6, 24, .1); }
    .cl-fatos li { display: flex; align-items: center; gap: 10px; font-size: 14px; font-weight: 500; color: var(--texto); }
    .cl-fatos svg { width: 20px; height: 20px; flex: none; color: var(--cobre-texto); }
    .cl-painel { position: relative; padding: 30px; border-radius: 28px; background: #FFFFFF; box-shadow: 0 30px 70px -30px rgba(58, 6, 24, .35), 0 0 0 1px rgba(58, 6, 24, .05); }
    .cl-painel-titulo { display: flex; align-items: center; justify-content: space-between; margin-bottom: 18px; font-size: 12px; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; color: var(--cinza); }
    .cl-tiles { list-style: none; display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
    .cl-tile { display: flex; align-items: center; gap: 12px; min-height: 64px; padding: 12px 14px; border-radius: 16px; text-decoration: none; color: var(--marinho);
      font-size: 14px; font-weight: 600; line-height: 1.25; background: var(--areia); transition: background .2s, transform .2s var(--ease-out); }
    .cl-tile:hover { background: #F3E7D6; transform: translateY(-2px); }
    .cl-ico { display: grid; place-items: center; flex: none; width: 40px; height: 40px; border-radius: 12px; color: var(--marinho-2); background: #FFFFFF; box-shadow: 0 0 0 1px rgba(154, 123, 34, .2); }
    .cl-ico svg { width: 21px; height: 21px; }
    .cl-painel-rodape { display: flex; align-items: center; gap: 14px; margin-top: 18px; padding: 16px 18px; border-radius: 16px; background: var(--grad-profundidade); color: var(--areia); }
    .cl-painel-rodape p { flex: 1; font-size: 13.5px; line-height: 1.5; }
    .cl-painel-rodape strong { display: block; font-family: var(--font-display); font-size: 17px; font-weight: 600; color: #FFFFFF; }
    .cl-painel-rodape a { display: grid; place-items: center; flex: none; width: 46px; height: 46px; border-radius: 50%; color: var(--marinho-3); background: var(--cobre); }
    .cl-painel-rodape a svg { width: 22px; height: 22px; }

    /* especialidades */
    .cl-esp { padding: 112px 0; background: var(--grad-profundidade); }
    .cl-esp .cl-h2 { color: #FFFFFF; }
    .cl-esp .cl-h2 em { color: var(--cobre-claro); }
    .cl-esp .cl-lead { color: rgba(251, 246, 239, .78); }
    .cl-esp-grid { list-style: none; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; }
    .cl-esp-card { display: flex; flex-direction: column; padding: 30px 28px 26px; border-radius: 22px; background: rgba(251, 246, 239, .05); border: 1px solid rgba(251, 246, 239, .1); transition: background .25s, border-color .25s; }
    .cl-esp-card:hover { background: rgba(251, 246, 239, .08); border-color: rgba(227, 203, 134, .3); }
    .cl-esp-card .cl-ico { width: 52px; height: 52px; border-radius: 16px; color: var(--cobre-claro); background: rgba(212, 176, 90, .1); box-shadow: inset 0 0 0 1px rgba(212, 176, 90, .28); }
    .cl-esp-card .cl-ico svg { width: 25px; height: 25px; }
    .cl-esp-card h3 { margin-top: 22px; font-family: var(--font-display); font-size: 23px; font-weight: 600; color: #FFFFFF; }
    .cl-esp-card p { margin-top: 10px; font-size: 15px; line-height: 1.65; color: rgba(251, 246, 239, .78); }
    .cl-pros { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 18px; }
    .cl-pros a { display: inline-flex; align-items: center; gap: 8px; padding: 5px 12px 5px 5px; border-radius: 999px; font-size: 12.5px; font-weight: 600; color: var(--areia); text-decoration: none; background: rgba(251, 246, 239, .08); transition: background .2s; }
    .cl-pros a:hover { background: rgba(251, 246, 239, .16); }
    .cl-pros img { width: 26px; height: 26px; border-radius: 50%; object-fit: cover; object-position: top; }
    .cl-link { display: inline-flex; align-items: center; gap: 8px; margin-top: auto; padding-top: 22px; font-size: 13px; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; color: var(--cobre-claro); text-decoration: none; }
    .cl-link svg { width: 16px; height: 16px; transition: transform .25s var(--ease-out); }
    .cl-link:hover svg { transform: translateX(4px); }

    /* equipe */
    .cl-equipe { padding: 112px 0; background: var(--areia); }
    .cl-eq-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px; max-width: 980px; margin: 0 auto; }
    .cl-eq-card--pendente { grid-column: 1 / -1; }
    .cl-eq-card { display: flex; align-items: center; gap: 18px; padding: 18px; border-radius: 22px; text-decoration: none; color: inherit; background: #FFFFFF;
      box-shadow: 0 18px 40px -28px rgba(58, 6, 24, .35), 0 0 0 1px rgba(58, 6, 24, .05); transition: transform .25s var(--ease-out), box-shadow .25s; }
    a.cl-eq-card:hover { transform: translateY(-3px); box-shadow: 0 24px 50px -28px rgba(58, 6, 24, .45), 0 0 0 1px rgba(58, 6, 24, .06); }
    .cl-eq-card img { width: 112px; height: 112px; flex: none; border-radius: 18px; object-fit: cover; object-position: top; }
    .cl-eq-txt { display: grid; gap: 4px; min-width: 0; }
    .cl-eq-txt strong { font-family: var(--font-display); font-size: 20px; font-weight: 600; color: var(--marinho); }
    .cl-eq-txt small { font-size: 11px; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: var(--cobre-texto); }
    .cl-eq-txt > span { font-size: 14px; line-height: 1.5; color: var(--texto); }
    .cl-eq-txt em { margin-top: 4px; font-style: normal; font-size: 12.5px; font-weight: 700; letter-spacing: .06em; color: var(--marinho-2); }
    .cl-eq-card--pendente { background: transparent; box-shadow: none; border: 1.5px dashed rgba(154, 123, 34, .4); }
    .cl-eq-card--pendente .cl-ico { width: 96px; height: 96px; border-radius: 18px; color: var(--cobre-texto); background: rgba(212, 176, 90, .1); box-shadow: none; }
    .cl-eq-card--pendente .cl-ico svg { width: 34px; height: 34px; }

    /* CTA final */
    .cl-cta { margin-top: 72px; }
    .cl-cta-box { display: flex; align-items: center; justify-content: space-between; gap: 32px; padding: 52px 56px; border-radius: 32px; background: var(--grad-brasa); color: var(--areia); }
    .cl-cta-box h2 { font-family: var(--font-display); font-size: clamp(28px, 3vw, 38px); font-weight: 600; line-height: 1.15; color: #FFFFFF; }
    .cl-cta-box p { margin-top: 10px; font-size: 16px; line-height: 1.6; color: rgba(251, 246, 239, .82); max-width: 520px; }
    .contact-brand .contact-logo { height: 52px; width: auto; }

    @media (max-width: 1080px) {
      .cl-nav { display: none; }
      .cl-hero .cl-wrap { grid-template-columns: 1fr; gap: 48px; padding-top: 56px; }
      .cl-hero .cl-lead { max-width: 640px; }
      .cl-painel { max-width: 640px; }
      .cl-esp-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }
    @media (max-width: 680px) {
      html { scroll-padding-top: 76px; }
      .cl-wrap { padding: 0 20px; }
      .cl-header .cl-wrap { height: 68px; }
      .cl-logo img { height: 40px; }
      .cl-header .cl-btn--sm { min-height: 42px; padding: 0 16px; }
      .cl-hero .cl-wrap { gap: 36px; padding-top: 40px; padding-bottom: 64px; }
      .cl-hero h1 { font-size: clamp(36px, 10.5vw, 44px); }
      .cl-eyebrow { font-size: 11px; letter-spacing: .14em; }
      .cl-eyebrow::before { width: 18px; }
      .cl-hero .cl-lead { font-size: 16.5px; }
      .cl-acoes { flex-direction: column; }
      .cl-acoes .cl-btn { width: 100%; }
      .cl-fatos { flex-direction: column; gap: 12px; margin-top: 32px; padding-top: 24px; }
      .cl-painel { padding: 18px; border-radius: 22px; }
      .cl-tiles { gap: 8px; }
      .cl-tile { flex-direction: column; align-items: flex-start; gap: 10px; min-height: 0; padding: 14px; font-size: 13.5px; }
      .cl-esp, .cl-equipe { padding: 72px 0; }
      .cl-head { margin-bottom: 36px; }
      .cl-esp-grid, .cl-eq-grid { grid-template-columns: 1fr; gap: 14px; }
      .cl-esp-card { padding: 24px 22px 22px; }
      .cl-eq-card { padding: 14px; gap: 14px; }
      .cl-eq-card img, .cl-eq-card--pendente .cl-ico { width: 80px; height: 80px; }
      .cl-cta { margin-top: 48px; }
      .cl-cta-box { flex-direction: column; align-items: stretch; text-align: center; padding: 40px 24px; border-radius: 24px; }
      .cl-cta-box .cl-btn { width: 100%; }
    }
'''


def pagina_clinica(c, g):
    CARD_ICONS, FAQ_ICON, ICON_PIN, ICON_TEL, WPP_SVG = g['CARD_ICONS'], g['FAQ_ICON'], g['ICON_PIN'], g['ICON_TEL'], g['WPP_SVG']
    CEP, GEO, ENDERECO, MAPA_EMBED, MODAL_E_SCRIPT = g['CEP'], g['GEO'], g['ENDERECO'], g['MAPA_EMBED'], g['MODAL_E_SCRIPT']

    def wa_msg(m):
        return f"https://wa.me/{c['whats']}?text={quote(m)}"
    wa = wa_msg(c['msg'])

    def btn(txt, mod='', icone=I_WPP, href=None, externo=True):
        alvo = ' target="_blank" rel="noopener"' if externo else ''
        return f'<a href="{href or wa}" class="cl-btn{mod}"{alvo}>{icone}<span>{txt}</span></a>'

    fotos = {u: foto for _, _, _, foto, u in c['equipe']}
    tiles, cards = [], []
    for k, (t, p, links) in enumerate(c['especialidades']):
        tiles.append(f'          <li><a class="cl-tile" href="#esp-{k + 1}"><span class="cl-ico">{ICONES[k]}</span>{t}</a></li>')
        pros = ''.join(f'<a href="{u}"><img src="{fotos.get(u, "")}" alt="" width="26" height="26" loading="lazy">{n}</a>' for n, u in links)
        pros = f'<div class="cl-pros">{pros}</div>' if pros else ''
        agendar = wa_msg(f'Olá! Vim pelo site da clínica e gostaria de agendar: {t}.')
        cards.append(f'''        <li class="cl-esp-card" id="esp-{k + 1}">
          <span class="cl-ico">{ICONES[k]}</span>
          <h3>{t}</h3>
          <p>{p}</p>
          {pros}
          <a class="cl-link" href="{agendar}" target="_blank" rel="noopener">Agendar {t.lower()} {I_SETA}</a>
        </li>''')
    equipe = '\n'.join(f'''        <a class="cl-eq-card" href="{u}">
          <img src="{foto}" loading="lazy" decoding="async" width="192" height="192" alt="{n}">
          <span class="cl-eq-txt"><strong>{n}</strong><small>{reg}</small><span>{area}</span><em>Ver página completa &rsaquo;</em></span>
        </a>''' for n, reg, area, foto, u in c['equipe'])
    equipe += f'''
        <div class="cl-eq-card cl-eq-card--pendente">
          <span class="cl-ico">{I_GRADE}</span>
          <span class="cl-eq-txt"><strong>Toda a equipe</strong><span>{c['equipe_pendente']}</span></span>
        </div>'''
    passos = '\n'.join(f'''        <div class="card">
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
  <meta name="theme-color" content="#FBF6EF">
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
  <style>{CSS}  </style>
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo</a>

  <header class="cl-header">
    <div class="cl-wrap">
      <a class="cl-logo" href="#" aria-label="Clínica Equilíbrio &amp; Movimento, início">
        <img src="/assets/img/logo-horizontal-fundo-claro.svg" alt="Clínica Equilíbrio &amp; Movimento" width="1021" height="272">
      </a>
      <nav class="cl-nav" aria-label="Seções">
        <a href="#especialidades">Especialidades</a>
        <a href="#equipe">Equipe</a>
        <a href="#como-funciona">Como agendar</a>
        <a href="#contato">Contato</a>
      </nav>
      {btn('Agendar', ' cl-btn--escuro cl-btn--sm')}
    </div>
  </header>

  <main id="conteudo">
  <!-- ======================== HERO ======================== -->
  <section class="cl-hero" aria-labelledby="cl-titulo">
    <div class="cl-wrap">
      <div>
        <span class="cl-eyebrow"><span>{c['kicker']}</span></span>
        <h1 id="cl-titulo">{c['h1'][0]} {c['h1'][1]} <em>{c['h1'][2]}</em></h1>
        <p class="cl-lead">{c['subtext']}</p>
        <div class="cl-acoes">
          {btn('Agendar pelo WhatsApp')}
          {btn('Ver especialidades', ' cl-btn--linha', icone=I_SETA, href='#especialidades', externo=False)}
        </div>
        <ul class="cl-fatos">
          <li>{I_PIN}Rua Margarida, 30 · Chavantes-SP</li>
          <li>{I_RELOGIO}Seg. a sex., das 8h às 18h</li>
        </ul>
      </div>

      <div class="cl-painel">
        <p class="cl-painel-titulo">Especialidades <span>{len(c['especialidades']):02d}</span></p>
        <ul class="cl-tiles">
{chr(10).join(tiles)}
        </ul>
        <div class="cl-painel-rodape">
          <p><strong>Não sabe com quem marcar?</strong>Conte o que sente e a recepção indica o profissional.</p>
          <a href="{wa}" target="_blank" rel="noopener" aria-label="Falar com a recepção pelo WhatsApp">{I_WPP}</a>
        </div>
      </div>
    </div>
  </section>

  <!-- ======================== ESPECIALIDADES ======================== -->
  <section class="cl-esp" id="especialidades">
    <div class="cl-wrap">
      <div class="cl-head">
        <span class="cl-eyebrow cl-eyebrow--claro">Especialidades</span>
        <h2 class="cl-h2">Tudo o que a clínica <em>atende</em></h2>
        <p class="cl-lead">Profissionais de diferentes áreas da saúde no mesmo endereço, em Chavantes.</p>
      </div>
      <ul class="cl-esp-grid">
{chr(10).join(cards)}
      </ul>
    </div>
  </section>

  <!-- ======================== EQUIPE ======================== -->
  <section class="cl-equipe" id="equipe">
    <div class="cl-wrap">
      <div class="cl-head">
        <span class="cl-eyebrow">Equipe</span>
        <h2 class="cl-h2">Quem cuida <em>de você</em></h2>
      </div>
      <div class="cl-eq-grid">
{equipe}
      </div>
    </div>
  </section>

  <!-- ======================== COMO FUNCIONA ======================== -->
  <section class="treatment-block" id="como-funciona">
    <div class="treatment-inner">
      <div class="treatment-header">
        <span class="tagline">Como agendar</span>
        <h2 class="treatment-title">Simples, em três passos</h2>
      </div>
      <div class="cards-grid">
{passos}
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
    </div>
    <div class="cl-wrap cl-cta">
      <div class="cl-cta-box">
        <div>
          <h2>Agende sua consulta</h2>
          <p>Fale com a recepção pelo WhatsApp e encontre o horário e o profissional certos para você.</p>
        </div>
        {btn('Agendar pelo WhatsApp')}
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

{g['questionario'](c).replace('O tratamento é presencial', 'O atendimento é presencial')}
{MODAL_E_SCRIPT}</body>
</html>
'''
