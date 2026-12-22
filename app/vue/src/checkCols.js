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
  col('rep.level', 'enum', 'Рівень опису', '🧾 Опис', 'За обсягом власного тексту: порожній — до 100 знаків, поверхневий — до 1500, '
    + 'нормальний — до 6000, докладний — від 6000.', (s) => c(s)?.rep.level, { fam: 'rep', options: LEVEL }),
  col('code.size', 'number', 'Обсяг коду', '📏 Код', 'Непорожніх рядків власного коду Python на останньому коміті; без venv, кешів, '
    + 'бібліотек (lib, vendor…) і згенерованого. Під числом — файлів.', (s) => (c(s)?.code.clone ? c(s).code.lines : undefined),
  { fam: 'code', sum: false, sub: (s) => c(s)?.code.clone && `файлів: ${c(s).code.files}` }),
  col('code.span', 'number', 'Час роботи над кодом', '📆 Днів', 'Днів між першим і останнім комітом; під числом — комітів усього й '
    + 'скільки з них за добу перед строком останньої минулої лаби; у підказці — найбільша частка коду за одну добу.',
  (s) => (c(s)?.code.commits ? c(s).code.days : undefined), { fam: 'code', sum: false,
    sub: (s) => c(s)?.code.commits && `комітів: ${c(s).code.commits}${c(s).code.rush ? `, за добу до строку ${c(s).code.rush}` : ''}`,
    hint: (s) => c(s)?.code.commits && `${day(c(s).code.first)} – ${day(c(s).code.last)}; за одну добу — ${Math.round(c(s).code.day * 100)} % коду` }),
  col('code.scan', 'number', 'Знайдено сканом', '🔍 Скан', 'Картки «Коду», які скан (bin/repos scan) знайшов у репозиторії повністю; '
    + 'під числом — частково й ніде. Скан, старіший за останній коміт, названо в підказці.',
  (s) => (c(s) && c(s).scan.full + c(s).scan.part + c(s).scan.none ? c(s).scan.full : undefined),
  { fam: 'code', sum: false, sub: (s) => c(s) && c(s).scan.full + c(s).scan.part + c(s).scan.none && `частково ${c(s).scan.part} · нема ${c(s).scan.none}`,
    hint: (s) => c(s)?.scan.stale && 'скан старіший за останній коміт: числа занижені, доки не пройде новий' }),
  col('match', 'number', 'Заявлене є в коді', '🔗 Збіг', 'Скільки заявок студента на картки «Коду» скан підтверджує повністю: '
    + 'відсоток, під ним — «14 з 17». Повернуті заявки не рахуються; картка, яку читає лише модель, — коли в скані є її слово.', (s) => (c(s)?.match.of ? Math.round((c(s).match.ok / c(s).match.of) * 100) : undefined),
  { sum: false, sub: (s) => c(s)?.match.of && `${c(s).match.ok} з ${c(s).match.of}${c(s).match.part ? `, частково ${c(s).match.part}` : ''}` }),
  // the model's word (session L of T453, `checks.llm`: {ok, part, no, of, missing: [{title, why}], file, model, at}) — a hint, not a grade
  col('llm', 'number', 'Підтверджено моделлю', '🧠 Модель', 'Скільки заявок модель знайшла в коді студента: відсоток, під ним — «N з M»; '
    + 'чого не знайдено — у підказці. Лише для ризик-групи.', (s) => (c(s)?.llm?.of ? Math.round((c(s).llm.ok / c(s).llm.of) * 100) : undefined),
  { src: 'ai', sum: false, sub: (s) => c(s)?.llm?.of && `${c(s).llm.ok} з ${c(s).llm.of}${c(s).llm.part ? `, частково ${c(s).llm.part}` : ''}`,
    hint: (s) => c(s)?.llm && [...(c(s).llm.missing || []).map((m) => `✗ ${m.title}${m.why ? ` — ${m.why}` : ''}`), c(s).llm.file && `докази: ${c(s).llm.file}`]
      .filter(Boolean).join('\n') }),
  col('risk', 'enum', 'Ризик-група', '🚩 Ризик', 'Кого дати перевірити моделлю: живого захисту не було, і заявлено ≥ 6 карток коду, '
    + 'а скан знайшов менше половини; або докладний опис при коді < 200 рядків; або ≥ 90 % коду (від 500 рядків) — за одну добу.',
  (s) => (c(s) ? (c(s).risk.why.length ? 'yes' : 'no') : undefined), { options: RISK, hint: (s) => c(s)?.risk.why.join('\n'),
    sub: (s) => c(s)?.risk.why.length && `станом на ${day(c(s).at)}` }),
]
