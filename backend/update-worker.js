// tidymint-update: the small service behind update.tidymint.app.
//
// /downloads: total number of Tidymint downloads: GitHub (all releases, live) plus downloads counted by other
// sites that host their own copy (plain-text variable EXTRA_DOWNLOADS, JSON like {"uptodown": 12}). Cached ~10 minutes.
//
// /version: the latest version number for the app's daily update check (copied from tidymint.app/version.txt).
// Each request adds one point to the Analytics Engine dataset bound as CHECKS: app name, app version and Darwin
// version from the User-Agent, and the country Cloudflare reports for the connection. When the person has turned on
// "Share usage statistics" the app adds a few short fields (see checkFields) and a random install number.
// From the release that opens sales the IP address of a check and of a usage report is kept with its point (Chú,
// 22/11/2026), three months like every point here (blob12). Before that none was stored: the public pages that say
// "your IP address is not stored" must change BEFORE this version of the Worker is deployed.
// Workers Logs and Logpush stay off for this Worker.
//
// /update?from=<version>: the Download button in the app. Counts the click and sends the browser to the zip of the latest release.
// /get?from=<version>&v=<version>: the app's one-click update downloading the zip (1.0.1). Counts it like a click
//   of the Download button (blob3 "inapp") and sends the download on to that version's Tidymint.zip on GitHub.
// /usage (POST): one small summary a day from apps that share usage statistics: how many times each tool was used.
//   From 1.0.1 it also carries counts split by the Mac's own day ("days": [{d: "2026-12-12", p: {...}, a: {...}, m: {...}}]): which pages were opened
//   (PAGE_KEYS) and what was done (ACT_KEYS), one "pages", one "acts" and one "more" point per day, with the install number and
//   no IP address.
// /totals: public totals for tidymint.app: space moved to the Trash (GB), cleans, downloads. See TOTALS below.
// /checks: public totals of the update checks for the last 24 hours and 7 days, by app version and macOS version.
// /stats/<name>: the daily report's tables (see STATS). Needs ?key= when the secret STATS_KEY is set.
// scheduled(): once an hour, notes the download count GitHub shows for each file of the newest releases.
// Reads go through the Analytics Engine SQL API with a read-only token kept as the secret ANALYTICS_TOKEN.
const REPO = "HaiTrung-Workspace/tidymint";
const TTL = 600;

function headers(origin) {
  const allowed = ["https://tidymint.app", "https://www.tidymint.app"];
  return {
    "Content-Type": "text/plain; charset=utf-8",
    "Cache-Control": "public, max-age=300",
    "Access-Control-Allow-Origin": allowed.includes(origin) ? origin : "https://tidymint.app",
    "Vary": "Origin",
  };
}

async function countDownloads(env) {
  const h = { "User-Agent": "tidymint-update", "Accept": "application/vnd.github+json" };
  if (env.GITHUB_TOKEN) h["Authorization"] = "Bearer " + env.GITHUB_TOKEN;
  let total = 0;
  for (let page = 1; page <= 5; page++) {
    const r = await fetch(`https://api.github.com/repos/${REPO}/releases?per_page=100&page=${page}`, { headers: h });
    if (!r.ok) throw new Error("github " + r.status);
    const list = await r.json();
    for (const rel of list) for (const a of rel.assets || []) total += a.download_count || 0;
    if (list.length < 100) break;
  }
  return total;
}

function extraDownloads(env) {
  try {
    const o = JSON.parse(env.EXTRA_DOWNLOADS || "{}");
    return Object.values(o).reduce((sum, v) => sum + (Number.isFinite(Number(v)) ? Math.max(0, Math.floor(Number(v))) : 0), 0);
  } catch (e) {
    return 0;
  }
}

// "Tidymint/0.3.8 CFNetwork/3896.200.61 Darwin/27.2.0" -> ["Tidymint", "0.3.8", "27.2.0"]; anything else -> null.
function parseUA(ua) {
  const m = /^([A-Za-z0-9 %]{1,40})\/(\d+(?:\.\d+){0,3}) .*Darwin\/(\d+(?:\.\d+){0,2})/.exec(ua || "");
  return m ? [m[1], m[2], m[3]] : null;
}

const SQL_ACCOUNT = "0049e7c1c829d724310a7fee8f129381";

