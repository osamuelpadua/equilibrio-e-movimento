# Equilíbrio & Movimento: landing pages

Landing pages do **Dr. Dorivaldo Júnior** (coluna e dor) e da **Dra. Geovana Nunes** (pescoço, ATM e ortopedia), fisioterapeutas da Clínica Equilíbrio & Movimento, em Chavantes/SP.

O site é estático. Segue a mesma estrutura e o mesmo CSS das LPs do Dr. Augusto e do Dr. Geovane (`assets/style.css` é o `style.css` delas recolorido para bordô/dourado, com Playfair Display + Montserrat). O deploy é feito pela Vercel.

As duas páginas são geradas por `_build/build.py` a partir de `_build/conteudo.py`. Para mudar um texto, edite `conteudo.py` e rode `python _build/build.py`.

| Página | Caminho | Domínio previsto |
|---|---|---|
| Dr. Dorivaldo Júnior | `/` (`index.html`) | `drdorivaldojr.com.br` |
| Dra. Geovana Nunes | `/geovana` (`geovana/index.html`) | a definir |

## Estrutura

```
index.html              LP do Dr. Dorivaldo
geovana/index.html      LP da Dra. Geovana
assets/style.css        CSS do modelo das LPs, na paleta da clínica
_build/                 gerador das páginas (build.py + conteudo.py)
assets/img/             logos, ícones, ilustrações compartilhadas
assets/dorivaldo/       fotos e og-image do Dorivaldo
assets/geovana/         fotos, ilustrações e og-image da Geovana
llms.txt, geovana/llms.txt, robots.txt, sitemap.xml, vercel.json
```

## Ajustes rápidos

- **WhatsApp:** número e mensagem ficam em `_build/conteudo.py` (`whats` e `msg`).
- **Pendências:** os trechos ainda não confirmados com o cliente estão marcados com `<span class="confirmar">[CONFIRMAR: …]</span>`. Para listar todos: `grep -rn "CONFIRMAR" --include=*.html .`
- **Cores e fontes:** ficam em `assets/style.css` (bordô, dourado e creme; Playfair Display + Montserrat).

## Quando o domínio da Geovana existir

1. Adicione o domínio ao projeto na Vercel.
2. Em `vercel.json`, inclua um rewrite por host, para o domínio dela abrir a pasta `geovana/`:

```json
"rewrites": [
  { "source": "/", "has": [{ "type": "host", "value": "DOMINIO-DA-GEOVANA" }], "destination": "/geovana" },
  { "source": "/:path((?!assets/|favicon|apple-touch-icon|icon-512).*)", "has": [{ "type": "host", "value": "DOMINIO-DA-GEOVANA" }], "destination": "/geovana/:path" }
]
```

3. Troque o `canonical`, o `og:image` e as URLs do JSON-LD em `geovana/index.html` pelo novo domínio, e atualize o `sitemap.xml`.

Enquanto o site estiver em `*.vercel.app`, o `vercel.json` envia `X-Robots-Tag: noindex`.

Design e desenvolvimento: [Samuel Pádua](https://samuelpadua.com.br/).
