---
title: "Catch Bad CSV Rows Before a Node.js Import"
seo_title: "Validate a CSV Before a Node.js Import: Rejects, Duplicates and Cents"
description: "A dependency-free Node.js check for an order CSV: parse RFC 4180 quoting with mixed line endings, reject impossible dates and amounts, hold every repeated ID, and reconcile the total in cents."
author: quietforge
guest: true
date: 2027-01-27 09:00:00 +0530
categories: [Developer Platforms]
tags: [node.js, csv, data validation, javascript, testing, regression testing, json]
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-27-catch-bad-csv-rows-nodejs-import-images@main/2027-01-27-catch-bad-csv-rows-nodejs-import.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-27-catch-bad-csv-rows-nodejs-import-images@main/thumb-800w.webp
  alt: "An egg-grading line: order eggs O000001 to O000006 roll under a candling lamp, 4,993 go into a carton marked ready to import, two pairs sit in a wire basket marked 4 held, and three cracked shells labelled 02-30, 02-29 and 1,2 drop into a bin marked 3 rejected"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
An order export contains 5,000 records. Three fail validation. Would you import the other 4,997?

> *Guest post by QuietForge Labs. ScriptXeno saved the three files below and ran them on Windows with Node.js 24.20.0 on 22 December 2026: the report and the verification line matched the article exactly. Edited for house style only.*

> **In short:** parse the CSV yourself with strict quoting rules, number records (not lines), reject a record only for its own field errors, hold every record that shares an ID instead of picking a winner, and sum the rest in integer cents. Then make a test that checks the counts *and* the cents, because the wrong four records can still balance by count.
{: .prompt-tip }

Look at order O000001. It appears twice, once for 11.37 and once for 14.11. Which amount should the importer use? Further down the file, an exact copy of order O002700 turns up 2,299 records after the original. Both pairs pass every field check.

We'll build a Node.js check that rejects the three malformed orders, holds all four records with repeated IDs and totals the remaining 4,993 in cents. It writes a small JSON report. You can check every decision before giving an importer access to a database.

Tested 22 December 2026 on Windows x64 with Node.js v26.14.0. All three modules use only the built-in APIs shipped with that version. There are no packages to install. Use a new, empty local directory and save each JavaScript block as the UTF-8 file named above it. You can disconnect from the network for the whole exercise. The commands appear together below.

## Decide what a record means

This export has one row per order. Its columns, in order, are `order_id`, `sku`, `order_date`, `amount` and `note`. An order ID is the letter O followed by six digits. A SKU is three digits, including any leading zeros. The same SKU can belong to many orders. Both identifiers stay strings.

An order date is a calendar day from 2000 through 2099. The amount is a nonnegative price in one agreed currency with exactly two fractional digits, a decimal point and no grouping marks. The note may be empty and may contain punctuation and line breaks. We permit LF and CRLF record separators in the same file. A bare carriage return outside quotes is an error.

Get these rules from the producer before using the results. If the source actually exports one row per line item, two records for the same order may represent two different purchases. Ask for a line identifier and use a composite key. Adding SKU to the order ID will still collapse two legitimate lines for the same product.

## Make a file with known faults

Save this as `make.mjs`. The generator is part of the test: you can inspect every planted fault without downloading sample customer data. It writes a UTF-8 byte order mark (BOM), alternates record separators and deliberately omits the final line break.

```js
import { writeFileSync } from 'node:fs';

const pad = (n, width) => String(n).padStart(width, '0');
function cell(s) {
  return /[",\r\n]/.test(s) ? '"' + s.replaceAll('"', '""') + '"' : s;
}

function order(n) {
  const cents = 1000 + (n * 137) % 130000;
  const id = 'O' + pad(n === 3 ? 1 : n, 6);
  const sku = pad((n * 7) % 1000, 3);
  let date = '2026-11-' + pad(1 + (n - 1) % 30, 2);
  let amount = Math.floor(cents / 100) + '.' + pad(cents % 100, 2);
  let note = 'Route ' + (n % 23);
  if (n === 1) note = 'Bin 4, upper shelf';
  if (n === 2) { date = '2024-02-29'; note = 'Back door\r\nRing twice'; }
  if (n === 3) note = 'Label says "fragile"';
  if (n === 4) { date = '2026-02-30'; amount = '19.995'; }
  if (n === 415) note = 'Café\nWait at gate';
  if (n === 1189) date = '2025-02-29';
  if (n === 3210) amount = '1,2';
  return [id, sku, date, amount, note].map(cell).join(',');
}

let text = '\uFEFForder_id,sku,order_date,amount,note';
for (let row = 1; row <= 5000; row++) {
  text += (row % 2 ? '\r\n' : '\n') + order(row === 4999 ? 2700 : row);
}
writeFileSync('orders.csv', text, { flag: 'wx' });
```

