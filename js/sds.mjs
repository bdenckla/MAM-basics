// Supply shewa and dagesh distinctions in a MAM-parsed-plus verse.
// Copy this module by itself. See doc/phonetic-mam-sds.md for the interface.
// SPDX-License-Identifier: GPL-3.0-only

export const SOURCE_SIDECAR_SCHEMA = "mam-sheva-dagesh-sidecar-v2";

export class SDSError extends Error {
  constructor(message) {
    super(message);
    this.name = "SDSError";
  }
}

const SHEWA = "\u05b0"; // HEBREW POINT SHEVA
const VOCAL_SHEWA = "\u05c8"; // HEBREW POINT SHEVA NA MUDGASH
const DOT = "\u05bc"; // HEBREW POINT DAGESH OR MAPIQ
const STRONG_DOT = "\u05c9"; // HEBREW POINT DAGESH HAZAQ MUDGASH
const METEG = "\u05bd"; // HEBREW POINT METEG
const VARIKA = "\ufb1e"; // HEBREW POINT JUDEO-SPANISH VARIKA
const NUN_HAFUKHA = "\u05c6"; // HEBREW PUNCTUATION NUN HAFUKHA
const SEPARATORS = new Set([" ", "\u05be", "~"]); // Space, Hebrew punctuation maqaf, gray maqaf

// Points from shewa through meteg, shin and sin dots, qamats qatan,
// the two SDS points, and the Judeo-Spanish varika.
const DEPENDENCY_MARK = /^[\u05b0-\u05bd\u05c1\u05c2\u05c7-\u05c9\ufb1e]$/u;
// Cantillation marks, rafe, Hebrew punctuation, upper and lower dots, the
// combining grapheme joiner, and layout separators.
const OTHER_SCRIPTURE = /^[\u0591-\u05af\u05be-\u05c0\u05c3-\u05c6\u034f ~]$/u;
const MARK_PRIORITY = new Map([
  ["\u05c1", 0], // HEBREW POINT SHIN DOT
  ["\u05c2", 1], // HEBREW POINT SIN DOT
  [DOT, 2],
  [STRONG_DOT, 2],
]);
const BEGADKEFAT = "בגדכךפףת";
const BOOKS = new Set([
  "Genesis", "Exodus", "Levit", "Numbers", "Deuter",
  "Joshua", "Judges", "1Samuel", "2Samuel", "1Kings", "2Kings", "Isaiah",
  "Jeremiah", "Ezekiel", "Hosea", "Joel", "Amos", "Obadiah", "Jonah",
  "Micah", "Nahum", "Habakkuk", "Tsefaniah", "Haggai", "Zechariah", "Malachi",
  "Psalms", "Proverbs", "Job", "Song of Songs", "Ruth", "Lamentations",
  "Ecclesiastes", "Esther", "Daniel", "Ezra", "Nehemiah", "1Chronicles",
  "2Chronicles",
]);

const LETTER_WRAPPERS = ["מ:אות-ג", "מ:אות-ק", "מ:אות תלויה"];
const QERE_ONLY = "קרי ולא כתיב";
const SPECIAL_LETTER = "מ:אות-מיוחדת-במילה";
const SILLUQ = "מ:סילוק לפני געיה";
const PASEQ = "מ:פסק";
const LEGARMEH = "מ:לגרמיה-2";
const SPECIAL_LETTER_PUNCTUATION = new Map([
  [LEGARMEH, "\u05c0"], // HEBREW PUNCTUATION PASEQ
  [PASEQ, "\u2016"], // DOUBLE VERTICAL LINE
]);

// Current MAM-parsed-plus parameter shapes and Scripture fields. The module
// keeps this table locally so clients can copy it without other files.
const TEMPLATES = new Map();

function defineTemplates(names, required, role, {optional = [], fields = []} = {}) {
  for (const name of names) {
    TEMPLATES.set(name, {required, allowed: new Set([...required, ...optional]), role, fields});
  }
}

