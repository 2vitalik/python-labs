// a long free text in a cell reads as a note (T535): the sign and the day it opens with stand apart, the rest goes small under
// them, what is quoted «…» marked — «🤝 10.12: «…» — …». A short one-line text stays a plain value
const SIGN = /^(\p{Extended_Pictographic}[\p{Extended_Pictographic}\u200d\ufe0f]*)?\s*((?:0?[1-9]|[12]\d|3[01])\.(?:0[1-9]|1[0-2])(?:\.\d{2,4})?(?!\d))?:?\s*/u
const LONG = 40
export function note(text) {
  if ([...text].length <= LONG && !text.includes('\n')) return null
  const [lead, mark = '', day = ''] = text.match(SIGN)
  const parts = (mark || day ? text.slice(lead.length) : text).split(/(«[^»]*»)/).filter(Boolean).map((t) => ({ text: t, quote: t[0] === '«' }))
  return { mark, day, parts, quoted: parts.some((p) => p.quote) }
}