async function sqlCounts(env, days) {
  const q = `SELECT blob2 AS version, blob3 AS darwin, SUM(_sample_interval) AS n FROM tidymint_checks ` +
            `WHERE timestamp > NOW() - INTERVAL '${days}' DAY AND blob1 = 'Tidymint' GROUP BY version, darwin ORDER BY n DESC LIMIT 200`;
  const r = await fetch(`https://api.cloudflare.com/client/v4/accounts/${SQL_ACCOUNT}/analytics_engine/sql`, {
    method: "POST", headers: { "Authorization": "Bearer " + env.ANALYTICS_TOKEN }, body: q,
  });
  if (!r.ok) throw new Error("sql " + r.status + " " + (await r.text()).replace(/[^\x20-\x7e]/g, " ").slice(0, 200));
  const data = (await r.json()).data || [];
  const out = { total: 0, by_version: {}, by_darwin: {} };
  for (const row of data) {
    const n = Number(row.n) || 0;
    out.total += n;
    out.by_version[row.version] = (out.by_version[row.version] || 0) + n;
    out.by_darwin[row.darwin] = (out.by_darwin[row.darwin] || 0) + n;
  }
  return out;
}

async function checks(env, ctx) {
  const cache = caches.default;
  const key = new Request("https://update.tidymint.app/checks");
  const hit = await cache.match(key);
  if (hit) return await hit.text();
  if (!env.ANALYTICS_TOKEN) throw new Error("no token");
  const body = JSON.stringify({ generated: new Date().toISOString(), last_24h: await sqlCounts(env, 1), last_7d: await sqlCounts(env, 7) });
  ctx.waitUntil(cache.put(key, new Response(body, { headers: { "Cache-Control": "public, max-age=" + TTL } })));
  return body;
}

async function sql(env, q) {
  const r = await fetch(`https://api.cloudflare.com/client/v4/accounts/${SQL_ACCOUNT}/analytics_engine/sql`, {
    method: "POST", headers: { "Authorization": "Bearer " + env.ANALYTICS_TOKEN }, body: q,
  });
  if (!r.ok) throw new Error("sql " + r.status + " " + (await r.text()).replace(/[^\x20-\x7e]/g, " ").slice(0, 200));
  return (await r.json()).data || [];
}

// What the daily report reads. Every table is a count per day (UTC) over the last 90 days (the dataset keeps 3 months).
// Data point layout, by blob1:
//   "Tidymint" (a check): blob2 version, blob3 Darwin, blob4 country, blob5 first check (1/0), blob6 days since
//     install (d0, d1, d7, d30, d90), blob7 window or background (w/b), blob8 language, blob9 tools switched on (Mintangle, Mintdrop, Mintbar, open at login, menu bar icon, then from the release that opens sales Mintclip and Downloads kept tidy), blob10 install number, blob11 kind of copy (0 free, 1 trial, 2 tools bought, 3 bundle bought), blob12 IP address, blob13 Full Disk Access granted (1/0, from 1.0.1), blob14 chip (a Apple silicon, x Intel, from 1.0.1), blob15 Accessibility granted (1/0), blob16 Screen Recording granted (1/0), blob17 theme, blob18 install updates on quit (1/0) (blob15-18 from 1.0.1)
//   "click": blob2 version the Download button was pressed in, blob3 "inapp" for the one-click update's download, blob4 country
//   "usage": blob2 version, blob3 Darwin, blob4 country, blob10 install number, double1.. in the order of USAGE_KEYS
//   "pages", "acts", "more" (from 1.0.1): blob2 version, blob3 Darwin, blob4 country, blob5 the Mac's day (YYYY-MM-DD), blob10
//     install number, double1.. in the order of PAGE_KEYS, ACT_KEYS or MORE_KEYS
//   "gh": blob2 release tag, blob3 file name, double1 the download count GitHub showed
const DAY = "toStartOfInterval(timestamp, INTERVAL '1' DAY)";
const D90 = "timestamp > NOW() - INTERVAL '90' DAY";
const USAGE_KEYS = ["opens", "cleans", "cleaned_mb", "uninstalls", "angle", "drop", "bar", "days", "clip", "sort", "intro", "intro_on"];   // new keys go at the end
// intro, intro_on (from 1.0.1): the Mint tools introduction was shown; how many tools were switched on from it.
// Per-day counts (from 1.0.1). At most 20 each (Analytics Engine: twenty doubles a point). New keys go at the end.
// PAGE_KEYS: a page of the main window was opened. ACT_KEYS: opens of the window, each kind of clean (one clean is one
// press of a Clean button that moved something), MB moved to the Trash, apps uninstalled, Undo, Empty Trash, the Mint
// tools, the Plus window shown and "See Plans" clicked.
const PAGE_KEYS = ["smart", "cleanup", "byapp", "large", "lens", "trash", "ignore", "cloud", "settings", "apps", "dupes", "startup", "stats", "contact", "menubar", "windows", "shelf", "organize", "clip"];
const ACT_KEYS = ["opens", "clean_smart", "clean_junk", "clean_large", "clean_lens", "clean_dupes", "clean_byapp", "clean_apps", "clean_cloud", "cleaned_mb", "uninstalls", "undo", "empty_trash", "angle", "drop", "bar", "clip", "sort", "plus_view", "buy_click"];
// MORE_KEYS: a scan finished on each page; how much the junk scan found (under 1 GB, 1 to 10 GB, over 10 GB); minutes the
// main window was open with Tidymint in front; items a clean could not move; Finder scripts that failed.
const MORE_KEYS = ["scan_smart", "scan_cleanup", "scan_large", "scan_lens", "scan_dupes", "scan_byapp", "scan_apps", "scan_cloud", "scan_startup", "found_lt1", "found_1_10", "found_gt10", "win_min", "refused", "finder_err",
  "refused_perm", "refused_safe", "refused_gone", "refused_other"];   // from 1.0.2 (09/12/2026): "refused" by reason, double16-19