defineTemplates([
  ...LETTER_WRAPPERS, "מודגש", "מ:סיום בטוב",
], ["1"], "text", {fields: ["1"]});
defineTemplates(["נוסח", SILLUQ], ["1", "2"], "text", {fields: ["1"]});
defineTemplates(["מ:הערה-2"], ["1", "2", "3"], "text", {fields: ["1"]});
defineTemplates(["כו״ק"], ["1", "2"], "text", {
  optional: ["כתיב מנוקד", "מקורות"], fields: ["2"],
});
defineTemplates(["קו״כ"], ["1", "2"], "text", {fields: ["2"]});
defineTemplates(["מ:כו״ק מיוחד"], ["1", "2", "סוג"], "text", {fields: ["2"]});
defineTemplates(["מ:קו״כ-אם-2"], ["1", "2", "3"], "choice", {
  optional: ["מקורות", "סוג"], fields: ["1", "3"],
});
defineTemplates(["מ:דחי", "מ:צינור"], ["1", "2"], "choice", {fields: ["1", "2"]});
defineTemplates(["מ:קמץ"], ["ד", "ס"], "choice", {fields: ["ד", "ס"]});
defineTemplates(["מ:כפול"], ["כפול", "א", "ב"], "choice", {fields: ["א", "ב"]});
defineTemplates([QERE_ONLY], ["1", "2"], "qere-only");
defineTemplates([SPECIAL_LETTER], ["1", "2", "3", "4", "5"], "special-letter");
defineTemplates([
  "מ:אין פרשה בתחילת פרק", "מ:אין פרשה בתחילת פרק בספרי אמ״ת",
  "מ:אין רווח של פרשה בתחילת פרשת השבוע", "מ:ששש",
  "ר0", "ר1", "ר2", "ר3", "ר4", PASEQ, "מ:מקף אפור",
], [], "boundary");
defineTemplates(["סס", "ססס", "פפ", "פפפ"], [], "boundary", {optional: ["1"]});
defineTemplates(["כתיב ולא קרי"], ["1", "2"], "boundary", {optional: ["3"]});
defineTemplates([LEGARMEH, "ש"], [], "copy");
defineTemplates([
  "מ:נו״ן הפוכה", "מ:ספר חדש", "מ:רווח בתרי עשר בפסוק הראשון",
  "מ:רווח לספר בתהלים בפסוק הראשון", "מ:כינוי בציטוט",
  "מ:אות לתשומת לב",
], ["1"], "copy");
defineTemplates(["מ:קישור בהערה", "מ:קישור פנימי בהערה", "צבע גופן"], ["1", "2"], "copy");
defineTemplates(["מ:פסוק"], ["1", "2", "3"], "copy", {optional: ["סדר", "עלייה"]});
defineTemplates(["מ:עלייה"], ["א", "ב0"], "copy", {
  optional: ["ב1", "ב2", "ב3", "ג0", "ג1", "ג2", "ג3"],
});

function requireSds(condition, message) {
  if (!condition) throw new SDSError(message);
}

function isRecord(value) {
  return value !== null && typeof value === "object" && !Array.isArray(value);
}

function requireKeys(value, keys, label) {
  requireSds(
    isRecord(value) && Object.keys(value).length === keys.length &&
      keys.every((key) => Object.hasOwn(value, key)),
    `${label}: unknown or missing fields`,
  );
}

function isPosition(value, minimum) {
  return Number.isSafeInteger(value) && value >= minimum;
}

function validateIdentity({book, chapter, verse}) {
  requireSds(BOOKS.has(book), "unknown SDS book");
  requireSds(isPosition(chapter, 1) && isPosition(verse, 1), "invalid SDS verse identity");
}

function isLetter(char) {
  return char >= "א" && char <= "ת";
}

function isPoint(char) {
  return char === SHEWA || char === DOT;
}

function fold(text) {
  return text.replaceAll(VOCAL_SHEWA, SHEWA).replaceAll(STRONG_DOT, DOT);
}

function clusters(text) {
  const result = [];
  for (const char of text) {
    if (isLetter(char) || result.length === 0) result.push([char]);
    else result.at(-1).push(char);
  }
  return result;
}

function scriptureCharacters(text, path) {
  const chars = Array.from(text);
  for (const char of chars) {
    if (!(isLetter(char) || DEPENDENCY_MARK.test(char) || OTHER_SCRIPTURE.test(char))) {
      throw new SDSError(`unclassified Scripture character ${JSON.stringify(char)} at ${path}`);
    }
  }
  return chars;
}

function reduceForm(text, path) {
  const dependencies = scriptureCharacters(text, path)
    .filter((char) => isLetter(char) || DEPENDENCY_MARK.test(char));
  return clusters(dependencies).map(([first, ...rest]) => {
    if (isLetter(first)) {
      rest.sort((a, b) => (MARK_PRIORITY.get(a) ?? 3) - (MARK_PRIORITY.get(b) ?? 3));
    }
    return first + rest.join("");
  }).join("");
}

