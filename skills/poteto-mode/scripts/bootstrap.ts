import { createRequire } from "node:module";

export function ensureDependenciesInstalled(): void {
  try {
    createRequire(import.meta.url).resolve("commander");
  } catch {
    console.error(`Install pstack tool dependencies first: npm ci --omit=dev --prefix "${import.meta.dirname}"`);
    process.exit(1);
  }
}
