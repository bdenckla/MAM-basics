// Compare the JavaScript SDS client with Python-generated NDJSON v2 cases.
// SPDX-License-Identifier: GPL-3.0-only

import assert from "node:assert/strict";
import {createReadStream} from "node:fs";
import {readdir, readFile} from "node:fs/promises";
import {join} from "node:path";
import {createInterface} from "node:readline";
import {isDeepStrictEqual} from "node:util";
import {applySds, SOURCE_SIDECAR_SCHEMA} from "./sds.mjs";

// The schema of the sidecar's files. The bundle for each verse keeps SOURCE_SIDECAR_SCHEMA.
const SIDECAR_FILE_SCHEMA = "mam-sheva-dagesh-sidecar-v3";

function record(value) {
  return value !== null && typeof value === "object" && !Array.isArray(value);
}

function requireFields(value, fields, label) {
  assert.ok(
    record(value) && Object.keys(value).length === fields.length &&
      fields.every((field) => Object.hasOwn(value, field)),
    `${label}: unknown or missing fields`,
  );
}

function position(chapter, verse) {
  return `${chapter}:${verse}`;
}

async function readBooks(directory, selected) {
  const books = new Map();
  for (const file of await readdir(directory)) {
    if (!file.endsWith(".json")) continue;
    const data = JSON.parse(await readFile(join(directory, file), "utf8"));
    requireFields(data, ["schema", "book39s"], file);
    assert.equal(data.schema, SIDECAR_FILE_SCHEMA, `${file}: unknown sidecar schema`);
    assert.ok(
      Array.isArray(data.book39s) && data.book39s.length > 0,
      `${file}: sidecar book39s must be a nonempty array`,
    );
    for (const group of data.book39s) {
      requireFields(group, ["book", "entries"], file);
      const {book, entries} = group;
      if (!selected.has(book)) continue;
      assert.ok(Array.isArray(entries), `${file}: sidecar entries must be an array`);
      assert.ok(!books.has(book), `${file}: duplicate sidecar book ${book}`);
      const verses = new Map();
      for (const entry of entries) {
        requireFields(entry, ["chapter", "verse", "path", "offset", "form"], file);
        const {chapter, verse, ...inner} = entry;
        assert.ok(
          [chapter, verse].every((n) => Number.isSafeInteger(n) && n > 0),
          `${file}: invalid sidecar entry identity`,
        );
        const key = position(chapter, verse);
        if (!verses.has(key)) verses.set(key, []);
        verses.get(key).push(inner);
      }
      books.set(book, {verses});
    }
  }
  for (const book of selected) assert.ok(books.has(book), `missing sidecar book ${book}`);
  return books;
}

function parseManifest(manifest) {
  requireFields(
    manifest,
    ["record", "schema", "mam_parsed_revision", "sidecar_revision", "books", "attribution"],
    "golden manifest",
  );
  assert.equal(manifest.record, "manifest");
  assert.equal(manifest.schema, "mam-sds-golden-v2");
  for (const revision of [manifest.mam_parsed_revision, manifest.sidecar_revision]) {
    assert.ok(typeof revision === "string" && revision.trim(), "missing golden input revision");
  }
  assert.ok(record(manifest.attribution), "missing golden attribution");
  const {books} = manifest;
  assert.ok(Array.isArray(books) && books.length > 0, "missing golden books");
  const selected = new Set(books);
  assert.ok(books.every((book) => typeof book === "string" && book), "invalid golden book");
  assert.equal(selected.size, books.length, "duplicate golden book");
  return selected;
}

function showCharacter(char) {
  if (char === undefined) return "end of string";
  return `${JSON.stringify(char)} (U+${char.codePointAt(0).toString(16).toUpperCase().padStart(4, "0")})`;
}

function describeDifference(actual, expected, path = []) {
  const where = JSON.stringify(path);
  if (typeof actual === "string" && typeof expected === "string") {
    const a = Array.from(actual);
    const b = Array.from(expected);
    const differingIndex = a.findIndex((char, index) => char !== b[index]);
    const offset = differingIndex === -1 ? a.length : differingIndex;
    return `${where}, code-point offset ${offset}: expected ${showCharacter(b[offset])}, got ${showCharacter(a[offset])}`;
  }
  if (Array.isArray(actual) && Array.isArray(expected)) {
    if (actual.length !== expected.length) {
      return `${where}: expected array length ${expected.length}, got ${actual.length}`;
    }
    const index = actual.findIndex((item, index) => !isDeepStrictEqual(item, expected[index]));
    return describeDifference(actual[index], expected[index], [...path, index]);
  }
  if (record(actual) && record(expected)) {
    const keys = new Set([...Object.keys(expected), ...Object.keys(actual)]);
    for (const key of keys) {
      if (!Object.hasOwn(actual, key)) return `${where}: missing field ${JSON.stringify(key)}`;
      if (!Object.hasOwn(expected, key)) return `${where}: unexpected field ${JSON.stringify(key)}`;
      if (!isDeepStrictEqual(actual[key], expected[key])) {
        return describeDifference(actual[key], expected[key], [...path, key]);
      }
    }
  }
  return `${where}: expected ${JSON.stringify(expected)}, got ${JSON.stringify(actual)}`;
}

async function checkGoldens(filename, directory) {
  const stream = createReadStream(filename, {encoding: "utf8"});
  const lines = createInterface({input: stream, crlfDelay: Infinity});
  let lineNumber = 0;
  let count = 0;
  let books;
  const checked = new Map();
  try {
    for await (const line of lines) {
      lineNumber += 1;
      let data;
      try {
        data = JSON.parse(line);
      } catch (error) {
        throw new Error(`${filename} line ${lineNumber}: ${error.message}`);
      }
      if (lineNumber === 1) {
        books = await readBooks(directory, parseManifest(data));
        for (const book of books.keys()) checked.set(book, new Set());
        continue;
      }
      requireFields(data, ["record", "input", "expected"], "golden case");
      assert.equal(data.record, "case");
      const {book, chapter, verse} = data.input;
      const key = position(chapter, verse);
      const label = `${book} ${key}`;
      try {
        const sidecar = books.get(book);
        assert.ok(sidecar, "book absent from manifest");
        const seen = checked.get(book);
        assert.ok(!seen.has(key), "duplicate golden verse");
        const entries = sidecar.verses.get(key) ?? [];
        const actual = applySds(data.input, {schema: SOURCE_SIDECAR_SCHEMA, book, chapter, verse, entries});
        if (!isDeepStrictEqual(actual, data.expected)) {
          throw new Error(describeDifference(actual, data.expected));
        }
        seen.add(key);
        sidecar.verses.delete(key);
      } catch (error) {
        throw new Error(`${label}: ${error.message}`, {cause: error});
      }
      count += 1;
    }
  } finally {
    lines.close();
    stream.destroy();
  }
  assert.ok(count > 0, "golden file has no cases");
  for (const [book, {verses}] of books) {
    assert.ok(checked.get(book).size > 0, `no golden cases for ${book}`);
    assert.ok(verses.size === 0, `unused sidecar entries in ${book} ${verses.keys().next().value}`);
  }
  console.log(`Matched ${count} verses across ${books.size} books, including every source field and code point.`);
}

const args = process.argv.slice(2);
if (args.length !== 2) {
  console.error("Usage: node js/check-sds-golden.mjs GOLDEN_NDJSON SIDECAR_DIRECTORY");
  process.exitCode = 1;
} else {
  try {
    await checkGoldens(...args);
  } catch (error) {
    console.error(`SDS golden check failed: ${error.message}`);
    process.exitCode = 1;
  }
}
