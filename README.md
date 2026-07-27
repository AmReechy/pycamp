# PyCamp — Python Holiday Coaching Website

A Django REST Framework backend + Vue 3 (SFC) / Tailwind CSS frontend for a
6-week online Python coaching program.

```
pycamp/
├── backend/     Django + DRF API (registration + resources)
└── frontend/    Vue 3 + Vite + Tailwind CSS website
```

## 1. Backend setup (Django)

Requires Python 3.10+.

```bash
cd backend
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env               # then edit values if needed
python manage.py migrate
python manage.py createsuperuser   # this is your admin account
python manage.py runserver
```

The API is now at `http://127.0.0.1:8000/api/`, and the admin panel (used
to view registrations and add resources) is at `http://127.0.0.1:8000/admin/`.

**Key endpoints**
| Method | URL | Purpose |
|---|---|---|
| `POST` | `/api/register/` | Public — submit the registration form |
| `GET` | `/api/resources/` | Public — list published resources |
| `GET` | `/api/resources/?type=VIDEO` | Filter resources by type (`VIDEO`, `RECORDING`, `IMAGE`, `NOTE`, `LINK`) |

Registrations and resources are both managed from `/admin/`:
- **Registrations**: view/search every submission, mark status as
  Pending / Confirmed / Waitlisted.
- **Resources**: only staff/admin accounts can add a resource (there is no
  public "add" button anywhere on the site) — go to **Resources** in the
  admin, click **Add**, pick a type, and optionally give it a title, a
  YouTube/Meet/other URL, or upload a file (image or document). Untick
  "Is published" to hide something without deleting it.

The database defaults to SQLite so it runs with zero extra setup. If you'd
rather use Postgres (matching your other projects), install `psycopg[binary]`
and update the `DATABASES` block in `pycamp/settings.py`.

## 2. Frontend setup (Vue 3 + Vite + Tailwind)

Requires Node.js 18+.

```bash
cd frontend
npm install
cp .env.example .env    # edit VITE_API_BASE_URL if your API isn't on :8000
npm run dev
```

The site runs at `http://localhost:5173`. Make sure the backend is running
too, since the Register and Resources pages both call the API.

For production: `npm run build` outputs static files to `frontend/dist/`,
which you can serve from Nginx, Vercel, Netlify, or Django's own static
files (whatever matches how you deploy your other projects).

## 3. What to customize before launch

Everything below is placeholder content, clearly marked in the code so it's
easy to find and change:

- **`frontend/src/views/HomeView.vue`** — dates, class time, fee, WhatsApp
  copy, and all homepage text.
- **`frontend/src/views/CurriculumView.vue`** — the 12-module curriculum;
  adjust wording, pacing, or add/remove topics freely.
- **`frontend/src/components/WhatsAppFloat.vue`** and **`FooterBar.vue`** —
  the WhatsApp number is already wired to **+234 902 669 6722**; update the
  contact email placeholder.
- **Fee & payment flow** — the register form only collects interest; it
  doesn't take payment. The plan is you follow up with confirmed students via
  the parent's phone number. Wire up Paystack/Flutterwave later if you'd
  rather collect payment on submission.

## 4. CORS / environment notes

- Backend `.env`: `CORS_ALLOWED_ORIGINS` must include whatever origin your
  frontend is served from (defaults to the Vite dev server).
- Frontend `.env`: `VITE_API_BASE_URL` must point at your backend's `/api/`.

That's it — both halves run independently, so you can develop, redeploy, or
scale them separately.
