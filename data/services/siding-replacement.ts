import type { Service } from "../serviceType";

/* Troca completa do revestimento (31/12/2026). O texto visivel vem de
   data/local/services/siding-replacement.json. Foco: tirar o velho, conferir a madeira, refazer a
   barreira e instalar. A escolha do material fica em /services/siding e nas paginas de material. */
const sidingReplacement: Service = {
  slug: "siding-replacement",
  name: "Siding Replacement",
  shortName: "Siding Replacement",
  place: "Bellingham, MA",
  heading: "Full Siding Replacement in Bellingham, MA",
  intro:
    "We take off the old siding, check the wood behind it, wrap and flash the walls, and install the new cladding on every side of the house.",
  description:
    "Full siding replacement from our Bellingham, MA office: old cladding removed down to the sheathing, damaged wood replaced, a new weather barrier and flashing, then new siding and trim on every wall. We do complete re-sides, not patch jobs.",
  longDescription: "",
  icon: "Home",
  heroImage: "/images/hardie-plank-siding-carlisle-ma-after-side.jpg",
  photos: [
    { src: "/images/hardie-plank-siding-carlisle-ma-demo-stripped.jpg", alt: "House in Carlisle, MA with the old siding removed down to the plywood sheathing", caption: "Old siding off, sheathing open to inspect" },
    { src: "/images/hardie-plank-siding-carlisle-ma-wrap-front.jpg", alt: "Front of the same Carlisle, MA house covered in a new weather barrier", caption: "New weather barrier on every wall" },
    { src: "/images/hardie-plank-siding-carlisle-ma-after-garage.jpg", alt: "Same Carlisle, MA house with new green lap siding, light trim and the crew finishing up", caption: "New siding and trim, crew finishing up" },
  ],
  photosNote: { text: "One house in Carlisle, MA, from tear-off to new siding.", href: "/projects/james-hardie-whole-home-siding-carlisle-ma", label: "See the full project" },
  keywords: ["siding replacement Bellingham MA", "siding replacement near me", "siding installers near me", "replace house siding Massachusetts"],
  painPoints: [],
  solutions: [],
  process: [],
  benefits: [],
  cta: "Get a Free Siding Replacement Quote",
  ctaDescription: "",
  faqs: [],
  metaTitle: "Full Siding Replacement in Bellingham, MA",
  metaDescription:
    "Siding replacement in Bellingham, MA and nearby towns: old siding removed, wood checked and repaired, new wrap, flashing and siding. Free estimate.",
};

export default sidingReplacement;
