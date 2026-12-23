# Brief do redator: páginas de SERVIÇO e de PROJETO da Alfa Construction (fase 2, 23/12/2026)

Site: alfapaintingcarpentry.com (Alfa Construction Inc, siding residencial e comercial em Massachusetts).
Meta da Rhai: cada página mais de 90% única (pior par < 10%, 3-gramas de palavras, Jaccard, contra TODAS as 145 páginas),
"com muitos detalhes e profissionalismo", texto de especialista de siding, sem enchimento, sem frase de robô. Inglês americano.
As 109 páginas de cidade já foram reescritas e passam: seu texto NÃO pode repetir frases delas nem dos outros serviços/projetos.

## O que você entrega
- Serviço: `data/local/services/<slug>.json`. Projeto: `data/local/projects/<slug>.json`. UTF-8:
```json
{
  "meta": "até 155 letras, diz o que a página responde",
  "answer": "2 a 3 frases que respondem sozinhas a pergunta principal da página",
  "sections": [ {"heading": "...", "paragraphs": ["...", "..."]} ],
  "faqs": [ {"q": "...", "a": "..."} ],
  "sources": "linha curta das fontes, ex.: ASTM D3679; manufacturer installation instructions; Census ACS 2020-24",
  "derived": {}
}
```
- SERVIÇO: 3 a 5 seções, 3 a 5 FAQs, total (answer + seções + FAQ) de 650 a 900 palavras. O H1 fixo é "<Nome do serviço> in Massachusetts".
  Escreva como o especialista daquele material: como é a parede por trás (WRB, flashing, furring/rainscreen quando cabe), como o
  material se comporta em frio, neve, sol e umidade da Nova Inglaterra, quais casas de MA pedem esse material e por quê, detalhes de
  instalação que separam obra boa de ruim (cortes, juntas, folgas, fixação, acabamento de ponta), erros comuns que se vê em casas
  antigas, o que perguntar e o que um orçamento por escrito deve listar item por item, quando NÃO é a melhor escolha e qual é a
  alternativa (link para o outro serviço). Cada serviço tem ângulo próprio; não reescreva o mesmo roteiro trocando o material.
  `/services/siding` é a página geral: como decidir entre os materiais e como é uma troca completa (tear-off) bem feita.
  `/services/commercial-siding`: prédio comercial e multifamiliar (fases por fachada, permit, acesso, inquilinos funcionando).
- PROJETO: 2 a 4 seções, 0 a 3 FAQs, total de 350 a 550 palavras. O H1 fixo é o título da obra. Conte a obra com o que é fato:
  a descrição e as legendas/alt das fotos (`ficha_pagina.py project <slug>`), e o que você VÊ nas fotos (abra-as com a ferramenta
  Read em `public/images/<arquivo>.jpg`: cor, número de andares, telhado, varanda, janelas, trim, estágio da obra). Depois explique
  como especialista o PORQUÊ de cada etapa visível (ex.: furring strips = vão de drenagem; flashing de janela antes do siding),
  o que observar numa obra parecida e o que perguntar. Não invente cidade, prazo, tamanho, nome do cliente, problema achado na
  parede, nem material que a ficha/foto não mostra. Se a ficha diz só "Massachusetts", não diga a cidade.
  Se a obra for numa das 109 cidades, pode usar 1-2 fatos da ficha da cidade (vem junto) e linkar `/massachusetts/<slug>`.

## Links
Formato `[texto](/caminho)`. Pelo menos 1 link interno por página (serviço relacionado, projeto, cidade). Caminhos válidos:
`/services/<slug>` (siding, hardie-plank-siding, vinyl-siding, cedar-shake-siding, clapboard-siding, board-and-batten-siding,
insulated-siding, engineered-wood-siding, commercial-siding), `/projects/<slug>`, `/massachusetts/<slug>`, `/contact`, `/blog/<slug>`.

## Fatos: lista fechada
`python scripts/conteudo/ficha_pagina.py service <slug>` ou `... project <slug>` (pasta ~/repos/alfa). Do texto antigo do serviço
valem só material, norma ASTM citada (C1186, D3679, D7793) e fatos de ofício. NÃO valem: anos de vida útil, prazo em dias, número de
cores, garantia, "gold standard", % de economia, "specializes".
Empresa (só isto): Alfa Construction Inc, 34 Pearl Street, Bellingham; desde 2006; dono Fabio; MA Home Improvement Contractor
HIC #192348; equipe fala inglês e português; orçamento grátis, por escrito e item por item; atende seg-sáb; só faz troca completa
de siding (full re-side), não remendo.
Regras estaduais (no máximo 1 frase cada, com palavras SUAS): EPA RRP (casa antes de 1978 = práticas lead-safe ao mexer em
pintura), MassDEP 310 CMR 7.15 (siding de amianto-cimento), alvará do building department + contratante HIC (780 CMR / M.G.L. c.142A).
Conhecimento do ofício sem número: não atribua medidas (fixação, espessura, folga em polegadas, prazo) que não estejam na ficha.

## Proibido (a trava `gera_paginas.py` reprova)
Número fora da ficha (exceto 1 a 12; conta feita vai em `derived`); preço ou dinheiro; guarantee/warranty; best, #1, top-rated,
stars, avaliações; "licensed", "insured"; contagem de obras; "GHL"; travessão (— ou –) e "!"; "specialize"; clichês: nestled,
boasts, charming, vibrant, bustling, seamless, elevate, peace of mind, dream home, look no further, top-notch, testament, rest
assured, hassle-free, delve, tapestry, whether you're. Não prometa prazo nem resultado, não invente prática da empresa (escreva
como orientação: "ask for…", "a written estimate should list…"). Não escreva o telefone.

## Como ficar ÚNICO
1. Títulos de seção próprios da página (nunca "Why choose us", "Our process", "Benefits"). Ordem e número de seções diferentes
   entre as suas páginas. Abertura e fecho diferentes.
2. Não repita frases entre as suas páginas nem com as cidades. Evite fórmulas como "a written estimate should list" em todas:
   varie a redação de verdade.
3. Regra estadual: 1 frase, só onde muda a obra; reescreva com outras palavras em cada página.

## Conferência (obrigatória antes de dizer que terminou)
```
cd ~/repos/alfa
PYTHONIOENCODING=utf-8 python scripts/conteudo/gera_paginas.py --check service:<slug> project:<slug> ...   # 0 reprovadas
PYTHONIOENCODING=utf-8 python scripts/conteudo/semelhanca.py --crawl ~/repos/_indexacao/medidas/fase2b-alfapainting.json --only <slug1>,<slug2> --top 50
```
Cada página sua < 8% (o pior par aparece na lista). Se passar, veja com qual página parece e reescreva os trechos em comum.
Leia cada página como revisor exigente: inventado, promessa, número sem fonte = reescrever.
Não mexa em nenhum outro arquivo, não rode git, npm nem build.
