# Migration till GPT Byggaren 1.7.1

Källrevision deadb13ea037f025a047b80d6f3d5d27f77fd77b, senaste tagg v1.4.0, ny kandidat 1.5.0.

1. Inventering: tidigare två byggspår, tre domänskills, sju verkliga hjälpskript, 92 baslinjetester godkända. Rå inventering: migration-inventory-1.7.1.json (historisk preflight, inte slutstatus).
2. Projektmodell: sex mål, explicit resursmappning och befintlig modulär sektionsparitet. Custom GPT pensionerat.
3. Motor: originalmotor 1.7.1 självtestad med SHA-256, installerare och smoke build med sex mål. Originalfiler versionslåsta i projektet. Den valfria domänmotorn paketeras nu av den kanoniska byggaren.
4. Distributioner: Chat, ChatGPT Plugin, Claude Projects, Claude Skills, Claude Plugin (inklusive start-router), OpenCode samt projekt- och Engine ZIP. Prefixet gpt- används inte.
5. Hygien: ersatt fyra/fem-målsworkflows och gamla byggspecifika tester/validatorer med gemensamt sexmålsgate. Pensionerad Custom GPT-projektion och gamla byggskript finns i Git-historiken. Tidigare rapporter är historiska; inga domänskript eller domänskills har tagits bort. Skill-schema har kompletterats med resource_policy för att motsvara motorns faktiska kontrakt.
6. Slutverifiering: lokal gate, ZIP och Engine kontrolleras. Live runtimeparitet och GitHub Actions återstår. Ingen release publicerad.

## Lokalt verifierat resultat

- 89 regressionstester passerade (92 före migreringen; gamla paketeringsspecifika fall ersattes, domäntester bevarades).
- Canonical lint: 0 fel, 2 GP122-varningar för äldre Knowledge-policyfiler. Dessa referenskataloger behålls eftersom kritiska regler redan finns i domänbeteendet.
- Modellrobusthet, distributionsvalidator och leveransvalidator: PASS.
- Åtta ZIP-filer, checksummor, Claude start-router och Engine-integritet samt beslutssmoke-test: PASS.
- Ingen live-test eller publicering.