Read the first four orders as a small test case. Records one and three disagree on price. Record two has a real leap day. Record four has both an impossible date and a fraction of a cent. Here's what the report should tell you if you stop after those four:

| Record | Order ID | Amount | Decision |
|---|---|---|---|
| 1 | O000001 | 11.37 | Hold with record 3 |
| 2 | O000002 | 12.74 | Ready, contributes 1,274 cents |
| 3 | O000001 | 14.11 | Hold with record 1 |
| 4 | O000004 | 19.995 | Reject for date and amount |

Now look at the last line of the loop. Record 4,999 is a replay of record 2,700, including its note and price. A rule that compares only adjacent rows won't find it. A rule that compares every field will find this pair but miss the conflicting first pair.

## Number the records the producer can find

Try locating the fourth record by counting newlines. The header uses one physical line. Order two uses two physical lines. Order four starts on physical line six. If a recipient opens the file with an editor and jumps to line four, they land on `Ring twice` and the closing quote. That's why our report numbers data records from one, excluding the header.

The quoting convention comes from [RFC 4180, section 2](https://www.rfc-editor.org/rfc/rfc4180#section-2). A comma inside quotes is data. Two consecutive quotes inside a quoted field represent one literal quote. The mixed record endings are a deliberate extension for this export. We only consume the second character of a CRLF pair when we're outside a quoted field. Replacing every CRLF with LF before parsing would silently modify the second order's note.

Save this as `audit.mjs`. `parse` handles the file structure. `audit` assumes it received the five columns in the agreed order. The `import.meta.main` check runs the file operations only when you launch this module directly. That lets the test import both functions without writing a second report.

```js
import { readFileSync, statSync, writeFileSync } from 'node:fs';
import { TextDecoder } from 'node:util';

const header = ['order_id', 'sku', 'order_date', 'amount', 'note'];
export function parse(bytes) {
  if (bytes.length > 2_000_000) throw Error('file too large');
  const text = new TextDecoder('utf-8', { fatal: true }).decode(bytes);
  const rows = [];
  let fields = [], value = '', quoted = false, closed = false;
  function field() {
    if (fields.length >= 5) throw Error('extra field');
    fields.push(value);
    value = '';
    closed = false;
  }
  function record() {
    field();
    if (fields.length !== 5) throw Error('wrong width');
    if (rows.length >= 10001) throw Error('too many records');
    rows.push(fields);
    fields = [];
  }
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (quoted) {
      if (c !== '"') value += c;
      else if (text[i + 1] === '"') { value += '"'; i++; }
      else { quoted = false; closed = true; }
    } else if (c === ',') {
      field();
    } else if (c === '\n' || c === '\r') {
      if (c === '\r' && text[++i] !== '\n') throw Error('bare CR');
      record();
    } else if (closed) {
      throw Error('text after quote');
    } else if (c === '"') {
      if (value.length) throw Error('quote in unquoted field');
      quoted = true;
    } else {
      value += c;
    }
    if (value.length > 4096) throw Error('field too long');
  }
  if (quoted) throw Error('unclosed quote');
  if (fields.length || value.length || closed) record();
  const names = rows.shift();
  if (!names || header.some((h, i) => names[i] !== h)) throw Error('header');
  return rows;
}

function day(s) {
  if (!/^20\d\d-\d\d-\d\d$/.test(s)) return false;
  const [y, m, d] = s.split('-').map(Number);
  return new Date(Date.UTC(y, m - 1, d)).toISOString().slice(0, 10) === s;
}

export function audit(rows) {
  const rejected = [], rejectedIds = new Set(), groups = new Map();
  rows.forEach(([id, sku, date, amount], i) => {
    const row = i + 1, errors = [];
    if (!/^O\d{6}$/.test(id)) errors.push('order_id');
    if (!/^\d{3}$/.test(sku)) errors.push('sku');
    if (!day(date)) errors.push('order_date');
    if (!/^(?:0|[1-9]\d{0,8})\.\d{2}$/.test(amount)) errors.push('amount');
    if (errors.length) {
      rejected.push({ row, errors });
      rejectedIds.add(id);
      return;
    }
    if (!groups.has(id)) groups.set(id, []);
    groups.get(id).push({ row, cents: BigInt(amount.replace('.', '')) });
  });
  const review = [];
  let ready = 0, readyCents = 0n;
  for (const [id, group] of groups) {
    if (group.length > 1 || rejectedIds.has(id)) {
      review.push(group.map(item => item.row));
    } else {
      ready++;
      readyCents += group[0].cents;
    }
  }
  return { records: rows.length, rejected, review, ready,
    readyCents: readyCents.toString() };
}

if (typeof import.meta.main !== 'boolean') throw Error('Use Node.js v26.14.0');
if (import.meta.main) {
  const file = statSync('orders.csv');
  if (!file.isFile() || file.size > 2_000_000) throw Error('expected small file');
  const report = audit(parse(readFileSync('orders.csv')));
  const json = JSON.stringify(report);
  writeFileSync('report.json', json + '\n', { flag: 'wx' });
  console.log(json);
}
```

## Where should the program stop?

The UTF-8 decoder consumes the initial BOM by default. With `fatal: true`, a broken byte sequence stops the parser. This matters for identifiers: two distinct damaged inputs could otherwise decode to the same text. Avoid trimming every cell as a substitute for removing a BOM. A leading space in an ID is a useful signal that the source changed.

An unclosed quote is a file error. There is no reliable way to decide whether the next newline starts a new order. Continuing from there can invent records out of someone's delivery instructions. The program also stops on blank records, a changed header, the wrong field count or trailing text after a closing quote. Once the five field boundaries are known, an impossible day only invalidates that record. Other orders can still be examined.

The parser holds the file in memory. Its limits are 2,000,000 bytes including the BOM, 10,000 data records and 4,096 UTF-16 code units per field. The example assumes a regular file you control in a private directory. Another process could replace a file between the size check and the read. For uploads or large feeds, use a maintained streaming parser with limits enforced as bytes arrive and preserve the same dialect tests.

## Check dates and amounts before converting

`Date.UTC` normalizes out-of-range components. If you only ask whether it returned a number, February 30 can turn into a perfectly ordinary March date. Compare the resulting UTC calendar day with the original ten characters. The initial pattern also rejects a timestamp; a timestamp needs agreement about which time zone defines the order day.

The amount pattern permits a whole part of zero or a positive integer of up to nine digits without leading padding. It rejects `19.995` because the producer hasn't specified a rounding rule. It also rejects `1,2`. The CSV parser has already done its job by returning that quoted value as one field. Deleting the comma could turn a decimal amount into twelve, and guessing based on one cell could change the meaning of the entire column.

Only after validation do we remove the decimal point and sum integer cents. The report writes that sum as a decimal string because `JSON.stringify` throws on a `BigInt` by default. A downstream check can convert the string straight back to `BigInt` without going through floating point.

## Hold both sides of a collision

We wait until the end before deciding what is ready. An immediate insert of order one would require a compensating action when order three arrives. Here, each key points to all its field-valid records. A group of two contributes two records to review and zero cents to the ready total. There is no automatic deletion or choice of a winner.

What if someone changes the third price to 14.115? Record three now fails the amount check. Discarding it before checking for duplicates would make record one look unique. The `rejectedIds` set remembers that the same ID appeared on a failed row. The report lists record three under `rejected` and holds record one in `review` as a group of one. Each record counts exactly once, whichever order the pair arrives in.

The check compares IDs exactly as supplied. It won't infer that a misspelled ID belongs to another order. Resolve rejects, rerun the whole batch and compare against existing destination keys before a real write. An export can be internally unique and still be a replay of yesterday's import.

## Turn the report into a test

Save this last file as `verify.mjs`. It checks the four-record example, changes one price in memory to exercise the failed partner case, then reads the full report from disk. This catches a missing report, an unexpected output shape and differences between what the program calculated and what the next step will read.

```js
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { parse, audit } from './audit.mjs';

const bytes = readFileSync('orders.csv');
assert.equal(bytes.subarray(0, 3).toString('hex'), 'efbbbf');
const rows = parse(bytes);
assert.equal(rows[0][1], '007');
assert.equal(rows[0][4], 'Bin 4, upper shelf');
assert.equal(rows[1][4], 'Back door\r\nRing twice');
assert.equal(rows[2][4], 'Label says "fragile"');
assert.equal(rows[414][4], 'Café\nWait at gate');
assert.equal(rows[3209][3], '1,2');
assert.deepEqual(rows[2699], rows[4998]);
assert.deepEqual(rows.slice(0, 4).map(r => r[3]), ['11.37', '12.74', '14.11', '19.995']);

const first = rows.slice(0, 4);
assert.deepEqual(audit(first), {
  records: 4, rejected: [{ row: 4, errors: ['order_date', 'amount'] }],
  review: [[1, 3]], ready: 1, readyCents: '1274'
});
const changed = structuredClone(first);
changed[2][3] = '14.115';
assert.deepEqual(audit(changed), {
  records: 4, rejected: [
    { row: 3, errors: ['amount'] },
    { row: 4, errors: ['order_date', 'amount'] }
  ],
  review: [[1]], ready: 1, readyCents: '1274'
});

const report = JSON.parse(readFileSync('report.json', 'utf8'));
assert.deepEqual(report, {
  records: 5000,
  rejected: [
    { row: 4, errors: ['order_date', 'amount'] },
    { row: 1189, errors: ['order_date'] },
    { row: 3210, errors: ['amount'] }
  ],
  review: [[1, 3], [2700, 4999]],
  ready: 4993, readyCents: '317506978'
});
assert.equal(report.records,
  report.ready + report.rejected.length + report.review.flat().length);
assert.deepEqual(audit(rows), report);
assert.throws(() => parse(Buffer.concat([bytes, Buffer.from('\n"open')])),
  /unclosed quote/);
assert.throws(() => parse(Buffer.from([0xff])), TypeError);
console.log('Verified: 4993 ready, 4 held, 3 rejected');
```

With all three files saved, run these commands in that directory:

```bash
node --version
node make.mjs
node audit.mjs
node verify.mjs
```

The generator is silent. The audit prints the following line and saves it as `report.json`:

```json
{"records":5000,"rejected":[{"row":4,"errors":["order_date","amount"]},{"row":1189,"errors":["order_date"]},{"row":3210,"errors":["amount"]}],"review":[[1,3],[2700,4999]],"ready":4993,"readyCents":"317506978"}
```
{: .nolineno .wrap-lines }

The last command should print `Verified: 4993 ready, 4 held, 3 rejected`. Both writers use the exclusive creation flag `wx`. An `EEXIST` error means the destination already exists. For a repeat run, copy the three modules into a fresh directory. Never treat a leftover report from a failed run as current output.

If the test fails, the first failing assertion gives you a place to start. A missing BOM or a different line break in the second note often means an editor rewrote the file on save. Generate a fresh copy and run the audit without opening the CSV. If the rows match but the total differs, compare the two review groups before debugging the arithmetic. Accidentally including just one member of a held pair changes the cents without changing which keys appear in the review list.

Notice the two failures we ask the verifier to produce on purpose. The first appends the beginning of another quoted order in memory and then stops halfway through the field. The second supplies a single byte that cannot start a valid UTF-8 sequence. A version of the parser that silently drops an unfinished record or replaces damaged text may still pass every test on the original export. These checks exercise the point where the program has to refuse to make a report.

## Check the arithmetic before trusting the green line

There are four field errors but only three rejected records. There are two repeated keys but four records on hold. Count records in each bucket and the input reconciles: 4,993 + 4 + 3 = 5,000. Counting field errors as records would leave you trying to explain an extra order.

You can check the cents independently from the generator. Orders one and three hold 1,137 and 1,411 cents. The repeated order at 2,700 contributes 110,900 cents each time. Together those four records account for 224,348 cents. The field-valid records total 317,731,326 cents, leaving 317,506,978 cents outside review. That second control catches a bug that row counts miss: selecting the wrong four records can still balance perfectly by count.

For a useful rehearsal, ask what would happen if you corrected just the fourth order's date. Its amount would still fail. The number of rejected records would stay at three, but the exact error list in the test would change. That's the kind of difference you want the producer to see before approving a correction.

Keep the original export and its report together under the same access controls. Give the producer the record numbers, the failing columns and the definition of a record. Ask whether the conflicting pair is a correction, a split order or a key reused by mistake. Only when those answers are reflected in a new, reconciled batch should the importer get a chance to write.

---

**About the author:** Sherdon is the author and editorial contact for this tutorial at QuietForge Labs. The team publishes [Dataset Schema Check & Normalize](https://apify.com/quietforge/dataset-schema-check-normalize){:rel="nofollow"} on Apify. An AI assistant drafted the guide and code; Sherdon reviewed the text and verified the code and test results.