function applyRules(text) {
  const parts = clusters(text);
  const letters = parts.map(([first]) => first).filter(isLetter).join("");
  const tetragrammaton = letters.endsWith("יהוה");
  let previousShewa = false;
  let index = 0;
  return parts.map(([first, ...marks]) => {
    if (!isLetter(first)) return first + marks.join("");
    // The varika rule makes a shewa with a varika vocal wherever it stands.
    const vocal = marks.includes(VARIKA) || (!tetragrammaton &&
      (index === 0 || (index < letters.length - 1 && (previousShewa || marks.includes(DOT)))));
    const strong = BEGADKEFAT.includes(first)
      ? index > 0 && !previousShewa
      : !"ואה".includes(first);
    previousShewa = marks.includes(SHEWA);
    index += 1;
    return first + marks.map((char) => {
      if (char === SHEWA && vocal) return VOCAL_SHEWA;
      if (char === DOT && strong) return STRONG_DOT;
      return char;
    }).join("");
  }).join("");
}

function validateForm(form, where) {
  requireSds(
    typeof form === "string" && isLetter(form[0]) && reduceForm(form, where) === form,
    `invalid reduced sidecar form at ${where}`,
  );
  const predicted = applyRules(fold(form));
  requireSds(form !== predicted, `redundant sidecar entry at ${where}`);
  const predictedClusters = clusters(predicted);
  for (const [index, cluster] of clusters(form).entries()) {
    const shewas = cluster.filter((char) => char === SHEWA || char === VOCAL_SHEWA);
    const dots = cluster.filter((char) => char === DOT || char === STRONG_DOT);
    requireSds(shewas.length <= 1 && dots.length <= 1, `duplicate shewa or dot at ${where}`);
    if (predictedClusters[index].includes(STRONG_DOT) && !cluster.includes(STRONG_DOT)) {
      requireSds(BEGADKEFAT.includes(cluster[0]), `invalid generic dot at ${where}`);
    }
  }
}

function address(path, offset) {
  return JSON.stringify([path, offset]);
}

function readEntries(entries) {
  requireSds(Array.isArray(entries), "source sidecar entries must be an array");
  const result = new Map();
  for (const entry of entries) {
    requireKeys(entry, ["path", "offset", "form"], "source sidecar entry");
    const {path, offset, form} = entry;
    requireSds(
      Array.isArray(path) && path.length >= 2 && path[0] === 2 &&
        [...path].every((part) => typeof part === "string" || isPosition(part, 0)) &&
        isPosition(offset, 0),
      "invalid source sidecar address",
    );
    const key = address(path, offset);
    requireSds(!result.has(key), `duplicate source sidecar entry at ${key}`);
    validateForm(form, key);
    result.set(key, form);
  }
  return result;
}

function readTemplate(node, path) {
  requireSds(
    isRecord(node) && Object.hasOwn(node, "tmpl_name") && typeof node.tmpl_name === "string" &&
      Object.keys(node).every((key) => key === "tmpl_name" || key === "tmpl_params"),
    `invalid source template at ${JSON.stringify(path)}`,
  );
  const name = node.tmpl_name.replaceAll('"', "״");
  const policy = TEMPLATES.get(name);
  requireSds(policy, `unknown source template ${name} at ${JSON.stringify(path)}`);
  const params = Object.hasOwn(node, "tmpl_params") ? node.tmpl_params : {};
  requireSds(
    isRecord(params) && policy.required.every((key) => Object.hasOwn(params, key)) &&
      Object.keys(params).every((key) => policy.allowed.has(key)),
    `invalid parameters for ${name} at ${JSON.stringify(path)}`,
  );
  return {name, policy, params, paramPath: [...path, "tmpl_params"]};
}

function singleText(value, path) {
  if (Array.isArray(value) && value.length === 1) {
    value = value[0];
    path = [...path, 0];
  }
  requireSds(typeof value === "string", `expected a single string at ${JSON.stringify(path)}`);
  return {text: value, path};
}

function qereCopies(params, path) {
  const bracketed = singleText(params["1"], [...path, "1"]);
  const plain = singleText(params["2"], [...path, "2"]);
  requireSds(bracketed.text === `[${plain.text}]`, `bracketed qere differs at ${JSON.stringify(path)}`);
  return {plain, bracketed};
}

function specialLetterCopies(params, path) {
  const continuous = singleText(params["2"], [...path, "2"]);
  const interrupted = params["1"];
  const pieces = (Array.isArray(interrupted) ? interrupted : [interrupted]).map((node, index) => {
    const piecePath = Array.isArray(interrupted) ? [...path, "1", index] : [...path, "1"];
    if (typeof node === "string") return {text: node, path: piecePath};
    const child = readTemplate(node, piecePath);
    if (LETTER_WRAPPERS.includes(child.name)) {
      return singleText(child.params["1"], [...child.paramPath, "1"]);
    }
    requireSds(
      SPECIAL_LETTER_PUNCTUATION.has(child.name),
      `unknown special-letter content at ${JSON.stringify(piecePath)}`,
    );
    return {text: SPECIAL_LETTER_PUNCTUATION.get(child.name), path: null};
  });
  requireSds(
    pieces.map(({text}) => text).join("") === continuous.text,
    `special-letter copies differ at ${JSON.stringify(path)}`,
  );
  return {pieces, continuous};
}

