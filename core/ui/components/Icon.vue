<script setup>
// line icons of one style on a 16×16 grid, drawn by hand — no icon package; a new icon is a new line here
defineProps({ name: String })
const PATHS = {
  plus: '<circle cx="8" cy="8" r="6.5"/><path d="M8 5v6M5 8h6"/>',
  minus: '<circle cx="8" cy="8" r="6.5"/><path d="M5 8h6"/>',
  done: '<circle cx="8" cy="8" r="6.5"/><path d="M5 8.3l2.1 2.1L11 6"/>',
  check: '<path d="M3 8.5l3.2 3.2L13 4.8"/>',
  // a checkbox ticked and empty — «all» and «none» of a list of them (T348); a lock — on for good
  boxcheck: '<rect x="2.5" y="2.5" width="11" height="11" rx="2.2"/><path d="M5.2 8.2l2 2 3.7-4"/>',
  box: '<rect x="2.5" y="2.5" width="11" height="11" rx="2.2"/>',
  lock: '<rect x="3.5" y="7" width="9" height="6.5" rx="1.3"/><path d="M5.5 7V5.3a2.5 2.5 0 0 1 5 0V7"/>',
  x: '<path d="M4 4l8 8M12 4l-8 8"/>',
  // a verdict at a glance (T428): filled in the text's colour, the sign in white — enough, not enough; and a mind-this sign
  good: '<circle cx="8" cy="8" r="7.2" fill="currentColor" stroke="none"/><path d="M4.8 8.4l2.2 2.2 4.2-4.8" stroke="#fff" stroke-width="1.7"/>',
  bad: '<circle cx="8" cy="8" r="7.2" fill="currentColor" stroke="none"/><path d="M5.5 5.5l5 5M10.5 5.5l-5 5" stroke="#fff" stroke-width="1.7"/>',
  warn: '<path d="M8 2.2l6.3 11.1H1.7z"/><path d="M8 6.6v3.1"/><path d="M8 11.5h.01" stroke-width="1.9"/>',
  pencil: '<path d="M11.2 2.3l2.5 2.5L5.5 13H3v-2.5z"/><path d="M9.7 3.8l2.5 2.5"/>',
  trash: '<path d="M2.5 4.5h11M6 4.5V3h4v1.5M4 4.5l.7 8.5h6.6l.7-8.5M6.7 7v4M9.3 7v4"/>',
  move: '<path d="M2 8h8M7 5l3 3-3 3M13.5 3v10"/>',
  image: '<rect x="2" y="3" width="12" height="10" rx="1.5"/><circle cx="5.6" cy="6.4" r="1"/><path d="M2.5 11.5l3.5-3 2.5 2 2-1.5 3 2.5"/>',
  down: '<path d="M4 6l4 4 4-4"/>',
  right: '<path d="M6 4l4 4-4 4"/>',
  left: '<path d="M10 4L6 8l4 4"/>',
  link: '<path d="M6.8 9.2a2.5 2.5 0 0 0 3.5 0l2-2a2.5 2.5 0 0 0-3.5-3.5l-.8.8"/><path d="M9.2 6.8a2.5 2.5 0 0 0-3.5 0l-2 2a2.5 2.5 0 0 0 3.5 3.5l.8-.8"/>',
  note: '<path d="M2.5 3.5h11v7h-6l-3 2.5v-2.5h-2z"/>',
  eye: '<path d="M1.5 8S4 3.5 8 3.5 14.5 8 14.5 8 12 12.5 8 12.5 1.5 8 1.5 8z"/><circle cx="8" cy="8" r="2"/>',
  eyeoff: '<path d="M1.5 8S4 3.5 8 3.5 14.5 8 14.5 8 12 12.5 8 12.5 1.5 8 1.5 8z"/><circle cx="8" cy="8" r="2"/><path d="M3 13.5L13 2.5"/>',
  stop: '<rect x="4" y="4" width="8" height="8" rx="1"/>',
  eraser: '<path d="M6.8 13.5h6.7M2.8 10.3l6-6.3 4 3.8-5.4 5.7H5.2z"/><path d="M6.2 7.2l4 3.8"/>',
  brush: '<path d="M13.5 2.5l-6 6.2 1.8 1.8 6-6.2z" transform="translate(-1.5 0)"/><path d="M6 9.2c-1.6.1-2.3 1.2-2.4 2.3-.1.9-.5 1.5-1.1 1.9 1.9.5 4.6 0 4.9-2.6"/>',
  bucket: '<path d="M3.2 7.6L7.6 3.2l5.2 5.2-4.4 4.4a1.2 1.2 0 0 1-1.7 0L3.2 9.3a1.2 1.2 0 0 1 0-1.7z"/><path d="M3 8.3h9.6"/><path d="M13.6 11.2c.6.9.9 1.5.9 2a.9.9 0 0 1-1.8 0c0-.5.3-1.1.9-2z"/>',
  broom: '<path d="M13.5 2.5L8.6 7.4"/><path d="M6.4 6.6l3 3c-.4 1.9-1.6 3.4-3.6 4.4-1.4-.6-2.9-2-3.8-3.8 1-2 2.5-3.2 4.4-3.6z"/><path d="M4.6 12.3l1.6-1.6"/>',
  sliders: '<path d="M2.5 4.5h5.5M12 4.5h1.5M2.5 11.5H4M8 11.5h5.5"/><circle cx="10" cy="4.5" r="1.7"/><circle cx="6" cy="11.5" r="1.7"/>',
  back: '<path d="M5.5 3.5l-3 3 3 3"/><path d="M3 6.5h6a3.5 3.5 0 0 1 0 7H7"/>',
  // a step forward again; a panel at the page's side; a look kept (T460)
  fwd: '<path d="M10.5 3.5l3 3-3 3"/><path d="M13 6.5H7a3.5 3.5 0 0 0 0 7h2"/>',
  side: '<rect x="2" y="3" width="12" height="10" rx="1.5"/><path d="M6.3 3v10"/><path d="M3.8 5.8h.9M3.8 8h.9"/>',
  disk: '<path d="M3.2 2.5h7.6l2.7 2.7v7.6a.7.7 0 0 1-.7.7H3.2a.7.7 0 0 1-.7-.7V3.2a.7.7 0 0 1 .7-.7z"/><path d="M5.2 2.5v3.3h4.6V2.5M5 13.5V9.3h6v4.2"/>',
  table: '<rect x="2.5" y="2.5" width="11" height="11" rx="1"/><path d="M2.5 6.5h11M2.5 10h11M6.5 2.5v11"/>',
  menu: '<path d="M3 4.5h10M3 8h10M3 11.5h10"/>',
  list: '<path d="M5.5 4h8M5.5 8h8M5.5 12h8"/><path d="M2.5 4h.01M2.5 8h.01M2.5 12h.01" stroke-width="2"/>',
  search: '<circle cx="7" cy="7" r="4.5"/><path d="M10.5 10.5L14 14"/>',
  open: '<path d="M9 3h4v4M13 3L7.5 8.5"/><path d="M11 9.5V13H3V5h3.5"/>',
  unfold: '<path d="M4.5 6L8 3l3.5 3M4.5 10L8 13l3.5-3"/>',
  fold: '<path d="M4.5 3L8 6l3.5-3M4.5 13L8 10l3.5 3"/>',
  help: '<circle cx="8" cy="8" r="6.5"/><path d="M6.2 6.3a1.9 1.9 0 1 1 2.6 1.8c-.5.3-.8.6-.8 1.3"/><path d="M8 11.6h.01" stroke-width="2"/>',
  keys: '<rect x="1.5" y="4" width="13" height="8.5" rx="1.5"/><path d="M5 10h6"/><path d="M4.3 7h.01M6.8 7h.01M9.2 7h.01M11.7 7h.01" stroke-width="2"/>',
  clock: '<circle cx="8" cy="8" r="6.5"/><path d="M8 4.5V8l2.3 1.5"/>',
  arrow: '<path d="M2.5 8h11M9.5 4l4 4-4 4"/>',
  arrowdown: '<path d="M8 2.5v11M4 9.5l4 4 4-4"/>',
  up: '<path d="M4 10l4-4 4 4"/>',
  top: '<path d="M3.5 2.5h9M8 13.5v-8M4.5 8.5L8 5l3.5 3.5"/>',
  bolt: '<path d="M9.2 1.8L3.8 9h3.9l-.9 5.2L12.2 7H8.3z"/>',
  more: '<path d="M3.5 8h.01M8 8h.01M12.5 8h.01" stroke-width="2.2"/>',
  short: '<path d="M3 3.5h10M3 7h10"/><path d="M3 10.5h10M3 13.5h10" opacity=".35"/>',
  lines: '<path d="M3 3.5h10M3 7h10M3 10.5h10M3 13.5h10"/>',
  cols1: '<rect x="4" y="2.5" width="8" height="11" rx="1"/>',
  cols2: '<rect x="2" y="2.5" width="5" height="11" rx="1"/><rect x="9" y="2.5" width="5" height="11" rx="1"/>',
  cols3: '<rect x="1.5" y="2.5" width="3.4" height="11" rx=".8"/><rect x="6.3" y="2.5" width="3.4" height="11" rx=".8"/><rect x="11.1" y="2.5" width="3.4" height="11" rx=".8"/>',
  // cards in columns, each under the one above · in rows, each row from one line (T296 §6)
  heap: '<rect x="2" y="2.5" width="5" height="6" rx="1"/><rect x="2" y="10" width="5" height="3.5" rx="1"/><rect x="9" y="2.5" width="5" height="3.5" rx="1"/><rect x="9" y="7.5" width="5" height="6" rx="1"/>',
  rows: '<rect x="2" y="2.5" width="5" height="4" rx="1"/><rect x="9" y="2.5" width="5" height="2.5" rx="1"/><rect x="2" y="9.5" width="5" height="2.5" rx="1"/><rect x="9" y="9.5" width="5" height="4" rx="1"/>',
  // cards in full · folded to their heads (T296 §7)
  cardsopen: '<rect x="2.5" y="2" width="11" height="12" rx="1.3"/><path d="M2.5 5.2h11M5 8.2h6M5 10.8h4"/>',
  cardsshut: '<rect x="2.5" y="2.5" width="11" height="4" rx="1.3"/><rect x="2.5" y="9.5" width="11" height="4" rx="1.3"/>',
  // a card of the catalog (T296 §14): what a claim is, in its category's colour wherever it is mentioned
  card: '<rect x="3" y="1.8" width="10" height="12.4" rx="1.6"/><circle cx="8" cy="6.6" r="2.1"/><path d="M5.6 11.2h4.8"/>',
  info: '<circle cx="8" cy="8" r="6.5"/><path d="M8 7.4V11"/><path d="M8 5h.01" stroke-width="2"/>',
  hash: '<path d="M6.4 2.5L5 13.5M11 2.5L9.6 13.5M3 5.8h10.5M2.5 10.2H13"/>',
  copy: '<rect x="5.5" y="5.5" width="8" height="8" rx="1.2"/><path d="M3.5 10.5H3a1 1 0 0 1-1-1V3a1 1 0 0 1 1-1h6.5a1 1 0 0 1 1 1v.5"/>',
  send: '<path d="M14 2L7 9M14 2L9.5 14 7 9 2 6.5z"/>',
  refresh: '<path d="M13.5 8a5.5 5.5 0 1 1-1.6-3.9"/><path d="M13.5 2.5v3h-3"/>',
  repeat: '<path d="M3 7a5 5 0 0 1 8.8-2.6L13 5.8"/><path d="M13 2.8v3h-3"/><path d="M13 9a5 5 0 0 1-8.8 2.6L3 10.2"/><path d="M3 13.2v-3h3"/>',
  download: '<path d="M8 2.5v8M4.5 7.5L8 11l3.5-3.5M3 13.5h10"/>',
  upload: '<path d="M8 11V3M4.5 6L8 2.5 11.5 6M3 13.5h10"/>',
  play: '<path d="M5 3.5v9l7.5-4.5z"/>',
  pause: '<path d="M5.5 3.5v9M10.5 3.5v9"/>',
  star: '<path d="M8 2l1.8 3.9 4.2.5-3.1 2.9.8 4.2L8 11.4l-3.7 2.1.8-4.2L2 6.4l4.2-.5z"/>',
  starfill: '<path d="M8 2l1.8 3.9 4.2.5-3.1 2.9.8 4.2L8 11.4l-3.7 2.1.8-4.2L2 6.4l4.2-.5z" fill="currentColor"/>',
  // the views of /table (T315): put away, kept on the tabs, a folder, a tag, levels of sort, rows in groups, what a view
  // was made from, two side by side
  archive: '<rect x="2" y="3" width="12" height="3.2" rx=".8"/><path d="M3.2 6.2v6.3a1 1 0 0 0 1 1h7.6a1 1 0 0 0 1-1V6.2M6.5 9h3"/>',
  pin: '<path d="M9.5 2.5l4 4-2 .6-2.3 2.3.3 2.8-1.2 1.2-5.6-5.6 1.2-1.2 2.8.3 2.3-2.3z"/><path d="M5.3 10.7L2.5 13.5"/>',
  folder: '<path d="M2 4.5a1 1 0 0 1 1-1h3.2l1.5 1.7H13a1 1 0 0 1 1 1v5.8a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1z"/>',
  folderin: '<path d="M2 4.5a1 1 0 0 1 1-1h3.2l1.5 1.7H13a1 1 0 0 1 1 1v5.8a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1z"/><path d="M5.3 9.1h5M8.5 7.3l1.8 1.8-1.8 1.8"/>',  // «у папку» (T497)
  tag: '<path d="M2.5 3.5a1 1 0 0 1 1-1h4.2l6 6-5.2 5.2-6-6z"/><path d="M5.6 5.6h.01" stroke-width="2"/>',
  sort: '<path d="M4.5 13.5v-11M2 5l2.5-2.5L7 5"/><path d="M11.5 2.5v11M9 11l2.5 2.5L14 11"/>',
  layers: '<path d="M2.5 3.5h11M5.5 8h8M5.5 12.5h8"/><path d="M2.5 6.2v6.3"/>',
  branch: '<circle cx="4" cy="3.5" r="1.6"/><circle cx="4" cy="12.5" r="1.6"/><circle cx="12" cy="6" r="1.6"/><path d="M4 5.1v5.8M12 7.6c0 2.4-3 2.4-8 3.3"/>',
  compare: '<rect x="2" y="3" width="4.5" height="10" rx="1"/><rect x="9.5" y="3" width="4.5" height="10" rx="1"/><path d="M7.3 8h1.4"/>',
  filter: '<path d="M2.5 3.5h11L9.5 8.5v4l-3 1.5V8.5z"/>',
  bell: '<path d="M4 11V7.5a4 4 0 0 1 8 0V11l1.2 1.5H2.8z"/><path d="M6.8 14a1.3 1.3 0 0 0 2.4 0"/>',
  grip: '<path d="M6 4h.01M10 4h.01M6 8h.01M10 8h.01M6 12h.01M10 12h.01" stroke-width="2"/>',
  spark: '<path d="M7 2.5l1.2 3.3L11.5 7 8.2 8.2 7 11.5 5.8 8.2 2.5 7l3.3-1.2z"/><path d="M12.2 10l.6 1.6 1.6.6-1.6.6-.6 1.6-.6-1.6-1.6-.6 1.6-.6z"/>',
  grid: '<rect x="2.5" y="2.5" width="4.5" height="4.5" rx="1"/><rect x="9" y="2.5" width="4.5" height="4.5" rx="1"/><rect x="2.5" y="9" width="4.5" height="4.5" rx="1"/><rect x="9" y="9" width="4.5" height="4.5" rx="1"/>',
  // the menu as icons (T291 §9): one drawing per page, the same on every system
  book: '<path d="M8 4.2C6.5 3.2 4.5 3 2.5 3.3v8.9c2-.3 4-.1 5.5.9 1.5-1 3.5-1.2 5.5-.9V3.3c-2-.3-4-.1-5.5.9zM8 4.2v8.9"/>',
  full: '<path d="M3 6.5V3h3.5M13 6.5V3H9.5M3 9.5V13h3.5M13 9.5V13H9.5"/>',
  sigma: '<path d="M12 3.5H4.5L8.5 8l-4 4.5H12"/>',  // a formula
  // the student's own game: a controller with grips — as tall as the other drawings (T296 §1)
  gamepad: '<path d="M4.8 3.8h6.4a3.7 3.7 0 0 1 3.7 3.7v1.9a3 3 0 0 1-5.3 1.9l-.6-.8H7l-.6.8a3 3 0 0 1-5.3-1.9V7.5a3.7 3.7 0 0 1 3.7-3.7z"/><path d="M3.9 7.6h2.7M5.25 6.25v2.7"/><path d="M10.3 6.9h.01M11.9 8.4h.01" stroke-width="2"/>',
  // many games — the catalog to choose from (T294 §16): a game's face on a card in front of another; «Гра» — one's own, the gamepad
  games: '<path d="M5.5 3h7a1.5 1.5 0 0 1 1.5 1.5v7"/><rect x="2" y="5.5" width="9.5" height="8.5" rx="1.5"/><path d="M5 9.2h.01M8.5 9.2h.01" stroke-width="2"/><path d="M5.2 11.6h3.1"/>',
  invader: '<path d="M4.5 2.8L5.8 5M11.5 2.8L10.2 5"/><rect x="3" y="5" width="10" height="5.5" rx="1.5"/><path d="M5.9 7.7h.01M10.1 7.7h.01" stroke-width="2"/><path d="M4.5 10.5v2.5M8 10.5v1.6M11.5 10.5v2.5"/>',
  flask: '<path d="M6 2.5h4M6.5 2.5v4L3 12.4a.9.9 0 0 0 .8 1.3h8.4a.9.9 0 0 0 .8-1.3L9.5 6.5v-4"/><path d="M4.8 10h6.4"/>',
  puzzle: '<path d="M3 6h2.6a1.7 1.7 0 1 1 2.8 0H11v2.6a1.7 1.7 0 1 1 0 2.8V14H3z"/>',
  medal: '<circle cx="8" cy="6" r="3.8"/><path d="M5.8 9.2L4.5 14 8 12.2l3.5 1.8-1.3-4.8"/>',
  shield: '<path d="M8 1.8l5 1.7v4.2c0 3-2 5.3-5 6.5-3-1.2-5-3.5-5-6.5V3.5z"/><path d="M5.8 8l1.6 1.6 2.9-3"/>',
  cap: '<path d="M1.5 6.3L8 3l6.5 3.3L8 9.6z"/><path d="M4.3 8v3c1 1 2.3 1.5 3.7 1.5s2.7-.5 3.7-1.5V8M14.5 6.3V10"/>',
  books: '<path d="M2.8 2.5h2.7v11H2.8zM5.5 2.5h2.7v11H5.5z"/><path d="M9.4 4.3l2.4-.7 2.6 9.3-2.4.7z"/>',
  alarm: '<circle cx="8" cy="8.8" r="5"/><path d="M8 6.3V9l1.8 1.1M2.3 4.3l2.3-1.9M13.7 4.3l-2.3-1.9"/>',
  chart: '<path d="M2.5 2.5v11h11"/><path d="M5 10l2.5-3 2 1.5 3.5-4"/>',
  bars: '<path d="M3.5 13V8.5M8 13V3.5M12.5 13V6"/>',
  calendar: '<rect x="2.5" y="3.5" width="11" height="10" rx="1.2"/><path d="M2.5 6.8h11M5.5 2v3M10.5 2v3"/>',
  user: '<circle cx="8" cy="5.5" r="2.8"/><path d="M2.5 13.5c.6-2.8 2.8-4 5.5-4s4.9 1.2 5.5 4"/>',
  users: '<circle cx="6" cy="5.5" r="2.4"/><path d="M1.5 13c.5-2.4 2.2-3.5 4.5-3.5s4 1.1 4.5 3.5"/><path d="M10.5 3.3a2.4 2.4 0 0 1 0 4.5M12.2 9.8c1.3.5 2 1.6 2.3 3.2"/>',
  // the blocks inside a game's cards (T301 §5): the parameters — two bars filled to their values, as a game's health and
  // mana (T304: the dial read as cut off), the states — a half-lit circle, a mechanic — a cog, «Переходи й дії» — the arrow
  // of «go on there», the elements of a window — a button, a knob and a slider
  stats: '<rect x="2" y="2.5" width="12" height="3.2" rx="1.6"/><rect x="2" y="10.3" width="12" height="3.2" rx="1.6"/><rect x="2" y="2.5" width="7.5" height="3.2" rx="1.6" fill="currentColor" stroke="none"/><rect x="2" y="10.3" width="4.5" height="3.2" rx="1.6" fill="currentColor" stroke="none"/>',
  half: '<circle cx="8" cy="8" r="5.6"/><path d="M8 2.4a5.6 5.6 0 0 0 0 11.2z" fill="currentColor" stroke="none"/>',
  cog: '<path d="M12.9 8.5l1.4.7-1 2.4-1.5-.5-.7.7.5 1.5-2.4 1-.7-1.4h-1l-.7 1.4-2.4-1 .5-1.5-.7-.7-1.5.5-1-2.4 1.4-.7v-1l-1.4-.7 1-2.4 1.5.5.7-.7-.5-1.5 2.4-1 .7 1.4h1l.7-1.4 2.4 1-.5 1.5.7.7 1.5-.5 1 2.4-1.4.7z"/><circle cx="8" cy="8" r="2.1"/>',
  goto: '<path d="M3.5 2.8v4.4a2.8 2.8 0 0 0 2.8 2.8h7"/><path d="M10.3 7l3 3-3 3"/>',
  widgets: '<rect x="2.5" y="2.5" width="5" height="5" rx="1.2"/><circle cx="11.2" cy="5" r="2.5"/><path d="M2.5 12h11"/><circle cx="9.3" cy="12" r="1.6" fill="currentColor"/>',
  // a window of the game: bare, or with its screenshot — the body filled
  win: '<rect x="2" y="3" width="12" height="10" rx="1.5"/><path d="M2 6h12"/>',
  winshot: '<rect x="2" y="3" width="12" height="10" rx="1.5"/><path d="M2 6h12"/><rect x="4" y="7.6" width="8" height="3.6" rx=".5" fill="currentColor" stroke="none"/>',
}
</script>

<template>
  <svg class="icon" viewBox="0 0 16 16" width="1em" height="1em" fill="none" stroke="currentColor" stroke-width="1.5"
       stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" v-html="PATHS[name]" />
</template>

<style>
.icon { flex-shrink: 0; vertical-align: -.125em; }
</style>
