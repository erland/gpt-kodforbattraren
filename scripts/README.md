# Scripts

Här placeras deterministiska hjälpscript för validering, status, paketering och distribution. Scripts ska komplettera GPT-beteendet, inte ersätta canonical instruktionen.

- `zip_workspace.py` – säker ZIP-inspektion/uppackning, source manifest och komplett paketering.
- `zip_work_status.py` – initiering/uppdatering av återupptagningsbar ZIP-status.

- `verify_delivery.py` – gemensam gate för CI och release.
- `build_distributions.py`, validatorer i `scripts/` och `lib/` – originalmotor 1.7.1, låst i `canonical/builder-lock.json`.
- `selftest.py` – paketerad valfri domänmotors integritets- och beslutstest.
