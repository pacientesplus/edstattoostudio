/*
  Portada: edstattoostudio.com/ abre en el idioma de la persona.
    1. Si ya eligió un idioma a mano en la web, ese (cookie eds_lang, la guarda src/site.js).
    2. Si no, el primero de su navegador que tengamos: español, inglés, portugués o alemán.
    3. Si no tenemos ninguno de los suyos, inglés.
    4. Quien no dice qué idioma usa (los buscadores), español, como siempre.
  Es un 302 y no se guarda en caché, porque la respuesta cambia de una persona a otra.
  Conserva lo que viene después del "?" (el gclid de Google Ads y los utm: sin eso no se sabe de qué anuncio vino).
  Las direcciones de cada idioma (/es/, /en/...) no redirigen nunca: Google entra a cada una directo.
*/
const LANGS = ["es", "en", "pt", "de"];

export function pickLang(acceptLanguage, cookie) {
  const chosen = /(?:^|;\s*)eds_lang=([a-z]{2})(?:;|$)/.exec(cookie || "");
  if (chosen && LANGS.includes(chosen[1])) return chosen[1];
  const wanted = String(acceptLanguage || "").split(",").map((part, i) => {
    const [tag, ...params] = part.trim().toLowerCase().split(";");
    const q = params.map((p) => /^\s*q=([\d.]+)\s*$/.exec(p)).find(Boolean);
    return { lang: tag.trim().split("-")[0], q: q ? Number(q[1]) : 1, i };
  }).filter((w) => w.lang && w.lang !== "*" && w.q > 0).sort((a, b) => b.q - a.q || a.i - b.i);
  if (!wanted.length) return "es";
  const match = wanted.find((w) => LANGS.includes(w.lang));
  return match ? match.lang : "en";
}

export function onRequest({ request }) {
  const url = new URL(request.url);
  const lang = pickLang(request.headers.get("accept-language"), request.headers.get("cookie"));
  return new Response(null, {
    status: 302,
    headers: { location: "/" + lang + "/" + url.search, "cache-control": "private, no-store", vary: "Accept-Language, Cookie" }
  });
}