const sumKeys = (keys) => keys.map((k, i) => `SUM(_sample_interval * double${i + 1}) AS ${k}`).join(", ");
const D7 = "timestamp > NOW() - INTERVAL '7' DAY";
const D35 = "timestamp > NOW() - INTERVAL '35' DAY";   // a Mac's day can reach the server up to 14 days late
const STATS = {
  "checks-daily": `SELECT ${DAY} AS day, blob2 AS version, blob3 AS darwin, SUM(_sample_interval) AS n FROM tidymint_checks WHERE ${D90} AND blob1 = 'Tidymint' GROUP BY day, version, darwin ORDER BY day`,
  "checks-country": `SELECT ${DAY} AS day, blob4 AS country, SUM(_sample_interval) AS n FROM tidymint_checks WHERE ${D90} AND blob1 = 'Tidymint' GROUP BY day, country ORDER BY day`,
  "checks-hour": `SELECT toHour(timestamp) AS hour_utc, SUM(_sample_interval) AS n FROM tidymint_checks WHERE timestamp > NOW() - INTERVAL '30' DAY AND blob1 = 'Tidymint' GROUP BY hour_utc ORDER BY hour_utc`,
  "cohort": `SELECT ${DAY} AS day, blob2 AS version, blob5 AS first, blob6 AS age, blob7 AS source, blob8 AS lang, SUM(_sample_interval) AS n FROM tidymint_checks WHERE ${D90} AND blob1 = 'Tidymint' AND blob6 != '' GROUP BY day, version, first, age, source, lang ORDER BY day`,
  "tools": `SELECT ${DAY} AS day, blob9 AS tools, SUM(_sample_interval) AS n FROM tidymint_checks WHERE ${D90} AND blob1 = 'Tidymint' AND blob9 != '' GROUP BY day, tools ORDER BY day`,
  "machines-day": `SELECT ${DAY} AS day, count(DISTINCT blob10) AS machines FROM tidymint_checks WHERE ${D90} AND blob1 = 'Tidymint' AND blob10 != '' GROUP BY day ORDER BY day`,
  "machines-week": `SELECT toStartOfWeek(timestamp) AS week, count(DISTINCT blob10) AS machines FROM tidymint_checks WHERE ${D90} AND blob1 = 'Tidymint' AND blob10 != '' GROUP BY week ORDER BY week`,
  "machines-month": `SELECT toStartOfMonth(timestamp) AS month, count(DISTINCT blob10) AS machines FROM tidymint_checks WHERE ${D90} AND blob1 = 'Tidymint' AND blob10 != '' GROUP BY month ORDER BY month`,
  // Copies in use by kind (from the release that opens sales): blob11 "0" free, "1" in the trial, "2" one or more tools
  // bought, "3" the bundle bought; "" a release before it. One copy is one install number, so this counts Macs, not checks.
  "plans-week": `SELECT toStartOfWeek(timestamp) AS week, blob11 AS plan, count(DISTINCT blob10) AS machines FROM tidymint_checks WHERE ${D90} AND blob1 = 'Tidymint' AND blob10 != '' GROUP BY week, plan ORDER BY week`,
  // The same count by day and version, for the morning report (23/11/2026): how many copies of each release are
  // free, in the trial or paid. A copy shows the kind it had at its check of that day.
  "plans-day": `SELECT ${DAY} AS day, blob2 AS version, blob11 AS plan, count(DISTINCT blob10) AS machines FROM tidymint_checks WHERE ${D90} AND blob1 = 'Tidymint' AND blob10 != '' GROUP BY day, version, plan ORDER BY day`,
  // The licence Worker's own dataset (tidymint_license; layout in backend/license/license-worker.js, count()). Totals
  // only: no key id, no machine hash and no address leaves in these tables.
  //   trials-day: trial requests by outcome ("started": a Mac began its trial that day; "had": it asked again).
  //   keys-day: key requests by action and outcome ("confirm"/"added": a Mac was added to a key).
  //   keys-added-day: Macs added to a key, by product and whole days since that Mac's trial began ("none": never tried).
  "trials-day": `SELECT ${DAY} AS day, blob2 AS action, blob3 AS outcome, SUM(_sample_interval) AS n, count(DISTINCT blob6) AS machines FROM tidymint_license WHERE ${D90} AND blob1 = 'license' AND (blob2 = 'trial/start' OR blob2 = 'trial/status') GROUP BY day, action, outcome ORDER BY day`,
  "keys-day": `SELECT ${DAY} AS day, blob2 AS action, blob3 AS outcome, SUM(_sample_interval) AS n, count(DISTINCT blob5) AS keys, count(DISTINCT blob6) AS machines FROM tidymint_license WHERE ${D90} AND blob1 = 'license' AND blob2 != 'trial/start' AND blob2 != 'trial/status' GROUP BY day, action, outcome ORDER BY day`,
  "keys-added-day": `SELECT ${DAY} AS day, blob3 AS product, blob4 AS days_since_trial, SUM(_sample_interval) AS n FROM tidymint_license WHERE ${D90} AND blob1 = 'funnel' AND blob2 = 'trial_to_key' GROUP BY day, product, days_since_trial ORDER BY day`,
  // clicks: the Download button only. The one-click update's downloads (blob3 "inapp", mostly started by the app in
  // the background, and again after a failed try) have their own table, or they would pass for people pressing Download.
  "clicks": `SELECT ${DAY} AS day, blob2 AS version, SUM(_sample_interval) AS n FROM tidymint_checks WHERE ${D90} AND blob1 = 'click' AND blob3 != 'inapp' GROUP BY day, version ORDER BY day`,
  "clicks-inapp": `SELECT ${DAY} AS day, blob2 AS version, SUM(_sample_interval) AS n FROM tidymint_checks WHERE ${D90} AND blob1 = 'click' AND blob3 = 'inapp' GROUP BY day, version ORDER BY day`,
  "usage": `SELECT ${DAY} AS day, blob2 AS version, SUM(_sample_interval) AS reports, ` +
           USAGE_KEYS.map((k, i) => `SUM(double${i + 1}) AS ${k}`).join(", ") +
           ` FROM tidymint_checks WHERE ${D90} AND blob1 = 'usage' GROUP BY day, version ORDER BY day`,
  // One row per copy of the app (install number) over the 90 days the dataset keeps: when it was first and last seen,
  // on how many days it checked, and what it had at its latest check. No IP address. (04/12/2026)
  "machines": `SELECT blob10 AS id, min(timestamp) AS first_seen, max(timestamp) AS last_seen, count(DISTINCT ${DAY}) AS active_days, ` +
              `SUM(_sample_interval) AS checks, countIf(blob5 = '1') AS first_reports, argMax(blob2, timestamp) AS version, argMax(blob11, timestamp) AS plan, ` +
              `argMax(blob9, timestamp) AS tools, argMax(blob8, timestamp) AS lang, argMax(blob4, timestamp) AS country, ` +
              `argMax(blob13, timestamp) AS fda, argMax(blob14, timestamp) AS cpu, argMax(blob15, timestamp) AS ax, ` +
              `argMax(blob16, timestamp) AS sr, argMax(blob17, timestamp) AS theme, argMax(blob18, timestamp) AS auto_update ` +
              `FROM tidymint_checks WHERE ${D90} AND blob1 = 'Tidymint' AND blob10 != '' GROUP BY id ORDER BY first_seen`,
  // The last 7 days, one row per copy and day (UTC): what it had at that day's check. For the archive on the Mac.
  "machine-days": `SELECT ${DAY} AS day, blob10 AS id, argMax(blob2, timestamp) AS version, argMax(blob11, timestamp) AS plan, ` +
                  `argMax(blob9, timestamp) AS tools, argMax(blob6, timestamp) AS age, argMax(blob7, timestamp) AS source, ` +
                  `argMax(blob8, timestamp) AS lang, argMax(blob4, timestamp) AS country, argMax(blob13, timestamp) AS fda, ` +
                  `argMax(blob14, timestamp) AS cpu, argMax(blob15, timestamp) AS ax, argMax(blob16, timestamp) AS sr, ` +
                  `argMax(blob17, timestamp) AS theme, argMax(blob18, timestamp) AS auto_update, SUM(_sample_interval) AS checks ` +
                  `FROM tidymint_checks WHERE ${D7} AND blob1 = 'Tidymint' AND blob10 != '' GROUP BY day, id ORDER BY day`,
  // Per-day counts (from 1.0.1), by the Mac's own day (blob5). "-machine": one row per copy and day, sent in the last 35
  // days (a day can arrive in several reports, up to 14 days apart); "-day": totals per day and version, with how many
  // copies did it.
  "pages-machine": `SELECT blob5 AS day, blob10 AS id, argMax(blob2, timestamp) AS version, ${sumKeys(PAGE_KEYS)} FROM tidymint_checks WHERE ${D35} AND blob1 = 'pages' GROUP BY day, id ORDER BY day`,
  "acts-machine": `SELECT blob5 AS day, blob10 AS id, argMax(blob2, timestamp) AS version, ${sumKeys(ACT_KEYS)} FROM tidymint_checks WHERE ${D35} AND blob1 = 'acts' GROUP BY day, id ORDER BY day`,
  "more-machine": `SELECT blob5 AS day, blob10 AS id, argMax(blob2, timestamp) AS version, ${sumKeys(MORE_KEYS)} FROM tidymint_checks WHERE ${D35} AND blob1 = 'more' GROUP BY day, id ORDER BY day`,
  "more-day": `SELECT blob5 AS day, blob2 AS version, count(DISTINCT blob10) AS machines, ${sumKeys(MORE_KEYS)} FROM tidymint_checks WHERE ${D90} AND blob1 = 'more' GROUP BY day, version ORDER BY day`,
  "pages-day": `SELECT blob5 AS day, blob2 AS version, count(DISTINCT blob10) AS machines, ${sumKeys(PAGE_KEYS)} FROM tidymint_checks WHERE ${D90} AND blob1 = 'pages' GROUP BY day, version ORDER BY day`,
  "acts-day": `SELECT blob5 AS day, blob2 AS version, count(DISTINCT blob10) AS machines, ${sumKeys(ACT_KEYS)} FROM tidymint_checks WHERE ${D90} AND blob1 = 'acts' GROUP BY day, version ORDER BY day`,
  "gh": `SELECT toStartOfInterval(timestamp, INTERVAL '1' HOUR) AS hour, blob2 AS tag, blob3 AS file, max(double1) AS downloads FROM tidymint_checks WHERE timestamp > NOW() - INTERVAL '30' DAY AND blob1 = 'gh' GROUP BY hour, tag, file ORDER BY hour`,
};

