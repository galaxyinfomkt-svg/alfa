/** Rotulo do material nas paginas cidade x servico (fase 3, 23/12/2026). Ordem = ordem dos links. */
export const SERVICE_LABEL: Record<string, string> = {
  siding: "Siding replacement",
  "hardie-plank-siding": "Hardie Plank siding",
  "vinyl-siding": "Vinyl siding",
  "cedar-shake-siding": "Cedar shake siding",
  "clapboard-siding": "Clapboard siding",
  "board-and-batten-siding": "Board and batten siding",
  "insulated-siding": "Insulated siding",
  "engineered-wood-siding": "Engineered wood siding",
  "commercial-siding": "Commercial siding",
  "siding-replacement": "Full siding replacement",
};
export const SERVICE_ORDER = Object.keys(SERVICE_LABEL);

/** Servicos sem a matriz de 109 cidades: a pagina da cidade so existe com texto proprio em
 *  data/local/city-services/<cidade>__<servico>.json; sem ele a rota da 404 e o link vai para /services/<servico>.
 *  O rotulo difere de "Siding replacement" (ja usado em /massachusetts/<cidade>/siding) para nao repetir titulo. */
export const GATED_SERVICES = ["siding-replacement"];
