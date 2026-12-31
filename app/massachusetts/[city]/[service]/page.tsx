import type { Metadata } from "next";
import Link from "next/link";
import Image from "next/image";
import { notFound, permanentRedirect } from "next/navigation";
import { getCityBySlug } from "@/data/cities";
import { getServiceBySlug } from "@/data/services";
import { company, breadcrumbSchema } from "@/data/company";
import { fitTitle } from "@/lib/serpWidth";
import CTASection from "@/components/CTASection";
import FormEmbed from "@/components/FormEmbed";
import RichText from "@/components/RichText";
import { localCityServices } from "@/lib/localCityServices.generated";
import { GATED_SERVICES, SERVICE_LABEL, SERVICE_ORDER } from "@/lib/cityServiceLabels";

/* Fase 3 da indexacao (23/12/2026): pagina cidade x material SO existe quando tem texto proprio em
   data/local/city-services/<cidade>__<servico>.json (gera_pares.py, trava de fatos). Par sem texto
   continua indo (308) para a pagina da cidade: pelo next.config e, por garantia, aqui. */

const BASE = "https://alfapaintingcarpentry.com";

const ORDER = SERVICE_ORDER;

export const dynamicParams = true;

export async function generateStaticParams() {
  return Object.keys(localCityServices).map((k) => {
    const [city, service] = k.split("__");
    return { city, service };
  });
}

type P = { params: Promise<{ city: string; service: string }> };

export async function generateMetadata({ params }: P): Promise<Metadata> {
  const { city: c, service: s } = await params;
  const city = getCityBySlug(c);
  const local = localCityServices[`${c}__${s}`];
  if (!city || !local) return {};
  const title = fitTitle(`${SERVICE_LABEL[s]} in ${city.name}, MA`, [" | Alfa Construction", ""]);
  const url = `${BASE}/massachusetts/${c}/${s}`;
  const svc = getServiceBySlug(s);
  const img = svc?.heroImage ?? "/images/hardie-plank-siding-carlisle-ma-porch-side.jpg";
  return {
    title,
    description: local.meta,
    openGraph: { title, description: local.meta, type: "website", url, images: [{ url: img, width: 1200, height: 630, alt: title }] },
    alternates: { canonical: url },
  };
}

