import { fmtWhen } from './labs.js'
import { col } from './tableColsProfile.js'

// the polls' columns (T240, T470 §2): a poll's answers, and where they claim what the site does not see
const Q = 'Опитування'
// what an answer claims, checked against what the site sees — by the answer's emoji (the «Перший дедлайн» poll and its kin)
const BASE = { '🌐': (r) => r.seen, '💬': (r) => r.tg_linked, '🤖': (r) => r.tg_linked, '🐙': (r) => !!r.github, '⬇️': (r) => !!r.repo?.commits }
const FACTS = { ...BASE, '✅': (r) => Object.values(BASE).every((f) => f(r)) }  // «зробив усе» — every fact at once
const claims = (p) => Object.fromEntries(p.options.map((o, i) => [String(i), FACTS[o.emoji]]).filter(([, f]) => f))
// the answers the student gave that the site does not see: «🐙» with no link in the profile
const doubtful = (p, checks) => (r) => (r.polls[p.id]?.ids || []).map(String).filter((id) => checks[id] && !checks[id](r))

export function polls(list) {
  return list.flatMap((p) => {
    const checks = p.says_lab ? {} : claims(p)  // a lab's status poll: its ✅ is «вклався», the verdict's flags weigh it (T340)
    const more = { tags: p.tags, poll: p, fam: `poll.${p.id}` }
    const poll = col(`poll.${p.id}`, Q, 'poll', p.title, p.title, (r) => r.polls[p.id]?.ids.map(String),
      `Відповідь студента в опитуванні «${p.title}»; час голосу — у підказці`, { ...more,
        options: Object.fromEntries(p.options.map((o, i) => [String(i), { emoji: o.emoji || String(i + 1), text: o.text }])),
        hint: (r) => r.polls[p.id] && `голос ${fmtWhen(r.polls[p.id].at)}`, doubt: doubtful(p, checks) })
    if (!Object.keys(checks).length) return [poll]
    return [poll, col(`poll.${p.id}.doubt`, Q, 'bool', 'Розбіжність', '⚖️ Розбіжність', (r) => poll.doubt(r).length > 0,
      'Відповідь не збігається з тим, що бачить сайт: каже «дав GitHub», а посилання в профілі нема', { ...more,
        title: `${p.title}: відповідь розходиться з фактами сайту`,
        hint: (r) => poll.doubt(r).map((id) => `${poll.options[id].emoji} ${poll.options[id].text} — сайт цього не бачить`).join('\n') || (r.polls[p.id] ? 'збігається' : '') })]
  })
}
