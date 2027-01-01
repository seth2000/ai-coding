#!/usr/bin/env node
/**
 * Synthetic checks for "Beyond Deduplication: Evidence Distillation for
 * Trustworthy Knowledge Systems".
 *
 * These fixtures demonstrate limits of text-similarity scores. They are not a
 * benchmark, cannot validate a truth claim, and do not prove how common any
 * failure mode is on the web. Provenance labels in the counting fixture are
 * supplied ground truth, not something the script infers from text.
 *
 * Run: node experiments/evidence-distillation.mjs
 */
import assert from 'node:assert/strict'

const N = 5

function normalise(text) {
  return text.normalize('NFKC').toLowerCase().replace(/[^\p{L}\p{N}]/gu, '')
}

function shingles(text, n = N) {
  const chars = [...normalise(text)]
  const set = new Set()
  for (let i = 0; i <= chars.length - n; i++) set.add(chars.slice(i, i + n).join(''))
  return set
}

function compare(a, b) {
  const left = shingles(a)
  const right = shingles(b)
  let shared = 0
  for (const shingle of left) if (right.has(shingle)) shared++
  return {
    jaccard: shared / (left.size + right.size - shared),
    aInB: shared / left.size,
    bInA: shared / right.size,
  }
}

function pct(value) {
  return `${(value * 100).toFixed(1)}%`
}

function table(headers, rows) {
  const widths = headers.map((header, column) =>
    Math.max(header.length, ...rows.map((row) => row[column].length)),
  )
  const line = (cells) => `| ${cells.map((cell, i) => cell.padEnd(widths[i])).join(' | ')} |`
  return [line(headers), `| ${widths.map((width) => '-'.repeat(width)).join(' | ')} |`, ...rows.map(line)]
}

// 1. One similarity number cannot tell you what the overlap means.
const sentence = 'Daily walking reduced falls by 20 percent in older adults.'

const pairs = [
  {
    id: 'verbatim copy',
    a: sentence,
    b: sentence,
    relation: 'same text',
    action: 'one presentation witness; do not count as two',
    check: (m) => m.jaccard === 1 && m.aInB === 1 && m.bInA === 1,
  },
  {
    id: 'contradiction',
    a: sentence,
    b: 'Daily walking did not reduce falls by 20 percent in older adults.',
    relation: 'opposite truth value',
    action: 'never collapse the claims; flag the conflict',
    check: (m) => m.jaccard >= 0.6,
  },
  {
    id: 'paraphrase',
    a: sentence,
    b: 'Among seniors, a daily stroll was followed by one fifth fewer tumbles.',
    relation: 'similar claim, different words',
    action: 'surface similarity will miss this; reconcile at claim level',
    check: (m) => m.jaccard < 0.3,
  },
  {
    id: 'excerpt in a long report',
    a: sentence,
    b:
      `${sentence} The trial enrolled 1,200 people across four sites and followed them for a year. ` +
      'The primary outcome was medically treated falls. Investigators also recorded fractures, ' +
      'emergency visits and changes in walking speed. An independent committee reviewed safety events. ' +
      'The report discusses the limits of blinding and the programme cost. Funding came from a public ' +
      'health agency. The full protocol, analysis plan and de-identified outcome tables were published separately.',
    relation: 'containment, not equivalence',
    action: 'link the excerpt to the whole; keep the longer context',
    check: (m) => m.aInB === 1 && m.jaccard < 0.4,
  },
  {
    id: 'partial overlap',
    a:
      `${sentence} The trial enrolled 1,200 people in Sydney and followed them for twelve months. ` +
      'Its appendix reports walking speed and fracture outcomes.',
    b:
      `${sentence} The programme was stopped early after an independent safety review. ` +
      'Its authors say the effect on fractures remains uncertain.',
    relation: 'shared passage + distinct content',
    action: 'keep both; merge at passage level only with review',
    check: (m) => m.jaccard > 0.2 && m.aInB < 1 && m.bInA < 1,
  },
  {
    id: 'shared quotation',
    a:
      `A guideline quotes the trial: "${sentence}" It then recommends supervised sessions and a fall-risk assessment.`,
    b:
      `A costing review repeats the same sentence: "${sentence}" Its own claim concerns staff time, not efficacy.`,
    relation: 'same quotation, different claims',
    action: 'deduplicate the quote, not the documents or their claims',
    check: (m) => m.jaccard < 0.6 && m.aInB < 1 && m.bInA < 1,
  },
]