async function stat(env, ctx, name) {
  const cache = caches.default;
  const key = new Request("https://update.tidymint.app/stats/" + name);
  const hit = await cache.match(key);
  if (hit) return await hit.text();
  if (!env.ANALYTICS_TOKEN) throw new Error("no token");
  const body = JSON.stringify({ generated: new Date().toISOString(), name, rows: await sql(env, STATS[name] + " LIMIT 10000") });
  ctx.waitUntil(cache.put(key, new Response(body, { headers: { "Cache-Control": "public, max-age=1800" } })));
  return body;
}

// The few extra fields of a check from an app that shares usage statistics. Each has one fixed shape; anything else is dropped.
function checkFields(q) {
  const pick = (k, re) => { const v = q.get(k) || ""; return re.test(v) ? v : ""; };
  return [pick("f", /^[01]$/), pick("a", /^d(0|1|7|30|90)$/), pick("s", /^[wb]$/), pick("l", /^[a-z]{2}$/),
          pick("t", /^[01]{1,12}$/), pick("i", /^[0-9a-f]{32}$/), pick("p", /^[0-3]$/),
          pick("fda", /^[01]$/), pick("cpu", /^[ax]$/), pick("ax", /^[01]$/), pick("sr", /^[01]$/),
          pick("th", /^[a-z]{2,12}$/), pick("au", /^[01]$/)];
}

