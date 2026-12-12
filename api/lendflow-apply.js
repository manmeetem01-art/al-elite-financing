// Step 1 + Step 2 of the Lendflow API flow, run server-side so the bearer token never reaches the browser.
//   POST /api/lendflow-apply  (JSON)  -> POST {BASE}/api/applications/workflow, then (optional) {BASE}/api/applications/{id}/files/multiple
// Env vars (set in Vercel, never in the repo):
//   LENDFLOW_API_TOKEN            Bearer token from Lendflow (required)
//   LENDFLOW_BASE_URL             e.g. https://api.lendflow.com  (host only, no trailing slash) (required)
//   LENDFLOW_WORKFLOW_TEMPLATE_ID defaults to the managed workflow id given by Lendflow
// Body: { fields: { business_*, personal_*, funding_* }, files: [ { name, type, data(base64) } ] }
// Fields are grouped by prefix into the business / personal / funding objects Lendflow expects.
const SITE = "https://www.alelitefinancing.com";
const ALLOWED = new Set([SITE, "https://alelitefinancing.com"]);
const DEFAULT_TEMPLATE = "df94b9a0-cd48-4fb8-96a0-ed4bf7ddb69c";
const MAX_FILE_BYTES = 3 * 1024 * 1024; // Vercel request bodies are capped (~4.5 MB) so keep uploads small
const OK_TYPES = new Set(["application/pdf", "image/png", "image/jpeg"]);

module.exports = async (req, res) => {
  const origin = req.headers.origin || "";
  if (ALLOWED.has(origin)) res.setHeader("Access-Control-Allow-Origin", origin);
  res.setHeader("Access-Control-Allow-Methods", "POST, OPTIONS");
  res.setHeader("Access-Control-Allow-Headers", "Content-Type");
  if (req.method === "OPTIONS") return res.status(204).end();
  if (req.method === "GET" && String(req.url).includes("check=1")) {
    return res.status(200).json({ token_set: !!process.env.LENDFLOW_API_TOKEN, base_set: !!process.env.LENDFLOW_BASE_URL, template: process.env.LENDFLOW_WORKFLOW_TEMPLATE_ID || DEFAULT_TEMPLATE });
  }
  if (req.method !== "POST") return res.status(405).json({ ok: false, error: "POST only" });

  const token = (process.env.LENDFLOW_API_TOKEN || "").trim();
  const base = (process.env.LENDFLOW_BASE_URL || "").trim().replace(/\/+$/, "");
  const template = (process.env.LENDFLOW_WORKFLOW_TEMPLATE_ID || DEFAULT_TEMPLATE).trim();
  if (!token || !base) return res.status(503).json({ ok: false, error: "not_configured" });

  let body = req.body;
  if (typeof body === "string") { try { body = JSON.parse(body); } catch (e) { body = null; } }
  if (!body || typeof body.fields !== "object") return res.status(400).json({ ok: false, error: "bad_request" });

  // Group fields by prefix. Numbers that look like amounts are sent as numbers.
  const business = {}, funding = {}, person = {};
  for (const [k, raw] of Object.entries(body.fields)) {
    if (!/^[a-z_]{3,60}$/.test(k)) continue;
    let v = typeof raw === "string" ? raw.trim().slice(0, 500) : raw;
    if (v === "" || v == null) continue;
    if (k.startsWith("funding_amount") && !isNaN(Number(String(v).replace(/[$,]/g, "")))) v = Number(String(v).replace(/[$,]/g, ""));
    if (k.startsWith("business_")) business[k] = v;
    else if (k.startsWith("funding_")) funding[k] = v;
    else if (k.startsWith("personal_")) person[k] = v;
  }
  if (!person.personal_first_name || !business.business_legal_name) return res.status(400).json({ ok: false, error: "missing_required" });

  const headers = { Authorization: `Bearer ${token}` };
  try {
    const r1 = await fetch(`${base}/api/applications/workflow`, {
      method: "POST", headers: { ...headers, "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify({ workflow_template_id: template, business, personal: [person], funding }),
    });
    const j1 = await r1.json().catch(() => ({}));
    if (!r1.ok || !j1.data || !j1.data.id) {
      console.error("lendflow create failed", r1.status, JSON.stringify(j1).slice(0, 500));
      return res.status(502).json({ ok: false, error: "create_failed", status: r1.status });
    }
    const id = j1.data.id;

    let uploaded = 0, upload_error = null;
    const files = Array.isArray(body.files) ? body.files.slice(0, 5) : [];
    if (files.length) {
      const fd = new FormData();
      files.forEach((f, i) => {
        const buf = Buffer.from(String(f.data || ""), "base64");
        if (!OK_TYPES.has(f.type) || buf.length === 0 || buf.length > MAX_FILE_BYTES) throw new Error("bad_file");
        fd.append(`files[${i}][file]`, new Blob([buf], { type: f.type }), String(f.name || `document-${i + 1}`).replace(/[^\w.\- ]/g, "_").slice(0, 80));
      });
      const r2 = await fetch(`${base}/api/applications/${encodeURIComponent(id)}/files/multiple`, { method: "POST", headers, body: fd });
      if (r2.ok) uploaded = files.length;
      else { upload_error = r2.status; console.error("lendflow upload failed", r2.status); }
    }
    return res.status(200).json({ ok: true, application_id: id, uploaded, upload_error });
  } catch (e) {
    console.error("lendflow error", String(e.message || e));
    return res.status(e.message === "bad_file" ? 400 : 500).json({ ok: false, error: e.message === "bad_file" ? "bad_file" : "server_error" });
  }
};