console.log('1. What the same similarity score can hide (character 5-grams)\n')
const pairRows = []
for (const pair of pairs) {
  const metrics = compare(pair.a, pair.b)
  assert.ok(pair.check(metrics), `${pair.id} did not match the fixture's stated relation: ${JSON.stringify(metrics)}`)
  pairRows.push([
    pair.id,
    pair.relation,
    pct(metrics.jaccard),
    pct(metrics.aInB),
    pct(metrics.bInA),
    pair.action,
  ])
}
console.log(table(['fixture', 'hand-labelled relation', 'Jaccard', 'A in B', 'B in A', 'safe interpretation'], pairRows).join('\n'))

// 2. Page count is not independent-source count.
//
// ORIGINS below are ground truth for the fixture. In a real pipeline they need
// evidence: citation chains, shared DOI/dataset IDs, press releases, timestamps,
// author/publisher relationships, duplicated tables or quoted passages. A model
// guessing "same origin" is not provenance.
const claim = 'daily walking reduces falls by 20 percent in adults aged 65+'
const documents = [
  { id: 'trial-a', kind: 'primary report', origin: 'trial-a', stance: 'supports' },
  { id: 'agency-release', kind: 'press release', origin: 'trial-a', stance: 'supports' },
  { id: 'news-1', kind: 'news report', origin: 'trial-a', stance: 'supports' },
  { id: 'news-2', kind: 'news report', origin: 'trial-a', stance: 'supports' },
  { id: 'blog-1', kind: 'blog rewrite', origin: 'trial-a', stance: 'supports' },
  { id: 'ai-brief', kind: 'AI summary', origin: 'trial-a', stance: 'supports' },
  { id: 'video-1', kind: 'video script', origin: 'trial-a', stance: 'supports' },
  { id: 'trial-b', kind: 'independent trial', origin: 'trial-b', stance: 'contradicts' },
]

function countByStance(rows) {
  return {
    supports: rows.filter((row) => row.stance === 'supports').length,
    contradicts: rows.filter((row) => row.stance === 'contradicts').length,
  }
}

const originGroups = new Map()
for (const document of documents) {
  if (!originGroups.has(document.origin)) originGroups.set(document.origin, [])
  originGroups.get(document.origin).push(document)
}
const origins = [...originGroups.entries()].map(([origin, rows]) => ({ origin, kind: rows[0].kind, rows: rows.length, stance: rows[0].stance }))
for (const [origin, rows] of originGroups) {
  assert.ok(new Set(rows.map((row) => row.stance)).size === 1, `fixture origin ${origin} has mixed stances`)
}

assert.deepEqual(countByStance(documents), { supports: 7, contradicts: 1 })
assert.deepEqual(countByStance(origins), { supports: 1, contradicts: 1 })

console.log('\n2. Copy amplification: seven supporting pages, one supporting origin\n')
console.log(table(
  ['unit', 'supports', 'contradicts', 'reading'],
  [
    ['page / account', '7', '1', 'apparent 7-to-1 majority'],
    ['distinct provenance origin', '1', '1', 'contested; no majority'],
  ],
).join('\n'))
console.log('\nPages in the supporting chain:')
console.log(table(['document', 'kind', 'origin', 'stance'], documents.map((document) => [document.id, document.kind, document.origin, document.stance])).join('\n'))

console.log(
  '\nConclusion: deduplicate for counting by origin, not just by text. ' +
    'Status here is "contested" because the independent origins disagree; quality and directness ' +
    'of those origins are a separate judgement the fixture does not make.\n',
)

console.log(
  'Scope: hand-built, deterministic fixtures; no web sample, no LLM judge, no claim that a ' +
    'particular threshold generalises. The assertions check the fixtures, not the world.',
)
