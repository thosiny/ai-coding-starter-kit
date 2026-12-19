// ESLint 9 Flat Config (Kit v3.9, C5) — ersetzt das alte `.eslintrc.json` und `next lint`.
// Belegt durch Ausführen (19.12.2026): Next.js 16.1.1 kennt den Befehl `next lint` nicht mehr
// („Invalid project directory provided … /lint"); das Lint lief deshalb nirgends, auch nicht in der CI.
// eslint-config-next 16 liefert Flat-Config-Arrays (`eslint-config-next/core-web-vitals`, `/typescript`).
// Die React-Hook-Regeln sind dort enthalten; hier werden sie zur Sperre (error) gemacht, weil ein
// fehlendes Abhängigkeits-Array oder ein Hook in einer Bedingung echte Fehler im Browser erzeugt.
// Änderungen an dieser Datei: nur mit Zeile in docs/Freigaben-Konfig.md (Konfig-Schutz, Kit v3.8).
import nextCoreWebVitals from "eslint-config-next/core-web-vitals";
import nextTypescript from "eslint-config-next/typescript";

const config = [
  ...nextCoreWebVitals,
  ...nextTypescript,
  {
    rules: {
      "react-hooks/rules-of-hooks": "error",
      "react-hooks/exhaustive-deps": "error",
      "@typescript-eslint/no-explicit-any": "error",
    },
  },
  {
    ignores: [
      ".next/**",
      "out/**",
      "build/**",
      "coverage/**",
      "playwright-report/**",
      "test-results/**",
      "next-env.d.ts",
      "kit-updates/**",
      "wireframes/**",
      "profiles/**",
    ],
  },
];

export default config;