function validateSilluq(params, path) {
  const {text} = singleText(params["1"], [...path, "1"]);
  const {text: position} = singleText(params["2"], [...path, "2"]);
  const letters = Array.from(text).filter(isLetter).join("");
  const index = position.indexOf(METEG);
  requireSds(
    isLetter(text[0]) && index > 0 && index === position.lastIndexOf(METEG) &&
      position.replace(METEG, "") === letters &&
      Array.from(text).every((char) => isLetter(char) || char === VOCAL_SHEWA ||
        char === STRONG_DOT || (/^[\u0591-\u05c9\ufb1e]$/u.test(char) && /\p{Mn}/u.test(char))),
    `invalid silluq position at ${JSON.stringify(path)}`,
  );
  const marks = clusters(text).map((cluster) => cluster.filter((char) => char === METEG).length);
  requireSds(
    marks.every((count) => count <= 1) && marks[index - 1] === 1 &&
      marks.slice(index).some((count) => count === 1),
    `silluq scaffold disagrees with text at ${JSON.stringify(path)}`,
  );
}

function validateTree(node, path) {
  if (typeof node === "string") return;
  if (Array.isArray(node)) {
    for (const [index, child] of node.entries()) validateTree(child, [...path, index]);
    return;
  }
  const {name, params, paramPath} = readTemplate(node, path);
  if (name === SILLUQ) validateSilluq(params, paramPath);
  if (name === QERE_ONLY) qereCopies(params, paramPath);
  if (name === SPECIAL_LETTER) specialLetterCopies(params, paramPath);
  // Validate apparatus shapes here. The Scripture walk uses only the fields declared above.
  for (const [key, child] of Object.entries(params)) validateTree(child, [...paramPath, key]);
}

function addAliases(aliases, source, targetPath, start) {
  for (const [offset, char] of Array.from(source.text).entries()) {
    if (!isPoint(char)) continue;
    const key = address(source.path, offset);
    if (!aliases.has(key)) aliases.set(key, []);
    aliases.get(key).push([targetPath, start + offset]);
  }
}

function appendText(text, path, pending, atoms) {
  requireSds(fold(text) === text, `expected generic Scripture at ${JSON.stringify(path)}`);
  const chars = scriptureCharacters(text, JSON.stringify(path));
  let start = 0;
  for (let offset = 0; offset <= chars.length; offset += 1) {
    const boundary = SEPARATORS.has(chars[offset]);
    if (!boundary && offset < chars.length) continue;
    if (offset > start) {
      const fragment = {path, offset: start, chars: chars.slice(start, offset)};
      pending = pending.map((atom) => [...atom, fragment]);
    }
    if (boundary) pending = closeAtoms(pending, atoms);
    start = offset + 1;
  }
  return pending;
}

function closeAtoms(pending, atoms) {
  for (const atom of pending) {
    if (atom.length > 0) atoms.push(atom);
  }
  return [[]];
}

function walkScripture(node, path, pending, atoms, aliases) {
  if (node === "__") return pending;
  if (node === NUN_HAFUKHA + "__") return closeAtoms(pending, atoms);
  if (typeof node === "string") return appendText(node, path, pending, atoms);
  if (Array.isArray(node)) {
    for (const [index, child] of node.entries()) {
      pending = walkScripture(child, [...path, index], pending, atoms, aliases);
    }
    return pending;
  }
  const {policy, params, paramPath} = readTemplate(node, path);
  const walkField = (key) =>
    walkScripture(params[key], [...paramPath, key], pending, atoms, aliases);
  switch (policy.role) {
    case "text":
      return walkField(policy.fields[0]);
    case "choice": {
      // Only the unfinished atom carries context across an alternative.
      const suffixes = new Map();
      for (const field of policy.fields) {
        for (const atom of walkField(field)) {
          const key = JSON.stringify(atom.map(({path, offset}) => [path, offset]));
          suffixes.set(key, atom);
        }
      }
      return [...suffixes.values()];
    }
    case "boundary":
      return closeAtoms(pending, atoms);
    case "copy":
      return pending;
    case "qere-only": {
      const {plain, bracketed} = qereCopies(params, paramPath);
      addAliases(aliases, plain, bracketed.path, 1);
      return appendText(plain.text, plain.path, pending, atoms);
    }
    case "special-letter": {
      const {pieces, continuous} = specialLetterCopies(params, paramPath);
      let offset = 0;
      for (const piece of pieces) {
        if (piece.path !== null) addAliases(aliases, piece, continuous.path, offset);
        offset += Array.from(piece.text).length;
      }
      return walkField("1");
    }
    default:
      throw new SDSError(`unclassified source template at ${JSON.stringify(path)}`);
  }
}

