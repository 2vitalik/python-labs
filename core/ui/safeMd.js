import { Marked } from 'marked'

import { esc } from './search.js'

// markdown anyone may have written — a game's description, a note, a report that quotes a student — shown to others (T428):
// the writer's own HTML is shown as text, and of what the renderer made only these tags, attributes and web addresses stay,
// so nothing typed by one reader runs in another's session. The guide and the lectures are the teacher's own: md.js
const TAGS = new Set('A B BLOCKQUOTE BR CODE DEL DIV EM H1 H2 H3 H4 H5 H6 HR I IMG INPUT LI MARK OL P PRE S SPAN STRONG SUB SUP TABLE TBODY TD TH THEAD TR UL'.split(' '))
const ATTRS = new Set(['href', 'src', 'alt', 'title', 'class', 'align', 'start', 'type', 'checked', 'disabled'])
const WEB = new Set(['http:', 'https:', 'mailto:', 'tel:'])
const CODE = new Set(['javascript:', 'vbscript:', 'data:'])
const md = new Marked({ renderer: { html: ({ text }) => (/^<br\s*\/?>$/i.test(text.trim()) ? '<br>' : esc(text)) } })  // a line break is not a threat

// the address as the browser would read it — entities, tabs and cases are its business: javascript:, data: are not the web
export function isWeb(url) {
  try {
    return WEB.has(new URL(url, location.href).protocol)
  } catch {
    return false
  }
}

export function cleanHtml(html) {
  const doc = new DOMParser().parseFromString(html, 'text/html')  // inert: nothing in it loads or runs
  for (const el of [...doc.body.querySelectorAll('*')]) {
    if (!TAGS.has(el.tagName)) el.replaceWith(el.textContent)
    else for (const { name, value } of [...el.attributes]) if (!ATTRS.has(name) || (/^(href|src)$/.test(name) && !isWeb(value))) el.removeAttribute(name)
  }
  return doc.body.innerHTML
}

export const safeMd = (text) => cleanHtml(md.parse(text || ''))

// a link of somebody's making that is code and not an address goes nowhere, wherever on the site it stands
export function guardLinks() {
  const stop = (e) => {
    const a = e.target.closest?.('a[href]')
    if (a && CODE.has(a.protocol)) e.preventDefault()
  }
  for (const type of ['click', 'auxclick']) document.addEventListener(type, stop, true)
}