async function usage(request, env) {
  const p = parseUA(request.headers.get("User-Agent"));
  if (!p || !env.CHECKS) return;
  const text = await request.text();
  if (text.length > 16000) return;
  const j = JSON.parse(text);
  const id = /^[0-9a-f]{32}$/.test(String(j.i || "")) ? String(j.i) : "";
  const num = (o, k) => { const n = Number(o && o[k]); return Number.isFinite(n) ? Math.min(Math.max(0, Math.floor(n)), 1e7) : 0; };
  const nums = USAGE_KEYS.map(k => num(j.d, k));
  // Every point of a report has its own index (08/12/2026). Analytics Engine samples at write time when points come
  // fast into one index. With the install number as the index of them all, a report of four points or more, a second
  // after its check, was sampled: one point kept with _sample_interval 2 or 3, so every table doubled or tripled it,
  // and the others dropped (9 of the 20 reports of 1.0.1 from 02/12 to 07/12; raw rows read on 08/12/2026). The check
  // keeps the install number as its index; no query reads the index, they all filter on blob10.
  env.CHECKS.writeDataPoint({ blobs: ["usage", p[1], p[2], country(request), "", "", "", "", "", id, "", ipOf(request)], doubles: nums, indexes: [(id || p[1]) + "/usage"] });
  // Per-day counts (from 1.0.1): only with an install number, only days from the last 30, at most 14 of them.
  if (!id || !Array.isArray(j.days)) return;
  const now = Date.now();
  for (const day of j.days.slice(0, 14)) {
    const d = String(day && day.d || "");
    if (!/^\d{4}-\d{2}-\d{2}$/.test(d)) continue;
    const t = Date.parse(d + "T00:00:00Z");
    if (!(t > now - 31 * 86400e3 && t < now + 2 * 86400e3)) continue;
    for (const [kind, keys, part] of [["pages", PAGE_KEYS, day.p], ["acts", ACT_KEYS, day.a], ["more", MORE_KEYS, day.m]]) {
      const v = keys.map(k => num(part, k));
      if (v.some(n => n > 0)) env.CHECKS.writeDataPoint({ blobs: [kind, p[1], p[2], country(request), d, "", "", "", "", id], doubles: v, indexes: [id + "/" + kind + "/" + d] });   // 49 bytes, the limit is 96
    }
  }
}

