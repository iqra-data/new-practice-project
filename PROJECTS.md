# Small Python practice projects

These examples are intentionally small and use only Python 3.10+ standard-library modules.

## 1. Personal Finance Spending Analytics

Add expenses to a local CSV and print category totals:

```bash
python -m projects.personal_finance_spending_analytics --file /tmp/expenses.csv add Food 12.50
python -m projects.personal_finance_spending_analytics --file /tmp/expenses.csv summary
```

The tracker validates positive finite amounts, but it does not support currency conversion or concurrent file updates.

## 2. Document Text Frequency Analytics

```bash
python -m projects.document_text_frequency_analytics PROJECTS.md
```

Reports character, line, word and unique-word counts, plus frequent words.

## 3. Secure Credential and Token Demo (educational only)

```bash
python -m projects.secure_credential_and_token_demo
```

**Components:** `hash_password` salts and hashes a password with PBKDF2-HMAC-SHA256; `verify_password` compares the derived value in constant time; `issue_token` signs a base64url-encoded JSON payload with HMAC-SHA256; `validate_token` checks the signature and expiry before returning the subject.

**Illustrative request flow:** A hypothetical login endpoint receives a password over HTTPS; the server looks up a saved password hash, verifies the password, and issues a short-lived signed token. A hypothetical protected endpoint receives the token, verifies its HMAC and expiration, and only then considers authorizing the requested resource. No HTTP endpoints or storage back end are implemented here.

**Credentials and tokens:** Never commit passwords or HMAC keys. Generate keys with `secrets.token_bytes(32)`, load production secrets from a secret manager, and rotate them. Store only salted password hashes, never plaintext passwords. Tokens contain a readable (not encrypted) subject and expiry, so never put secrets in their payload. Never log tokens; use HTTPS, short expirations, key rotation, revocation strategies and appropriate secure cookie handling where applicable. This demo does **not** implement CSRF defenses, secure cookies, account lockout, password reset, rate limiting, replay protection, refresh tokens, role checks or production-grade session management. Prefer mature maintained libraries and identity providers for actual deployments.

This custom HMAC token is **not a JWT** and should not be used as a drop-in replacement for a standard authentication protocol.

## Tests

```bash
python -m unittest discover -s tests -v
```

Local expense files, secrets and virtual environments should not be committed.
