# Kodförbättraren

Analys och säker, inkrementell förbättring av befintliga kodprojekt i ZIP- eller GitHub/PR-läge. Baseline, regressionstest, projektspecifik verifiering och auktoritativ arbetsstatus styr nästa steg.

## Distributioner

Projektversion **1.5.0**, distributionsmotor **GPT Byggaren 1.7.1** (originalfiler installerade och versionslåsta i källprojektet). En gemensam profil i `gpt-project.yaml` bygger Chat, ChatGPT Plugin, Claude Projects, Claude Skills, Claude Plugin och OpenCode samt projekt-ZIP och en separat valfri Engine ZIP. Custom GPT är historiskt och byggs inte längre.

Tre domänskills bevaras: kodanalys, refaktorering och leverans-och-status. Claude Plugin har dessutom den genererade ingången `/kodforbattraren:start`. Alla distributionsnamn saknar gpt-prefix. Källor: `src/instructions/core.md` och `src/instructions/skills/`; den äldre samlingsinstruktionen används endast för regression av sektionsparitet.

## Bygg och verifiera

Med Python 3.12 och projektets beroenden:

```sh
python -m pip install -r requirements-ci.txt
PYTHONDONTWRITEBYTECODE=1 python scripts/verify_delivery.py --version 1.5.0
```

CI och release använder samma gate. Releaseversionen hämtas från taggen. ZIP-paketens integritet, resursisolering och Engine-smoke-test kontrolleras; livevärdar och semantisk modellparitet måste verifieras separat. Agent Workspace, PWA Preview och Browser Screenshot är fortsatt valfria.

Se [migrationsrapport](docs/migration-gpt-byggaren-1.7.1.md), [status](STATUS.md) och [runtimeparitet](docs/runtime-parity.md).
