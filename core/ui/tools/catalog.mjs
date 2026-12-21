// The catalog of /table columns the server reads (T470 §3): app/api/table_cols.json, sites/ods/api/table_cols.json — built
// from the sites' own site.js. Run from the repo root after a column changes: node core/ui/tools/catalog.mjs
// --check: writes nothing; exit 1 when a file is stale or a rule is broken (a broken rule writes nothing either)
import { writeFileSync } from 'node:fs'
import { relative } from 'node:path'

import { ROOT, SITES, build } from './catalogBuild.mjs'

const check = process.argv.includes('--check')
let fail = false
for (const name of Object.keys(SITES)) {
  const c = await build(name)
  const at = relative(ROOT, c.file)
  for (const b of c.bad) console.log(`${name} · ${b}`)
  const stale = !c.fresh && (check || c.bad.length)
  if (!check && !c.fresh && !c.bad.length) writeFileSync(c.file, c.text)
  console.log(`${name}: ${c.cols.length} колонок, порушень ${c.bad.length} → ${at}${c.fresh ? ' (без змін)' : stale ? ' — застарів' : ' — записано'}`)
  fail ||= c.bad.length > 0 || Boolean(stale && check)
}
if (fail && check) console.log('оновити: node core/ui/tools/catalog.mjs')
process.exit(fail ? 1 : 0)
