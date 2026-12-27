# Release 1.5.0

Publicera först efter godkänd CI och granskning. GitHub Release-taggen styr versionsnumret. Workflowet `.github/workflows/release.yml` kör samma gate som CI och publicerar sex runtime-ZIP, projekt-ZIP, separat Engine ZIP, manifest och kontrollsummor. Manuell workflow-dispatch bygger men publicerar inte.
