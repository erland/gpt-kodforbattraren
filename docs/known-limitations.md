# Kända begränsningar

1. **GitHub write-capability är miljöberoende.** Chat-runtime och övriga aktiverade runtimes kan bara skapa branches,
   commits och PR:ar när den körande miljön faktiskt erbjuder en auktoriserad GitHub write-connector/action.
   Utan den ska GPT:n vara read-only mot GitHub och använda ZIP-läget för kodändringar.
2. **Automatiska E2E-tester verifierar kontrakt och beslutslogik, inte en språkmodell på alla verkliga kodbaser.**
   Releasekvalitet bör därför kompletteras med provkörningar på representativa Java/Quarkus- och React/TypeScript-projekt.
3. **Teknikprofilerna är medvetet selektiva.** Java/Quarkus, JavaScript/TypeScript, React och generell backend/webb
   har explicit stöd. Andra stacks analyseras generellt tills fler profiler tillkommer.
4. **UX-slutsatser från enbart kod är hypoteser när faktisk användning inte kan observeras.**
5. **Claude Projects och andra värdar kan sakna exekveringsförmåga.** Paketstruktur bevisar inte faktisk värdparitet. Custom GPT är pensionerat.

6. **OpenAI Plugin är runtime-beroende.** Pluginen provisionerar inte själv writable workspace, shell/code execution, GitHub write eller arkivoutput. Utan dessa får den analysera och planera, men får inte påstå verifierad implementation, skapad PR eller levererad uppdaterad ZIP.
7. **Plugin-scripts är stödresurser, inte canonical tools.** De kan användas när hosten erbjuder kompatibel Python-exekvering och kräver ingen MCP-wrapper enbart för att användas.
