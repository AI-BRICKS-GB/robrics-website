// Cloudflare Pages Function: POST /api/contact
// Checks the contact form and emails it to Robrics through Resend (https://resend.com).
// Settings, added in Cloudflare (Pages project > Settings > Variables and secrets), never in this repository:
//   RESEND_API_KEY  secret, the Resend API key
//   CONTACT_TO      where enquiries go, for example support@robrics.ai
//   CONTACT_FROM    the sender, on a domain verified in Resend, for example "robrics.ai <website@robrics.ai>"
// Nothing is stored: the message goes to the inbox and is not kept by this function.

const TOPICS = [
  "Consumer Duty evidence for a chatbot",
  "Finding shadow AI",
  "AI agents",
  "UK AI regulation",
  "A pilot",
  "Something else",
];
const COUNTRIES = ["United Kingdom", "Ireland", "Saudi Arabia", "United Arab Emirates", "India", "Other"];
const SECTORS = ["Banking", "Building society", "Insurance", "Payments", "Lending", "Investment", "Other"];
const LIMITS = { name: 120, email: 200, organisation: 160, role: 120, message: 4000 };
const EMAIL_RE = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;

function reply(request, ok, status, error) {
  const wantsJson = (request.headers.get("Accept") || "").includes("application/json");
  if (wantsJson) {
    return new Response(JSON.stringify(ok ? { ok: true } : { ok: false, error }), {
      status,
      headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" },
    });
  }
  // Without JavaScript the browser posted the form itself: send it to a plain page.
  const url = new URL(ok ? "/contact/sent/" : "/contact/not-sent/", request.url);
  return Response.redirect(url.toString(), 303);
}

function clean(value, max) {
  return String(value || "").replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, "").trim().slice(0, max);
}

export async function onRequestPost({ request, env }) {
  // Only accept posts from this site.
  const origin = request.headers.get("Origin");
  if (origin && new URL(origin).host !== new URL(request.url).host) {
    return reply(request, false, 403, "This form can only be sent from robrics.ai.");
  }
  const length = Number(request.headers.get("Content-Length") || 0);
  if (length > 20000) return reply(request, false, 413, "Your message is too long.");

  let form;
  try {
    form = await request.formData();
  } catch {
    return reply(request, false, 400, "Your message could not be read. Please try again.");
  }

  // Bots fill the hidden "website" field; people never see it. Pretend it worked.
  if (clean(form.get("website"), 200) !== "") return reply(request, true, 200);

  const data = {
    name: clean(form.get("name"), LIMITS.name),
    email: clean(form.get("email"), LIMITS.email),
    organisation: clean(form.get("organisation"), LIMITS.organisation),
    role: clean(form.get("role"), LIMITS.role),
    country: clean(form.get("country"), 60),
    sector: clean(form.get("sector"), 60),
    topic: clean(form.get("topic"), 80),
    message: clean(form.get("message"), LIMITS.message),
    consent: form.get("consent") === "yes",
  };

  const missing = [];
  if (!data.name) missing.push("your name");
  if (!EMAIL_RE.test(data.email)) missing.push("a valid work email");
  if (!data.organisation) missing.push("your organisation");
  if (!COUNTRIES.includes(data.country)) missing.push("your country");
  if (!SECTORS.includes(data.sector)) missing.push("your sector");
  if (!data.consent) missing.push("a tick in the consent box");
  if (data.topic && !TOPICS.includes(data.topic)) data.topic = "";
  if (missing.length) return reply(request, false, 400, "Please add " + missing.join(", ") + ".");

  if (!env.RESEND_API_KEY || !env.CONTACT_TO || !env.CONTACT_FROM) {
    return reply(request, false, 503, "The form is not working right now. Please try again later.");
  }

  const text = [
    "New enquiry from robrics.ai",
    "",
    "Name: " + data.name,
    "Work email: " + data.email,
    "Organisation: " + data.organisation,
    "Role: " + (data.role || "-"),
    "Country: " + data.country,
    "Sector: " + data.sector,
    "Topic: " + (data.topic || "-"),
    "",
    "Message:",
    data.message || "-",
    "",
    "Consent to reply: yes",
  ].join("\n");

  let sent = false;
  try {
    const res = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: { "Authorization": "Bearer " + env.RESEND_API_KEY, "Content-Type": "application/json" },
      body: JSON.stringify({
        from: env.CONTACT_FROM,
        to: [env.CONTACT_TO],
        reply_to: data.email,
        subject: "Website enquiry: " + data.organisation + (data.topic ? " (" + data.topic + ")" : ""),
        text,
      }),
    });
    sent = res.ok;
  } catch {
    sent = false;
  }
  if (!sent) return reply(request, false, 502, "Your message could not be sent. Please try again in a few minutes.");
  return reply(request, true, 200);
}

export async function onRequest() {
  return new Response("Method not allowed", { status: 405, headers: { Allow: "POST" } });
}
