// the free checks of report and code (T456): what bin/checks stored in the row as `checks` — numbers, no model, no grade.
// The thresholds named in `about` are the constants of app/api/check_text.py and check_risk.py: change both.
const CAT = 'Перевірки'
const c = (s) => s.checks
const LEVEL = { empty: { emoji: '⚪', text: 'порожній', color: 'red' }, thin: { emoji: '🟠', text: 'поверхневий', color: 'orange' },
  normal: { emoji: '🟢', text: 'нормальний', color: 'green' }, full: { emoji: '🔵', text: 'докладний', color: 'green' } }
const RISK = { yes: { emoji: '🚩', text: 'перевірити моделлю', color: 'red' }, no: { emoji: '', text: 'ні' } }
const WHERE = { game: 'опис', moments: 'моменти', parts: 'частини', rules: 'правила', claims: 'заявки' }
const day = (iso) => iso && new Date(iso).toLocaleDateString('uk-UA', { day: '2-digit', month: '2-digit' })

const col = (key, type, name, short, about, get, more = {}) => ({ key, type, name, title: name, short, about, cat: CAT, group: CAT, get, ...more })

export const CHECK_COLS = [
  col('rep.text', 'number', 'Обсяг опису', '✏️ Текст', 'Знаків власного тексту: опис гри, «моменти», описи частин, нотатки правил і заявок; '
    + 'рядок, перенесений з еталона, не рахується. Рахує bin/checks.', (s) => c(s)?.rep.text, { fam: 'rep', sum: false,
    hint: (s) => c(s) && [Object.entries(c(s).rep.by).filter(([, n]) => n).map(([k, n]) => `${WHERE[k]} ${n}`).join(' · '),
      c(s).rep.poured && `з еталона ${c(s).rep.poured} — не враховано`].filter(Boolean).join('\n') }),
  col('rep.level', 'enum', 'Рівень опису', '🧾 Опис', 'За обсягом власного тексту: порожній — до 100 знаків, поверхневий — до 800, '
    + 'нормальний — до 3000, докладний — від 3000.', (s) => c(s)?.rep.level, { fam: 'rep', options: LEVEL }),
  col('code.size', 'number', 'Обсяг коду', '📏 Код', 'Непорожніх рядків власного коду Python на останньому коміті; без venv, кешів, '
    + 'бібліотек (lib, vendor…) і згенерованого. Під числом — файлів.', (s) => (c(s)?.code.clone ? c(s).code.lines : undefined),
  { fam: 'code', sum: false, sub: (s) => c(s)?.code.clone && `${c(s).code.files} файлів` }),
  col('code.span', 'number', 'Час роботи над кодом', '📆 Днів', 'Днів між першим і останнім комітом; під числом — комітів усього й '
    + 'скільки з них за добу перед строком останньої минулої лаби; у підказці — найбільша частка коду за одну добу.',
  (s) => (c(s)?.code.commits ? c(s).code.days : undefined), { fam: 'code', sum: false,
    sub: (s) => c(s)?.code.commits && `${c(s).code.commits} комітів${c(s).code.rush ? ` · ${c(s).code.rush} за добу до строку` : ''}`,
    hint: (s) => c(s)?.code.commits && `${day(c(s).code.first)} – ${day(c(s).code.last)}; за одну добу — ${Math.round(c(s).code.day * 100)} % коду` }),
  col('code.scan', 'number', 'Знайдено сканом', '🔍 Скан', 'Картки «Коду», які скан (bin/repos scan) знайшов у репозиторії повністю; '
    + 'під числом — частково й ніде.', (s) => (c(s) && c(s).scan.full + c(s).scan.part + c(s).scan.none ? c(s).scan.full : undefined),
  { fam: 'code', sum: false, sub: (s) => c(s) && c(s).scan.full + c(s).scan.part + c(s).scan.none && `частково ${c(s).scan.part} · нема ${c(s).scan.none}` }),
  col('match', 'number', 'Заявлене є в коді', '🔗 Збіг', 'Скільки заявок студента на картки «Коду» скан підтверджує повністю: '
    + 'відсоток, під ним — «14 з 17». Повернуті заявки не рахуються.', (s) => (c(s)?.match.of ? Math.round((c(s).match.ok / c(s).match.of) * 100) : undefined),
  { sum: false, sub: (s) => c(s)?.match.of && `${c(s).match.ok} з ${c(s).match.of}${c(s).match.part ? `, частково ${c(s).match.part}` : ''}` }),
  col('risk', 'enum', 'Ризик-група', '🚩 Ризик', 'Кого дати перевірити моделлю: оцінку не підтвердив живий захист (онлайн чи на парі), '
    + 'і водночас заявлено щонайменше 6 карток коду, а скан знайшов менше половини; або докладний опис при коді до 200 рядків; '
    + 'або 90 % коду (від 500 рядків) з\'явилось за одну добу. Причина — у підказці. Оцінок не міняє, студентам не видно.',
  (s) => (c(s) ? (c(s).risk.why.length ? 'yes' : 'no') : undefined), { options: RISK, hint: (s) => c(s)?.risk.why.join('\n'),
    sub: (s) => c(s)?.risk.why.length && `станом на ${day(c(s).at)}` }),
]