function markFromForm(text, form) {
  const selected = clusters(form);
  let index = 0;
  return clusters(text).map(([first, ...marks]) => {
    if (!isLetter(first)) return first + marks.join("");
    const supplied = selected[index++];
    return first + marks.map((char) => {
      if (char === SHEWA && supplied.includes(VOCAL_SHEWA)) return VOCAL_SHEWA;
      if (char === DOT && supplied.includes(STRONG_DOT)) return STRONG_DOT;
      return char;
    }).join("");
  }).join("");
}

function recordMarks(atom, marked, votes) {
  const chars = Array.from(marked);
  let cursor = 0;
  for (const fragment of atom) {
    for (const [index, char] of fragment.chars.entries()) {
      if (!isPoint(char)) continue;
      const offset = fragment.offset + index;
      const key = address(fragment.path, offset);
      const mark = chars[cursor + index];
      requireSds(
        !votes.has(key) || votes.get(key).mark === mark,
        `competing distinctions at ${key}`,
      );
      votes.set(key, {path: fragment.path, offset, mark});
    }
    cursor += fragment.chars.length;
  }
}

function applyReplacements(row, votes, aliases) {
  const replacements = new Map();
  const replace = (path, offset, mark) => {
    const key = JSON.stringify(path);
    if (!replacements.has(key)) replacements.set(key, {path, marks: new Map()});
    replacements.get(key).marks.set(offset, mark);
  };
  for (const [key, {path, offset, mark}] of votes) {
    if (mark !== VOCAL_SHEWA && mark !== STRONG_DOT) continue;
    replace(path, offset, mark);
    for (const [duplicatePath, duplicateOffset] of aliases.get(key) ?? []) {
      replace(duplicatePath, duplicateOffset, mark);
    }
  }
  for (const {path, marks} of replacements.values()) {
    const parent = path.slice(0, -1).reduce((node, key) => node[key], row);
    const field = path.at(-1);
    parent[field] = Array.from(parent[field], (char, index) => marks.get(index) ?? char).join("");
  }
}

/** Return a marked copy of a complete MAM-parsed-plus verse and its templates. */
export function applySds(verse, sidecar) {
  requireKeys(verse, ["book", "chapter", "verse", "row"], "source verse");
  requireKeys(sidecar, ["schema", "book", "chapter", "verse", "entries"], "verse sidecar");
  validateIdentity(verse);
  requireSds(sidecar.schema === SOURCE_SIDECAR_SCHEMA, "unknown source sidecar schema");
  requireSds(
    verse.book === sidecar.book && verse.chapter === sidecar.chapter && verse.verse === sidecar.verse,
    "sidecar belongs to a different verse",
  );
  const entries = readEntries(sidecar.entries);
  const {row} = verse;
  requireSds(
    Array.isArray(row) && row.length === 3 && [...row].every(Array.isArray),
    "source row must contain three cell arrays",
  );
  validateTree(row, []);
  const atoms = [];
  const aliases = new Map();
  closeAtoms(walkScripture(row[2], [2], [[]], atoms, aliases), atoms);

  const votes = new Map();
  const seen = new Set();
  for (const atom of atoms) {
    const chars = atom.flatMap((fragment) => fragment.chars);
    const anchor = atom.find((fragment) => fragment.chars.some(isLetter));
    if (!anchor) {
      requireSds(!chars.some(isPoint), "source shewa or dot outside a Hebrew atom");
      continue;
    }
    const where = address(anchor.path, anchor.offset + anchor.chars.findIndex(isLetter));
    const text = chars.join("");
    const form = entries.get(where);
    if (form === undefined) {
      recordMarks(atom, applyRules(text), votes);
    } else {
      seen.add(where);
      requireSds(reduceForm(text, where) === fold(form), `source sidecar form mismatch at ${where}`);
      recordMarks(atom, markFromForm(text, form), votes);
    }
  }
  for (const key of entries.keys()) {
    requireSds(seen.has(key), `absent or ineligible source sidecar address ${key}`);
  }

  const result = structuredClone(verse);
  applyReplacements(result.row, votes, aliases);
  return result;
}