// The address a request came from. Cloudflare's header reference (read 22/11/2026) gives CF-Connecting-IP as the
// client address and CF-Connecting-IPv6 as the real IPv6 one under Pseudo IPv4; it does not say outright that a Worker
// receives them, so this is empty when neither is there. TO CHECK on the deployed Worker.
function ipOf(request) {
  const ip = String(request.headers.get("CF-Connecting-IPv6") || request.headers.get("CF-Connecting-IP") || "").slice(0, 45);
  return /^[0-9a-fA-F:.]{3,45}$/.test(ip) ? ip : "";
}

function country(request) { const c = request.cf && request.cf.country; return /^[A-Z0-9]{2}$/.test(String(c || "")) ? String(c) : ""; }

// Hourly: the download count of each file of the six newest releases, plus the total of all of them.
// Each point has its own index: with one shared index only some of the points of a run could be read back (19/11/2026).
async function snapshot(env) {
  if (!env.CHECKS) return;
  const h = { "User-Agent": "tidymint-update", "Accept": "application/vnd.github+json" };
  if (env.GITHUB_TOKEN) h["Authorization"] = "Bearer " + env.GITHUB_TOKEN;
  const r = await fetch(`https://api.github.com/repos/${REPO}/releases?per_page=100`, { headers: h });
  if (!r.ok) throw new Error("github " + r.status);
  const list = await r.json();
  let total = 0;
  list.forEach((rel, i) => {
    for (const a of rel.assets || []) {
      total += a.download_count || 0;
      if (i < 6) env.CHECKS.writeDataPoint({ blobs: ["gh", String(rel.tag_name).slice(0, 40), String(a.name).slice(0, 80)], doubles: [a.download_count || 0], indexes: [("gh/" + rel.tag_name + "/" + a.name).slice(0, 90)] });
    }
  });
  env.CHECKS.writeDataPoint({ blobs: ["gh", "all", "all"], doubles: [total], indexes: ["gh/all"] });
}

