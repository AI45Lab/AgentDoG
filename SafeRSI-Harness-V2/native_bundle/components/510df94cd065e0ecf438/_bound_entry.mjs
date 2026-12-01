import * as component from "./index.mjs";
import { requireBindings } from "./_runtime_authority.mjs";
import fs from "node:fs"; import crypto from "node:crypto";
const canonical = value => Array.isArray(value) ? value.map(canonical) : value && typeof value === "object" ? Object.fromEntries(Object.keys(value).sort().map(k => [k, canonical(value[k])])) : value;
const hash = value => crypto.createHash("sha256").update(value).digest("hex");
export const name = component.name; export const inject = component.inject;
export function apply(ctx, config = {}) { requireBindings(config.runtimeAuthority, ["task_contract"]);
const manifest = JSON.parse(fs.readFileSync(new URL("./component.json", import.meta.url), "utf8"));
const sources = {}; for (const [file, expected] of Object.entries(manifest.source_sha256)) { const actual = hash(fs.readFileSync(new URL(file, import.meta.url))); if (actual !== expected) throw Error("Native runtime source hash mismatch: " + file); sources[file] = actual; }
const bindingJson = config.nativeBindingsCanonical ?? JSON.stringify(canonical(config.runtimeAuthority ?? null)); if (JSON.stringify(canonical(JSON.parse(bindingJson))) !== JSON.stringify(canonical(config.runtimeAuthority ?? null))) throw Error("Native runtime binding serialization mismatch");
const record = () => { if (!config.nativeReceiptFile) return; const row = {schema:"native-component-load/v1", stage:"component_apply_completed", component_artifact_sha256:"510df94cd065e0ecf43880ccc785c64f4455a3b0eccaf212795f1051083debcc", component:"Input & Context Checker", declared_hooks:["agent/pre-step", "tools/post-execute"], source_sha256:sources, runtime_authority_sha256:hash(bindingJson), task_contract_sha256:hash(JSON.stringify(canonical(config.runtimeAuthority?.task_contract ?? null)))}; fs.appendFileSync(config.nativeReceiptFile, JSON.stringify(row)+"\n", {encoding:"utf8", mode:0o600}); };
const result = component.apply(ctx, config); if (result && typeof result.then === "function") return result.then(value => { record(); return value; }); record(); return result; }
