// data/serviceType.ts — shared Service shape (statewide /services/<slug> pages).
export interface Service {
  slug: string;
  name: string;
  shortName: string;
  description: string;
  longDescription: string;
  icon: string;
  heroImage: string;
  keywords: string[];
  painPoints: string[];
  solutions: string[];
  process: { step: number; title: string; description: string }[];
  benefits: string[];
  cta: string;
  ctaDescription: string;
  faqs: { question: string; answer: string }[];
  /** Pagina presa a cidade-base ("Bellingham, MA") em vez de "Massachusetts". */
  place?: string;
  /** H1 e frase abaixo dele, quando nao seguem o padrao "<nome> in Massachusetts". */
  heading?: string;
  intro?: string;
  heroAlt?: string;
  photos?: { src: string; alt: string; caption: string }[];
  photosNote?: { text: string; href: string; label: string };
  metaTitle: string;
  metaDescription: string;
}
