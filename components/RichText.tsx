import Link from "next/link";
import type { ReactNode } from "react";

/** Texto com links no formato [texto](/caminho), usado no texto proprio das paginas (data/local). */
export default function RichText({ text, linkClassName }: { text: string; linkClassName?: string }) {
  const parts: ReactNode[] = [];
  const re = /\[([^\]]+)\]\(([^)]+)\)/g;
  let last = 0;
  let m: RegExpExecArray | null;
  let i = 0;
  while ((m = re.exec(text)) !== null) {
    if (m.index > last) parts.push(text.slice(last, m.index));
    parts.push(
      <Link key={i++} href={m[2]} className={linkClassName ?? "font-semibold text-ink underline underline-offset-2 decoration-alfa-gold decoration-2 hover:decoration-ink"}>
        {m[1]}
      </Link>,
    );
    last = m.index + m[0].length;
  }
  if (last < text.length) parts.push(text.slice(last));
  return <>{parts}</>;
}
