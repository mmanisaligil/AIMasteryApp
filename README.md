# AI Mastery App

AI Mastery App is a container-first prototype for QCI: microtransaction AI tiles with immutable ledger, verifiable receipts, and premium themes.

## Quickstart
```bash
docker compose up --build
```

- API: http://localhost:8000
- Web: http://localhost:5173

## Default Dev Credentials
- Email: `dev@aimastery.app`
- Password: `devpassword`

The frontend auto-logins with these credentials by default.

## Environment Variables
Copy `.env.example` and adjust as needed:

- `DATABASE_URL`
- `SECRET_KEY`
- `RECEIPT_HMAC_SECRET`
- `DEV_USER_EMAIL`
- `DEV_USER_PASSWORD`
- `STORE_FULL_INPUT=false` (store redacted inputs by default)
- `VITE_API_URL`
- `VITE_DEV_EMAIL`
- `VITE_DEV_PASSWORD`

## Migrations + Seed
```bash
docker compose up --build
# migrations + seed run automatically in the API entrypoint
```

## Pricing (cents)
- Email: 29
- Brief: 19 + 1 per 500 chars over 2000
- Meeting Follow-Up: 25
- Decision Memo: 29 + 1 per 500 chars over 2000
- Entity Resolver: 49 per 1000 rows (pro-rate), +19 if review mode

## API Examples
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"dev@aimastery.app","password":"devpassword"}'
```

```bash
curl -X POST http://localhost:8000/tiles/email/run \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"content":"İki cümle not"}'
```

```bash
curl -X POST http://localhost:8000/tiles/er/run \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"csv_text":"name,email_domain,city\nAnka Teknoloji A.S.,anka.com,Istanbul\n","use_case":"crm_dedup","review_mode":false}'
```

## Design Decisions
- **Redacted inputs** are stored by default for privacy. Enable `STORE_FULL_INPUT=true` only for local dev.
- **Dynamic ER profiles** control thresholds/weights without changing scoring logic.
- **Tiles are modular**: pricing + output logic are isolated in `api/app/services/tiles` for easy extension.

## Docs
- `docs/ROADMAP.md`
- `docs/RECEIPTS.md`
- `docs/THREATS.md`