// TOTALS (Chú, 10/12/2026). Copies before 1.0.0 sent no counts, so the time before 22/11/2026 is an estimate, fixed
// once: the space and cleans that the "usage" reports of 22/11–10/12/2026 add up to (514.3 GB, 192 cleans; test
// version 9.9.9 left out) per download of the same span (GitHub 764 on 22/11 00:00 UTC, 1053 on 10/12 14:00 UTC:
// 289), times the 764 downloads before it. Plus the developer's own Mac, which does not report (about 16 GB, 25 cleans,
// read from its activity log). From 22/11/2026 the real counts add up. The space is what was moved to the Trash: a clean
// that was undone still counts. Analytics Engine keeps three months, so once an hour (scheduled) a "tot" point carries
// the running total up to two hours ago (double1 MB, double2 cleans, double3 that moment in Unix seconds); /totals adds
// the reports after it. With no "tot" point in the last 80 days it starts again from 22/11/2026.
const TOTALS = { estMB: 1359666, estCleans: 508, ownMB: 16000, ownCleans: 25, start: Date.UTC(2026, 10, 22) / 1000 };
const notTest = "blob1 = 'usage' AND blob2 != '9.9.9'";

async function usageBetween(env, from, to) {
  const d = await sql(env, `SELECT SUM(_sample_interval * double3) AS mb, SUM(_sample_interval * double2) AS cl FROM tidymint_checks ` +
    `WHERE ${notTest} AND toUnixTimestamp(timestamp) > ${Math.floor(from)}` + (to ? ` AND toUnixTimestamp(timestamp) <= ${Math.floor(to)}` : ""));
  return { mb: Number(d[0] && d[0].mb) || 0, cl: Number(d[0] && d[0].cl) || 0 };
}

async function lastTotal(env) {
  const d = await sql(env, "SELECT argMax(double1, timestamp) AS mb, argMax(double2, timestamp) AS cl, argMax(double3, timestamp) AS q, " +
    "count() AS n FROM tidymint_checks WHERE blob1 = 'tot' AND timestamp > NOW() - INTERVAL '80' DAY");
  const r = d[0] || {};
  return Number(r.n) > 0 && Number(r.q) > 0 ? { mb: Number(r.mb) || 0, cl: Number(r.cl) || 0, q: Number(r.q) } : { mb: 0, cl: 0, q: TOTALS.start };
}

// Hourly: moves the running total forward to two hours ago (reports can take a moment to show in queries).
async function rollTotals(env) {
  if (!env.CHECKS || !env.ANALYTICS_TOKEN) return;
  const last = await lastTotal(env);
  const to = Date.now() / 1000 - 7200;
  if (to <= last.q) return;
  const add = await usageBetween(env, last.q, to);
  env.CHECKS.writeDataPoint({ blobs: ["tot"], doubles: [last.mb + add.mb, last.cl + add.cl, Math.floor(to)], indexes: ["tot"] });
}

async function totals(env, ctx) {
  const cache = caches.default;
  const key = new Request("https://update.tidymint.app/totals");
  const hit = await cache.match(key);
  if (hit) return await hit.text();
  if (!env.ANALYTICS_TOKEN) throw new Error("no token");
  const last = await lastTotal(env);
  const add = await usageBetween(env, last.q, 0);
  const mb = TOTALS.estMB + TOTALS.ownMB + last.mb + add.mb, cl = TOTALS.estCleans + TOTALS.ownCleans + last.cl + add.cl;
  const body = JSON.stringify({ gb: Math.round(mb / 1000), cleans: Math.round(cl), downloads: (await countDownloads(env)) + extraDownloads(env),
    estimated_before: "2026-11-22", generated: new Date().toISOString() });
  ctx.waitUntil(cache.put(key, new Response(body, { headers: { "Cache-Control": "public, max-age=" + TTL } })));
  return body;
}

