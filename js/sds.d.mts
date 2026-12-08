// SPDX-License-Identifier: GPL-3.0-only
export type SourceNode = string | SourceNode[] | SourceTemplate;
export interface SourceTemplate {
  tmpl_name: string;
  tmpl_params?: Record<string, SourceNode>;
}
export interface SourceVerse {
  book: string;
  chapter: number;
  verse: number;
  row: [SourceNode[], SourceNode[], SourceNode[]];
}
export interface SourceEntry {
  path: (number | string)[];
  offset: number;
  form: string;
}
export interface SourceSidecar {
  schema: typeof SOURCE_SIDECAR_SCHEMA;
  book: string;
  chapter: number;
  verse: number;
  entries: SourceEntry[];
}
export const SOURCE_SIDECAR_SCHEMA: "mam-sheva-dagesh-sidecar-v2";
export class SDSError extends Error {
  constructor(message: string);
}
/** Runtime validation remains authoritative; addresses count Unicode code points. */
export function applySds(verse: SourceVerse, sidecar: SourceSidecar): SourceVerse;
