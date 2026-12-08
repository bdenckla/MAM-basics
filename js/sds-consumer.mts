// SPDX-License-Identifier: GPL-3.0-only
// Typed consumer of the existing JavaScript implementation; no rule kernel here.
import {createInterface} from "node:readline";
import {isDeepStrictEqual} from "node:util";
import {applySds, SDSError, type SourceVerse, type SourceSidecar} from "./sds.mjs";

function disturb(value: unknown): void {
  if (Array.isArray(value)) {
    value.forEach(disturb);
    value.push(null);
  } else if (value !== null && typeof value === "object") {
    Object.values(value).forEach(disturb);
    (value as Record<string, unknown>).__ownership__ = null;
  }
}
for await (const line of createInterface({input: process.stdin, crlfDelay: Infinity})) {
  const request: {verse: SourceVerse; sidecar: SourceSidecar} = JSON.parse(line);
  if (request === null || typeof request !== "object" ||
      Object.keys(request).sort().join(",") !== "sidecar,verse") throw new Error("invalid transport envelope");
  const before = structuredClone(request);
  let response: unknown;
  try {
    const result: SourceVerse = applySds(request.verse, request.sidecar);
    const detached = structuredClone(result);
    disturb(result);
    if (!isDeepStrictEqual(request, before)) throw new Error("input aliases output");
    response = {ok: true, result: detached};
  } catch (error) {
    if (!(error instanceof SDSError)) throw error;
    response = {ok: false, error: {kind: "SDSError", message: error.message}};
  }
  if (!isDeepStrictEqual(request, before)) throw new Error("input mutated");
  process.stdout.write(JSON.stringify(response) + "\n");
}