async function latestVersion(ctx) {
  const cache = caches.default;
  const key = new Request("https://update.tidymint.app/version");
  const hit = await cache.match(key);
  if (hit) return await hit.text();
  const r = await fetch("https://tidymint.app/version.txt", { cf: { cacheTtl: TTL } });
  const v = (await r.text()).trim();
  if (!r.ok || !/^v?\d+(\.\d+){1,3}$/.test(v)) throw new Error("version " + r.status);
  ctx.waitUntil(cache.put(key, new Response(v, { headers: { "Cache-Control": "public, max-age=" + TTL } })));
  return v;
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    const origin = request.headers.get("Origin") || "";
    if (url.pathname === "/version") {
      const p = parseUA(request.headers.get("User-Agent"));
      if (p && env.CHECKS) {
        const x = checkFields(url.searchParams);
        try { env.CHECKS.writeDataPoint({ blobs: [p[0], p[1], p[2], country(request), ...x.slice(0, 7), ipOf(request), ...x.slice(7)], doubles: [1], indexes: [x[5] || p[1]] }); } catch (e) {}
      }
      try {
        return new Response(await latestVersion(ctx), { headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store" } });
      } catch (e) {
        return new Response("unavailable", { status: 503, headers: { "Content-Type": "text/plain; charset=utf-8" } });
      }
    }
    if (url.pathname === "/update") {
      const from = url.searchParams.get("from") || "";
      if (env.CHECKS && /^\d+(\.\d+){1,3}$/.test(from)) {
        try { env.CHECKS.writeDataPoint({ blobs: ["click", from, "", country(request)], doubles: [1], indexes: ["click"] }); } catch (e) {}
      }
      // Straight to the zip of the newest version (Chú, 26/11/2026: one page less for someone updating by hand). By
      // version number, not releases/latest/download, which can still serve the previous zip for a minute or two after a
      // release; version.txt only changes once the release is public and its zip downloads. GitHub still counts the
      // download. Without a version: the release page, as before.
      let to = `https://github.com/${REPO}/releases/latest`;
      try { to = `https://github.com/${REPO}/releases/download/v${(await latestVersion(ctx)).replace(/^v/i, "")}/Tidymint.zip`; } catch (e) {}
      return new Response(null, { status: 302, headers: { "Location": to, "Cache-Control": "no-store" } });
    }
    if (url.pathname === "/get") {
      const from = url.searchParams.get("from") || "", v = url.searchParams.get("v") || "";
      if (env.CHECKS && /^\d+(\.\d+){1,3}$/.test(from)) {
        try { env.CHECKS.writeDataPoint({ blobs: ["click", from, "inapp", country(request)], doubles: [1], indexes: ["click"] }); } catch (e) {}
      }
      const to = /^\d+(\.\d+){1,3}$/.test(v) ? `https://github.com/${REPO}/releases/download/v${v}/Tidymint.zip`
                                               : `https://github.com/${REPO}/releases/latest`;
      return new Response(null, { status: 302, headers: { "Location": to, "Cache-Control": "no-store" } });
    }
    if (url.pathname === "/usage" && request.method === "POST") {
      try { await usage(request, env); } catch (e) {}
      return new Response("ok", { headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store" } });
    }
    if (url.pathname.startsWith("/stats/")) {
      const name = url.pathname.slice(7);
      const jh = { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" };
      if (!STATS[name]) return new Response("Not found", { status: 404 });
      if (env.STATS_KEY && url.searchParams.get("key") !== env.STATS_KEY) return new Response("Not found", { status: 404 });
      try { return new Response(await stat(env, ctx, name), { headers: jh }); }
      catch (e) { return new Response(JSON.stringify({ error: String(e && e.message || "error") }), { status: 503, headers: jh }); }
    }
    if (url.pathname === "/checks") {
      const jh = { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "public, max-age=300" };
      try { return new Response(await checks(env, ctx), { headers: jh }); }
      catch (e) { return new Response(JSON.stringify({ error: String(e && e.message || "error") }), { status: 503, headers: jh }); }
    }
    if (url.pathname === "/totals") {
      const jh = { ...headers(origin), "Content-Type": "application/json; charset=utf-8" };
      try { return new Response(await totals(env, ctx), { headers: jh }); }
      catch (e) { return new Response(JSON.stringify({ error: String(e && e.message || "error") }), { status: 503, headers: jh }); }
    }
    if (url.pathname !== "/downloads") return new Response("Not found", { status: 404 });
    const cache = caches.default;
    const key = new Request("https://update.tidymint.app/downloads");
    const hit = await cache.match(key);
    if (hit) return new Response(await hit.text(), { headers: headers(origin) });
    try {
      const body = String((await countDownloads(env)) + extraDownloads(env));
      ctx.waitUntil(cache.put(key, new Response(body, { headers: { "Cache-Control": "public, max-age=" + TTL } })));
      return new Response(body, { headers: headers(origin) });
    } catch (e) {
      return new Response(String(e && e.message || "error"), { status: 503, headers: headers(origin) });
    }
  },
  async scheduled(event, env, ctx) {
    ctx.waitUntil(snapshot(env).catch(() => {}));
    ctx.waitUntil(rollTotals(env).catch(() => {}));
  },
};
