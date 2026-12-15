# Equilíbrio & Movimento: landing pages

Landing pages do **Dr. Dorivaldo Júnior** (coluna e dor) e da **Dra. Geovana Nunes** (pescoço, ATM e ortopedia), fisioterapeutas da Clínica Equilíbrio & Movimento, em Chavantes/SP.

O site é estático. Segue a mesma estrutura e o mesmo CSS das LPs do Dr. Augusto e do Dr. Geovane (`assets/style.css` é o `style.css` delas recolorido para bordô/dourado, com Playfair Display + Montserrat). O deploy é feito pela Vercel.

As duas páginas são geradas por `_build/build.py` a partir de `_build/conteudo.py`. Para mudar um texto, edite `conteudo.py` e rode `python _build/build.py`.

| Página | Pasta | Domínio |
|---|---|---|
| Dr. Dorivaldo Júnior | `dorivaldo/index.html` | `drdorivaldojunior.com.br` |
| Dra. Geovana Nunes | `geovana/index.html` | `drageovananunes.com.br` |
| Clínica Equilíbrio & Movimento | `clinica/index.html` | a definir (por enquanto `/clinica`, com `noindex`) |

Os dois domínios ficam no mesmo projeto da Vercel. O `vercel.json` olha o domínio acessado e serve a pasta certa na raiz (`/`), junto com o `llms.txt`, o `robots.txt` e o `sitemap.xml` de cada um. Não há `index.html` na raiz de propósito: na Vercel, um arquivo existente vence qualquer rewrite, e aí o domínio da Geovana abriria a página do Dorivaldo.

## Estrutura

```
dorivaldo/index.html    LP do Dr. Dorivaldo
geovana/index.html      LP da Dra. Geovana
clinica/index.html      página geral da clínica (gerada por _build/clinica.py, CSS base sem paleta pessoal)
assets/style.css        CSS do modelo das LPs, na paleta da clínica
_build/                 gerador das páginas (build.py + conteudo.py)
assets/img/             logos, ícones, ilustrações compartilhadas
assets/dorivaldo/       fotos e og-image do Dorivaldo
assets/geovana/         fotos, ilustrações e og-image da Geovana
<pasta>/llms.txt, <pasta>/robots.txt, <pasta>/sitemap.xml, vercel.json
```

## Ajustes rápidos

- **WhatsApp:** número e mensagem ficam em `_build/conteudo.py` (`whats` e `msg`).
- **Pendências:** os trechos ainda não confirmados com o cliente estão marcados com `<span class="confirmar">[CONFIRMAR: …]</span>`. Para listar todos: `grep -rn "CONFIRMAR" --include=*.html .`
- **Cores e fontes:** ficam em `assets/style.css` (bordô, dourado e creme; Playfair Display + Montserrat).

## Domínios

Os dois domínios (com e sem `www`) estão no projeto `equilibrio-e-movimento` da Vercel. O `www` redireciona para o domínio sem `www`. O `vercel.json` também redireciona `/geovana` no domínio do Dorivaldo para o domínio da Geovana, e vice-versa, para a mesma página não existir em dois endereços.

Enquanto o site estiver em `*.vercel.app`, o `vercel.json` envia `X-Robots-Tag: noindex`.

Design e desenvolvimento: [Samuel Pádua](https://samuelpadua.com.br/).
