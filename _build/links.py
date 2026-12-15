# Página de links (bio do Instagram) de cada fisioterapeuta.
# Fica em <pasta>/links/ e abre em /links e /bio no domínio da pessoa (ver vercel.json).
# As cores são as do CSS base; o build aplica a paleta pessoal com temas.tematizar.
from urllib.parse import quote

from clinica import I_WPP, I_PIN, I_SETA

_I = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{}</svg>'
I_SITE = _I.format('<circle cx="12" cy="12" r="10"/><path d="M2 12h20"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>')
I_IG = _I.format('<rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h.01"/>')
I_CLINICA = _I.format('<path d="M3 21h18"/><path d="M5 21V7l7-4 7 4v14"/><path d="M12 9v6"/><path d="M9 12h6"/>')
I_ESTRELA = _I.format('<path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/>')

CSS = '''
    body { min-height: 100vh; background: radial-gradient(120% 60% at 50% 0%, #5C0A28 0%, #3A0618 45%, #2A0411 100%); color: #FBF6EF; }
    .lk { max-width: 460px; margin: 0 auto; padding: 48px 20px 40px; display: flex; flex-direction: column; align-items: center; text-align: center; }
    .lk-foto { width: 112px; height: 112px; border-radius: 50%; object-fit: cover; object-position: top; box-shadow: 0 0 0 3px #2A0411, 0 0 0 5px #D4B05A, 0 18px 40px -12px rgba(0, 0, 0, .6); }
    .lk h1 { margin-top: 20px; font-family: var(--font-display); font-size: 28px; font-weight: 600; line-height: 1.2; color: #FFFFFF; }
    .lk-reg { margin-top: 8px; font-size: 11.5px; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; color: #E3CB86; }
    .lk-bio { max-width: 360px; font-size: 13px; line-height: 1.7; color: rgba(251, 246, 239, .7); }
    .lk-lista { list-style: none; width: 100%; display: grid; gap: 12px; margin-top: 32px; }
    .lk-btn { display: flex; align-items: center; gap: 14px; width: 100%; min-height: 62px; padding: 10px 18px 10px 12px; border-radius: 18px; text-align: left; text-decoration: none;
      color: #FBF6EF; background: rgba(251, 246, 239, .06); border: 1px solid rgba(251, 246, 239, .12); transition: background .2s, border-color .2s, transform .2s var(--ease-out); }
    .lk-btn:hover { background: rgba(251, 246, 239, .1); border-color: rgba(227, 203, 134, .35); transform: translateY(-2px); }
    .lk-btn:focus-visible { outline: 2px solid #D4B05A; outline-offset: 3px; }
    .lk-ico { display: grid; place-items: center; flex: none; width: 40px; height: 40px; border-radius: 12px; color: #E3CB86; background: rgba(212, 176, 90, .12); }
    .lk-ico svg { width: 21px; height: 21px; }
    .lk-txt { flex: 1; display: grid; gap: 2px; }
    .lk-txt strong { font-size: 15px; font-weight: 600; }
    .lk-txt small { font-size: 12.5px; color: rgba(251, 246, 239, .62); }
    .lk-seta { width: 18px; height: 18px; flex: none; opacity: .5; }
    .lk-btn--destaque { color: #2A0411; background: linear-gradient(135deg, #E6CC85 0%, #D4B05A 55%, #BE9A45 100%); border: 0; box-shadow: 0 14px 30px -14px rgba(212, 176, 90, .7); }
    .lk-btn--destaque:hover { background: linear-gradient(135deg, #E6CC85 0%, #D4B05A 55%, #BE9A45 100%); }
    .lk-btn--destaque .lk-ico { color: #2A0411; background: rgba(255, 255, 255, .35); }
    .lk-btn--destaque .lk-txt small { color: rgba(42, 4, 17, .72); }
    .lk-btn--destaque .lk-seta { opacity: .7; }
    .lk-rodape { margin-top: 40px; display: grid; gap: 14px; justify-items: center; font-size: 12.5px; line-height: 1.6; color: rgba(251, 246, 239, .55); }
    .lk-rodape img { height: 40px; width: auto; opacity: .9; }
    .lk-rodape a { color: inherit; }
'''


def pagina_links(d, g):
    wa = f"https://wa.me/{d['whats']}?text={quote(d['msg'])}"
    a = d['assets']
    url = d['url'].rstrip('/') + '/links'
    bio = d.get('links_bio', 'Fisioterapeuta na Clínica Equilíbrio &amp; Movimento, em Chavantes-SP.')
    geo = g['GEO']
    rota = f"https://www.google.com/maps/dir/?api=1&amp;destination={geo[0]},{geo[1]}"
    itens = [
        (wa, I_WPP, 'Agende sua consulta', 'Fale comigo pelo WhatsApp', ' lk-btn--destaque', True),
        (d['url'], I_SITE, 'Conheça o tratamento', 'Tratamento, depoimentos e dúvidas', '', False),
        (d['instagram_url'], I_IG, 'Siga no Instagram', d['instagram'], '', True),
        (d['maps'], I_ESTRELA, 'Deixe uma avaliação', 'Sua opinião faz a diferença', '', True),
        (rota, I_PIN, 'Onde me encontrar', 'Rua Margarida, 30 · Jardim das Paineiras · Chavantes-SP', '', True),
        ('https://clinicaequilibriomovimento.com.br/', I_CLINICA, 'Clínica Equilíbrio &amp; Movimento', 'Conheça todas as especialidades', '', False),
    ]
    lis = '\n'.join(f'''      <li><a class="lk-btn{mod}" href="{h}"{' target="_blank" rel="noopener"' if ext else ''}>
        <span class="lk-ico">{ico}</span><span class="lk-txt"><strong>{t}</strong><small>{s}</small></span>{I_SETA.replace('<svg ', '<svg class="lk-seta" ', 1)}
      </a></li>''' for h, ico, t, s, mod, ext in itens)
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{d['nome']} | Links</title>
  <meta name="description" content="Agende sua consulta com {d['nome']}, fisioterapeuta em Chavantes-SP. WhatsApp, localização, Instagram e site.">
  <meta name="robots" content="noindex, follow">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#3A0618">
  <meta property="og:title" content="{d['nome']} | Links">
  <meta property="og:description" content="Agende sua consulta, veja como chegar e conheça o tratamento.">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{d['url'].rstrip('/')}{a}og-image.jpg">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&family=Playfair+Display:wght@500;600&display=swap">
  <link rel="stylesheet" href="{a}style.css">
  <style>{CSS}  </style>
</head>
<body>
  <div class="top-bar"></div>
  <main class="lk">
    <img class="lk-foto" src="{a}{d['foto']}-perfil.webp" width="224" height="224" alt="{d['nome']}">
    <h1>{d['nome']}</h1>
    <p class="lk-reg">Clínica Equilíbrio &amp; Movimento</p>
    <ul class="lk-lista">
{lis}
    </ul>
    <footer class="lk-rodape">
      <img src="/assets/img/logo-horizontal-fundo-escuro.svg" width="1021" height="272" alt="Clínica Equilíbrio &amp; Movimento" loading="lazy">
      <p class="lk-bio">{bio}<br>{d['etiqueta']}</p>
    </footer>
  </main>
{g['questionario'](d)}
</body>
</html>
'''
