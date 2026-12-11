// Runs the update Worker (update-worker.js) on this Mac with a fake Analytics Engine, for the app's
// `--selftest usage-days`. `node backend/update-dev-server.mjs [port]`; nothing is written to disk or sent anywhere.
// Test hooks: GET /fake/points (every data point written, as JSON); POST /fake/fail (the next /usage answers 500 and
// writes nothing); POST /fake/slow (the next /usage is written, and answered 2 seconds late); POST /fake/reset (forget
// everything).
import http from "node:http";
import worker from "./update-worker.js";

const port = Number(process.argv[2] || 8788);
let points = [], failNext = false, slowNext = false;
const env = { CHECKS: { writeDataPoint: p => points.push(p) } };
globalThis.caches = { default: { match: async () => null, put: async () => {} } };
globalThis.fetch = async () => new Response("9.9.9");   // the version the fake website gives
const ctx = { waitUntil() {} };

http.createServer(async (req, res) => {
  let body = ""; for await (const c of req) body += c;
  if (req.url === "/fake/points") { res.setHeader("Content-Type", "application/json"); res.end(JSON.stringify(points)); return; }
  if (req.url === "/fake/fail") { failNext = true; res.end("ok"); return; }
  if (req.url === "/fake/slow") { slowNext = true; res.end("ok"); return; }
  if (req.url === "/fake/reset") { points = []; failNext = false; slowNext = false; res.end("ok"); return; }
  if (req.url === "/usage" && failNext) { failNext = false; res.statusCode = 500; res.end("down"); return; }
  const headers = { "User-Agent": req.headers["user-agent"] || "", "CF-Connecting-IP": "127.0.0.1" };
  const out = await worker.fetch(new Request("http://127.0.0.1:" + port + req.url,
    { method: req.method, headers, body: req.method === "POST" ? body : undefined }), env, ctx);
  if (req.url === "/usage" && slowNext) { slowNext = false; await new Promise(r => setTimeout(r, 2000)); }
  res.statusCode = out.status; res.end(await out.text());
}).listen(port, "127.0.0.1", () => console.log("update dev server on http://127.0.0.1:" + port));
