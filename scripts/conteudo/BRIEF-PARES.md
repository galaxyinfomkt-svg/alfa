# Brief do redator: páginas CIDADE x MATERIAL da Alfa Construction (fase 3, 23/12/2026)

Site: alfapaintingcarpentry.com (Alfa Construction Inc, siding residencial e comercial em Massachusetts).
Página: `/massachusetts/<cidade>/<servico>`, H1 fixo "<Material> in <City>, MA" (ex.: "Vinyl siding in Maynard, MA";
para `siding` o H1 é "Siding replacement in <City>, MA"). Não muda.
Meta da Rhai: cada página mais de 90% única (pior par < 10%, 3-gramas de palavras, Jaccard, contra TODAS as páginas do
site: as 109 cidades, os 9 serviços, os projetos E as outras páginas cidade x material). Texto de especialista em siding,
"com muitos detalhes e profissionalismo", sem enchimento, sem frase de robô. Inglês americano.

## O que você entrega
Um arquivo por par: `data/local/city-services/<cidade>__<servico>.json` (UTF-8, dois sublinhados):
```json
{
  "meta": "até 155 letras, cita material e cidade, diz o que a página responde",
  "answer": "2 a 3 frases que respondem sozinhas '<material> in <City>' com o fato desta cidade que mais muda a obra NESTE material",
  "sections": [ {"heading": "...", "paragraphs": ["...", "..."]} ],
  "faqs": [ {"q": "...", "a": "..."}, {"q": "...", "a": "..."}, {"q": "...", "a": "..."} ],
  "sources": "linha curta, ex.: Census ACS 2020-24 (B25034, B25040); NOAA 1991-2020; 780 CMR 10th ed.; ASTM D3679",
  "derived": {"2980": "2702 detached + 278 attached"}
}
```
- 3 a 5 seções; total (answer + seções + FAQ) de **480 a 700 palavras** (a trava aceita 450-720).
- Exatamente 3 FAQs, próprias do par (material nesta cidade). Nada de "Do you serve X?".
- Links `[texto](/caminho)`. OBRIGATÓRIOS: 1 link para `/massachusetts/<cidade>` e 1 para `/services/<servico>`.
  Pode linkar 1 outro material da mesma cidade (`/massachusetts/<cidade>/<outro-servico>`) só se esse par também for seu,
  e uma obra (`/projects/<slug>`) quando fizer sentido.

## Fatos: lista fechada
Rode `python scripts/conteudo/ficha_par.py <cidade> <servico>` (na pasta ~/repos/alfa). Só vale o que está lá:
- `measured` da cidade: casas e décadas, tipos de prédio (detached/attached/2/3-4/5+), aquecimento (gás/óleo/elétrico/lenha),
  valor mediano, concessionária, código de energia (stretch/specialized), neve e vento de projeto (780 CMR), MACRIS
  (estilos, ano mais antigo, distritos), clima NOAA (noites de geada, dias abaixo de zero, chuva), altitude, distância do mar.
- `sitePublished_verifiedOct2026`: estilo das casas, nota local, vizinhas. Distância do escritório de Bellingham.
- `service_standard_block_VALE`: norma do material (ASTM C1186 fibrocimento, D3679 vinil, D7793 vinil isolado etc.).
- Obras reais (`allProjects_slug_title`): cite só pelo que o título diz; não invente cidade da obra.
Empresa (só isto): Alfa Construction Inc, 34 Pearl Street, Bellingham; desde 2006; dono Fabio; MA Home Improvement Contractor
HIC #192348; equipe fala inglês e português; orçamento grátis, por escrito e item por item; atende seg-sáb.
Regras estaduais (no máximo 1 frase curta cada, com palavras SUAS, só se mudar a obra): EPA RRP (casa antes de 1978,
lead-safe), MassDEP 310 CMR 7.15 (siding de amianto-cimento), alvará + contratante HIC (780 CMR).
Conhecimento do ofício (sem número inventado): WRB/house wrap, fita e flashing de janela, kick-out, rainscreen/ripado,
starter strip, J-channel, cantoneiras, fixação em montante, folga de dilatação do vinil, nail hem, cedro e umidade,
back-priming, fibrocimento e controle de pó de sílica, clearance do solo e do telhado, exposição/reveal do clapboard,
blocking/furring do board-and-batten, espuma do vinil isolado e caixas de janela, LP SmartSide e corte selado, etc.