export default async function CityServicePage({ params }: P) {
  const { city: c, service: s } = await params;
  const city = getCityBySlug(c);
  const svc = getServiceBySlug(s);
  if (!city || !svc || !SERVICE_LABEL[s]) notFound();
  const local = localCityServices[`${c}__${s}`];
  if (!local && GATED_SERVICES.includes(s)) notFound();
  if (!local) permanentRedirect(`/massachusetts/${c}`);

  const label = SERVICE_LABEL[s];
  const url = `${BASE}/massachusetts/${c}/${s}`;
  const siblings = ORDER.filter((x) => x !== s && localCityServices[`${c}__${x}`]);
  const faqSchema = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: local.faqs.map((f) => ({ "@type": "Question", name: f.q, acceptedAnswer: { "@type": "Answer", text: f.a.replace(/\[([^\]]+)\]\([^)]+\)/g, "$1") } })),
  };
  const serviceSchema = {
    "@context": "https://schema.org",
    "@type": "Service",
    name: `${label} in ${city.name}, MA`,
    serviceType: svc.name,
    url,
    description: local.meta,
    areaServed: { "@type": "City", name: `${city.name}, MA` },
    provider: { "@type": "GeneralContractor", name: company.name, telephone: company.phone, url: BASE },
  };

  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(serviceSchema) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(faqSchema) }} />
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{
          __html: JSON.stringify(
            breadcrumbSchema([
              { name: "Home", url: BASE },
              { name: "Service Area", url: `${BASE}/massachusetts` },
              { name: `${city.name}, MA`, url: `${BASE}/massachusetts/${c}` },
              { name: label, url },
            ]),
          ),
        }}
      />

      <section className="relative min-h-[70dvh] flex flex-col">
        <Image src={svc.heroImage ?? "/images/hardie-plank-siding-carlisle-ma-porch-side.jpg"} alt={`${label} for homes in ${city.name}, MA`} fill sizes="100vw" className="object-cover" priority quality={85} />
        <div className="absolute inset-0 bg-gradient-to-t from-black/75 via-black/15 to-transparent" aria-hidden="true" />
        <div className="absolute inset-0 bg-gradient-to-r from-black/45 via-black/10 to-transparent" aria-hidden="true" />
        <div className="absolute inset-x-0 top-0 h-40 bg-gradient-to-b from-black/30 to-transparent" aria-hidden="true" />
        <div className="relative mt-auto px-4 pb-16 md:pb-20 pt-36">
          <div className="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-[minmax(0,1.15fr)_minmax(0,0.85fr)] gap-10 lg:gap-14 items-end">
            <div>
              <nav aria-label="Breadcrumb" className="text-sm text-white/75 mb-5">
                <ol className="flex flex-wrap items-center gap-2">
                  <li><Link href="/" className="hover:text-white underline underline-offset-2">Home</Link></li>
                  <li aria-hidden="true">/</li>
                  <li><Link href="/massachusetts" className="hover:text-white underline underline-offset-2">Service Area</Link></li>
                  <li aria-hidden="true">/</li>
                  <li><Link href={`/massachusetts/${c}`} className="hover:text-white underline underline-offset-2">{city.name}, MA</Link></li>
                  <li aria-hidden="true">/</li>
                  <li aria-current="page" className="text-white">{label}</li>
                </ol>
              </nav>
              <h1 className="font-display text-white text-5xl sm:text-6xl lg:text-[4rem] max-w-4xl">{label} in {city.name}, MA</h1>
              <p className="mt-5 text-white/85 text-lg md:text-xl max-w-2xl leading-relaxed"><RichText text={local.answer} linkClassName="underline underline-offset-2 text-white" /></p>
              <div className="mt-8 hidden sm:flex gap-3">
                <a href={company.phoneTel} className="hidden sm:inline-flex items-center justify-center rounded-full bg-white/15 backdrop-blur hover:bg-white/25 text-white font-semibold px-7 py-4 text-lg transition-colors">
                  Call {company.phone}
                </a>
              </div>
            </div>
            <div id="hero-form" className="w-full max-w-xl lg:justify-self-end scroll-mt-28">
              <FormEmbed instance="hero" height={500} eager />
            </div>
          </div>
        </div>
      </section>

      <section className="py-16 md:py-24 bg-paper">
        <div className="max-w-7xl mx-auto px-4 grid grid-cols-1 lg:grid-cols-[1.4fr_1fr] gap-12">
          <article className="max-w-prose">
            {local.sections.map((sec) => (
              <div key={sec.heading} className="mb-12 last:mb-0">
                <h2 className="font-display text-3xl md:text-4xl text-ink mb-5">{sec.heading}</h2>
                <div className="space-y-4 text-ink-soft leading-relaxed text-lg">
                  {sec.paragraphs.map((p) => (
                    <p key={p}><RichText text={p} /></p>
                  ))}
                </div>
              </div>
            ))}
          </article>
          <nav aria-label={`More siding pages for ${city.name}`} className="bg-card shadow-soft rounded-[2rem] p-6 md:p-8 self-start lg:sticky lg:top-32">
            <ul className="space-y-2">
              <li><Link href={`/massachusetts/${c}`} className="font-semibold text-ink underline underline-offset-2 decoration-alfa-gold decoration-2">{city.name} overview</Link></li>
              <li><Link href={`/services/${s}`} className="font-semibold text-ink underline underline-offset-2 decoration-alfa-gold decoration-2">{svc.shortName}</Link></li>
              {siblings.map((x) => (
                <li key={x}><Link href={`/massachusetts/${c}/${x}`} className="text-ink-soft hover:text-ink underline underline-offset-2">{SERVICE_LABEL[x]}</Link></li>
              ))}
              {GATED_SERVICES.filter((x) => x !== s && !siblings.includes(x)).map((x) => (
                <li key={x}><Link href={`/services/${x}`} className="text-ink-soft hover:text-ink underline underline-offset-2">{SERVICE_LABEL[x]}</Link></li>
              ))}
            </ul>
          </nav>
        </div>
      </section>

      <section className="py-16 md:py-24 bg-mist">
        <div className="max-w-3xl mx-auto px-4">
          <h2 className="font-display text-4xl md:text-5xl text-ink mb-8">{label}: {city.name} questions</h2>
          <div className="space-y-3">
            {local.faqs.map((f) => (
              <details key={f.q} className="group rounded-[1.5rem] bg-card shadow-soft px-6">
                <summary className="py-5 font-semibold text-ink text-lg flex justify-between items-center gap-4">
                  {f.q}
                  <svg className="w-5 h-5 text-ink-soft group-open:rotate-180 transition-transform shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 9l-7 7-7-7" /></svg>
                </summary>
                <p className="pb-6 text-ink-soft leading-relaxed"><RichText text={f.a} /></p>
              </details>
            ))}
          </div>
          <p className="mt-10 text-xs text-ink-soft">Sources: {local.sources}</p>
        </div>
      </section>

      <CTASection cityName={city.name} />
    </>
  );
}
