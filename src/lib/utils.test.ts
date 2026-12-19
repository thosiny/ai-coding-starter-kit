import { describe, expect, it } from "vitest"
import { cn } from "./utils"

// Rauchtest des Kits (v3.9, C5): `npm test` hat ab dem ersten Tag einen echten Test.
// Ohne ihn bricht `vitest run` mit „No test files found" ab — und die CI wäre im leeren Kit rot.
describe("cn", () => {
  it("führt Klassen zusammen und löst Tailwind-Konflikte zugunsten der letzten auf", () => {
    expect(cn("px-2 py-1", false && "hidden", "px-4")).toBe("py-1 px-4")
  })
})