## Proibido (a trava `gera_pares.py` reprova)
Número fora da ficha (exceto 1 a 12; conta feita vai em `derived`); preço ou dinheiro (só o valor mediano da ficha); garantia/
warranty; best, #1, top-rated, estrelas, avaliações; "licensed"/"insured" no texto (os selos já estão no layout); "specialize";
contagem de obras; "GHL"; travessão (— ou –) e "!"; clichês: nestled, boasts, charming, vibrant, bustling, seamless, elevate,
peace of mind, dream home, look no further, top-notch, testament, rest assured, hassle-free, delve, tapestry.
Não prometa prazo nem prática da empresa que não está acima (escreva como orientação: "ask for...", "a written estimate should list...").
Sem telefone no texto.

## Como ficar ÚNICO (o mais importante)
A página precisa ser diferente da página da CIDADE (mesmos fatos), da página do MATERIAL (mesmo assunto), dos outros materiais
NA MESMA cidade e do mesmo material EM OUTRAS cidades. Então:
1. Cada par tem um ÂNGULO: "o que nesta cidade muda a obra com ESTE material?". Ex.: vinil x 137 noites de geada (dilatação,
   fixação solta, cor escura); cedro x 49 pol. de chuva + inventário Colonial Revival; fibrocimento x carga de neve/vento + 44%
   antes de 1960 (sílica, peso, parede velha fora de prumo); vinil isolado x 19% a óleo (parede fria, caixas de janela);
   comercial x 828 apartamentos em prédios 5+; board-and-batten x casas de 1980-2010; clapboard x estilos do MACRIS;
   `siding` (troca geral) x década típica das casas e o que se acha atrás do siding velho daquela década.
   Dentro da MESMA cidade, use fatos DIFERENTES em cada material (não abra 2 páginas da cidade com o mesmo número).
2. A ficha mostra o que JÁ está publicado na página da cidade e do serviço (resposta, títulos, FAQs): não repita esses títulos,
   essas perguntas nem esse ângulo de abertura.
3. Títulos das seções escritos para o par (nunca "Why choose us", "Our process", "Benefits of X"). Ordem e número de seções
   diferentes entre as suas páginas. Abertura e fecho diferentes.
4. Nenhuma frase repetida entre as suas páginas, nem quase igual. Explicação de ofício (ex.: folga do vinil) escrita com
   palavras diferentes e ligada ao fato da cidade a cada vez. Lista de fontes curta e variada.
5. Comprimento perto de 550-650 palavras: texto curto demais deixa o rodapé fixo pesar na semelhança.

## Conferência (obrigatória antes de dizer que terminou)
```
cd ~/repos/alfa
PYTHONIOENCODING=utf-8 python scripts/conteudo/gera_pares.py --check <cidade>__<servico> ...        # trava: 0 reprovadas
PYTHONIOENCODING=utf-8 python scripts/conteudo/semelhanca.py --crawl ~/repos/_indexacao/medidas/fase2c-alfapainting.json --only <cidade>__<servico>,...
```
Cada página sua tem de ficar abaixo de **8%**. Se passar, veja com qual página ela se parece e reescreva os trechos em comum.
Leia cada página como revisor exigente: inventado, promessa, número sem fonte = reescrever.
Não mexa em nenhum outro arquivo, não rode git, npm nem build. Outros redatores trabalham ao mesmo tempo em outras cidades.
