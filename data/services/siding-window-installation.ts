import type { Service } from "../serviceType";

/* Siding e janelas trocados na mesma obra (31/12/2026). O texto visivel vem de
   data/local/services/siding-window-installation.json. Janela so junto com o re-side completo:
   a empresa nao faz troca so de janela nem reparo avulso (data/faqData.ts). */
const sidingWindowInstallation: Service = {
  slug: "siding-window-installation",
  name: "Siding & Window Installation",
  shortName: "Siding & Windows",
  place: "Bellingham, MA",
  heading: "Siding & Window Installation in Bellingham, MA",
  intro:
    "One project for the whole outside of the house: old siding off, new windows set and flashed, then new siding and trim around them.",
  description:
    "New siding and new windows installed in one project from our Bellingham, MA office. Windows are set and flashed into the weather barrier while the wall is open, then the new siding and trim go on. Windows are done as part of a full re-side, not on their own.",
  longDescription: "",
  icon: "Home",
  heroImage: "/images/siding-window-installation-after-massachusetts.jpg",
  heroAlt: "Multi-story Massachusetts house with new windows, gray lap siding and white trim by Alfa Construction",
  photos: [
    { src: "/images/siding-window-installation-before-massachusetts.jpg", alt: "Same house during the job, with new windows taped into blue house wrap", caption: "Windows in and taped to the wrap" },
    { src: "/images/siding-window-installation-after-massachusetts.jpg", alt: "The house with gray lap siding and white trim around the new windows", caption: "Siding and trim around them" },
    { src: "/images/commercial-siding-window-installation-massachusetts.jpg", alt: "Commercial building in Massachusetts with new windows, gray lap siding and white panels", caption: "A commercial building, same order" },
  ],
  photosNote: { text: "The first two photos show one Massachusetts house.", href: "/projects/siding-window-installation-massachusetts", label: "See that project" },
  keywords: ["siding and windows installation Bellingham MA", "siding and window contractors near me", "replace siding and windows together", "window door and siding contractors Massachusetts"],
  painPoints: [],
  solutions: [],
  process: [],
  benefits: [],
  cta: "Get a Free Siding & Window Quote",
  ctaDescription: "",
  faqs: [],
  metaTitle: "Siding & Window Installation in Bellingham, MA",
  metaDescription:
    "Siding and window installation in Bellingham, MA and nearby towns: new windows flashed into the wall, then new siding and trim. Free written estimate.",
};

export default sidingWindowInstallation;
