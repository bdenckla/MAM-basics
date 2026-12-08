// SPDX-License-Identifier: GPL-3.0-only
// Differential transport for the unchanged JavaScript reference.
import {createInterface} from "node:readline";
import {isDeepStrictEqual} from "node:util";
import {applySds, SDSError} from "./sds.mjs";

function disturb(value) {
  if (Array.isArray(value)) { value.forEach(disturb); value.push(null); }
  else if (value !== null && typeof value === "object") {
    Object.values(value).forEach(disturb); value.__ownership__ = null;
  }
}
for await (const line of createInterface({input: process.stdin, crlfDelay: Infinity})) {
  if (process.argv[2] === "--json-roundtrip") {
    process.stdout.write(JSON.stringify(JSON.parse(line)) + "\n");
    continue;
  }
  const request = JSON.parse(line);
  if (request === null || typeof request !== "object" || Object.keys(request).sort().join(",") !== "sidecar,verse") throw new Error("invalid transport envelope");
  const before = structuredClone(request);
  let response;
  try {
    const result = applySds(request.verse, request.sidecar);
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
