<div align="center">

# 🚌 GSPNS API — Novi Sad Public Transport

**Unofficial, reverse-engineered documentation of the GSPNS (JGSP "Novi Sad") public transport API**

The same backend that powers the **NSmart** mobile app — now documented as a clean
OpenAPI 3.0.3 spec with live examples, sample responses and a full tutorial.

[![OpenAPI 3.0.3](https://img.shields.io/badge/OpenAPI-3.0.3-6BA81E)](openapi.yaml)
[![JSON](https://img.shields.io/badge/format-JSON-blue)](openapi.yaml)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](https://github.com/apollo4labs/gspns-api/pulls)

*Built for a university course · Not affiliated with GSPNS or BusLogic/NSmart*

</div>

---

## ✨ What is this?

JGSP "Novi Sad" (GSPNS) runs the public bus network of **Novi Sad, Serbia** (60+ lines,
450+ stations). Its digital services — the NSmart app, ticket machines, station displays —
talk to a JSON API at **`online.nsmart.rs`**. That API has no public documentation, so we
reverse-engineered it:

* 🔍 recovered the endpoints, auth model and API key from the public Android APK
* 🧪 verified every endpoint against the live API
* 📜 consolidated everything into `openapi.yaml` — a valid **OpenAPI 3.0.3** spec
* 🖥️ included a **Swagger UI** page so you can browse and test the API in your browser
* 📚 wrote a **step-by-step tutorial** (`TUTORIAL.md`) with real examples

> **What you can do with it:** query the full network (cities → stations → routes
> and lines), and inspect the ticketing backend — all from a simple `curl` call.

---

## 📁 Repository layout

| Path | What it is |
|---|---|
| [`openapi.yaml`](openapi.yaml) | ⭐ The OpenAPI 3.0.3 specification (the main deliverable) |
| [`index.html`](index.html) | Swagger UI page — browse & try the API in a browser |
| [`TUTORIAL.md`](TUTORIAL.md) | 📚 Step-by-step usage tutorial with code examples |
| [`docs/data-notes.md`](docs/data-notes.md) | Payload details for building a real client: line numbers, stop lists, placeholders |
| [`docs/timetables.md`](docs/timetables.md) | Scheduled departures — the official gspns.co.rs pages (not part of this API) |
| [`examples/`](examples) | Ready-to-run scripts (Python, Node.js) |
| [`samples/`](samples) | Raw responses captured from the live API |
| [`index.html`](index.html) | Swagger UI page (loads assets from CDN with local fallback) |

---

## 🚀 Quick start

### 1. Browse the docs (2 ways)

**Option A — local Swagger UI (recommended):**

```bash
git clone https://github.com/apollo4labs/gspns-api.git
cd gspns-api
python3 -m http.server 8080
# open http://localhost:8080
```

The page loads Swagger UI from a CDN automatically (with local fallback), so you only
need an internet connection for the UI itself — `openapi.yaml` is fully local.

**Option B — no installation:** paste `openapi.yaml` into
[editor.swagger.io](https://editor.swagger.io) — instant interactive docs.

### 2. Make your first call

```bash
# Full static network (no parameters — the server rejects query parameters with 403)
curl -s 'https://online.nsmart.rs/publicapi/v1/networkextended.php' \
  -H 'X-Api-Authentication: 4670f468049bbee2260' \
  | python3 -c 'import json,sys; d=json.load(sys.stdin); print(len(d["cities"]),"cities,",len(d["stations"]),"stations,",len(d["lines"]),"lines")'
```

That's it — you'll get the full network (cities, stations, lines). 🎉

> ⚠️ The old realtime endpoint (`/publicapi/v1/announcement/announcement.php`)
> now returns `403 Forbidden`. Live arrivals are no longer available from
> this API (the NSmart app uses a new unified v3 endpoint
> `/publicapi/v3/api.php`).

---

## 🔑 Authentication

Every request needs one header:

```
X-Api-Authentication: 4670f468049bbee2260
```

The key is **static and identical for every install** — it's compiled into the public
NSmart APK (`res/values/strings.xml` → `company_api_key`). Treat it as public knowledge,
not a secret. All endpoints in this repo include it in their OpenAPI `security` block.

---

## 🧭 Endpoints at a glance

| Method | Endpoint | Purpose |
|---|---|---|
| `GET`/`POST` | `/publicapi/v1/networkextended.php` | Full static network: cities, stations, line pairs (GET with no params; POST with form/JSON `action`) |
| *deprecated* | `/publicapi/v1/announcement/announcement.php` | ⚠️ Returns `403 Forbidden` (removed) |
| `POST` | `/publicapi/v1/rest_options/android_login.php` | Account actions (login, register, …) |
| *removed* | `/publicapi/v1/rest_options/android_additional_options.php` | Returns `404` |
| *removed* | `/publicapi/v1/rest_options/android_additional_settings.php` | Returns `404` |
| *removed* | `/publicapi/v1/rest_options/android_allsecure.php` | Returns `404` |
| *removed* | `/publicapi/v1/rest_options/android_add_or_connect_card.php` | Returns `404` |
| *removed* | `/publicapi/v1/rest_options/android_prepaid_cards_log_online.php` | Returns `404` |
| `POST` | `/api/api.php` | Legacy generic dispatcher (returns plain-text `ERROR_MISSING_PARAMETERS`) |
| `POST` | `/publicapi/v3/api.php` | ⭐ New unified dispatcher (from the NSmart 6.59 APK; requires `X-API-Integrity` for some operations) |

The endpoint that matters for transport data is **`networkextended.php`** (static).
The realtime endpoint was removed; the NSmart app now calls the unified
`/publicapi/v3/api.php` endpoint.

---

## 💡 Core concepts

* **City** — a municipality in the network. **Novi Sad = id `72`**, 454 stations.
* **Station** — a bus stop with a numeric `id` (e.g. `6532`) and coordinates.
* **Line** — a bus line, identified by its display code (e.g. `7A`); each line has an
  ordered station list (`all_stations[]`) and a title.

---

## 🧪 Example calls

### Full network (cities, stations, lines)

```bash
curl -s -X POST 'https://online.nsmart.rs/publicapi/v1/networkextended.php' \
  -H 'X-Api-Authentication: 4670f468049bbee2260' \
  -H 'Content-Type: application/json' \
  -d '{"action":"get_cities_extended"}'
```

### Find stations / lines near a point (from the network payload)

```bash
curl -s 'https://online.nsmart.rs/publicapi/v1/networkextended.php' \
  -H 'X-Api-Authentication: 4670f468049bbee2260' \
  | python3 -c 'import json,sys; net=json.load(sys.stdin); stations=[s for s in net["stations"] if abs(s["coordinates"]["latitude"]-45.25518)<0.02]; print(json.dumps(stations[:5], ensure_ascii=False, indent=1))'
```

More examples (Python, Node.js, JavaScript fetch) in the [tutorial](TUTORIAL.md) and
[`examples/`](examples).

---

## ⚠️ Known quirks (read before coding against it)

1. **The big network payload is fragile.** `networkextended.php` returns ~1.2 MB and the
   server frequently **corrupts/truncates the stream** mid-body (raw control characters,
   null-byte runs, dropped chunks). Always re-request on JSON parse failure — the official
   app does exactly that.
2. **`action` values are loose.** `get_cities_extended`, `get_network`, `get_trips` and
   `get_schedule` all return the same cities payload.
3. **Unknown station IDs** return `[{"success":false,"code":3}]` — not a 404.
4. **Coordinates arrive as strings** in the station data, but numbers inside nested
   objects in some payloads. Cast defensively (`parseFloat` / `float()`).
5. **Missing `action`** on the `rest_options/*` dispatchers returns a plain-text Serbian
   error (`POTREBAN JE PARAMETAR ACTION`), not JSON.
6. **`GET /publicapi/v1/networkextended.php?action=...`** returns `403 Forbidden` —
   the working GET variant takes no parameters.
7. **Realtime endpoints are gone:** `/publicapi/v1/announcement/announcement.php`
   returns `403`; the NSmart app uses `/publicapi/v3/api.php`
   (requires an `X-API-Integrity` App Check token for some operations).
8. **Registration is disabled** for JGSP Novi Sad: `action=register` →
   `{"success":false,"msg":"SIGNUP_FORM_NOT_CONFIGURED"}`.
9. **`networkextended.php` has more than `cities`** — flat `stations` and `lines` lists, where
   a line's `all_stations` is every leg concatenated. See [`docs/data-notes.md`](docs/data-notes.md).
10. **No timetables here.** Scheduled departures live on gspns.co.rs — see
    [`docs/timetables.md`](docs/timetables.md).

---

## 🔬 How it was reverse-engineered

1. **Find the app** — GSPNS's digital services run on **NSmart** (`buslogic.nsmartapp`).
2. **Extract endpoints & key** — `strings` over `classes*.dex` / `resources.arsc` revealed
   the REST paths; decompiling `SplashActivity` led to `company_api_key` in `strings.xml`.
3. **Probe the live API** — every discovered path was hit with the key; request formats and
   response schemas were mapped from real responses (see [`samples/`](samples)).
4. **Consolidate into OpenAPI 3.0.3** — validated with `swagger-cli` / `@redocly/cli`.

Credit: the APK-level groundwork was documented by the
[FmasterofU/NSmart-RE](https://github.com/FmasterofU/NSmart-RE) community project.

---

## 📖 Tutorial

The full beginner-to-intermediate tutorial is in **[`TUTORIAL.md`](TUTORIAL.md)** —
covers curl, Python and Node.js, the data model, error handling and a mini project idea.

---

## 🛡️ Ethics & fair use

* This is **unofficial** documentation for **educational purposes**. GSPNS publishes no
  third-party API policy, so please be a good citizen: low request rates, no bulk scraping,
  nothing beyond what a single user needs.
* The API key ships with the public app; nothing here bypasses security.
* **Do not use the account/wallet/payment endpoints** except for study — they touch real
  payment infrastructure.

---

## 📜 License

MIT — see [LICENSE](LICENSE). The API itself belongs to its operators, not us.

---

<div align="center">

⭐ **If this helped your project, star the repo!** · Issues & PRs welcome

*Made with ☕ and a lot of `curl` for a university course*

</div>