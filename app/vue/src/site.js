import { CHECK_COLS } from './checkCols.js'
import EmojiPanel from './components/EmojiPanel.vue'
import StudentCards from './components/StudentCards.vue'
import { FACT_COLS } from './tableFacts.js'
import { FINAL_COLS } from './tableFinal.js'
import { GAME_COLS } from './tableGame.js'
import { MOVED_COLS } from './tableMoved.js'

// what this site is; the platform (core/ui) takes it through start() in main.js

// guide sections in menu order: slug = data/guide/<slug>.md; `page` = own route rendered by GuidePage;
// `pic` — the drawing that stands for the word in a menu of icons (Icon.vue)
export const SECTIONS = [
  { slug: 'labs', path: '/labs', nav: 'Лаби', icon: '🧪', pic: 'flask', page: true },
  { slug: 'game', path: '/games', nav: 'Ігри', icon: '👾', pic: 'games' },  // text on top of the catalog page (GuideHead)
  { slug: 'tasks', path: '/tasks', nav: 'Таски', icon: '🧩', pic: 'puzzle' },
  { slug: 'score', path: '/score', nav: 'Бали', icon: '🪙', pic: 'medal', page: true },
  { slug: 'howto', path: '/howto', nav: 'Здача', icon: '✅', pic: 'done', page: true },
]
const link = (s) => [s.path, s.nav, null, false, s.pic]
export const CHANGES = { slug: 'changes', path: '/changes', nav: 'Що змінилось', page: true }  // not in the menu: linked from the home page
export const dossierTo = (nick) => `/students/${nick}/dossier`
const LABS = [1, 2, 3, 4, 5].map((n) => ({ slug: `lab${n}`, path: `/labs/${n}`, n }))

export default {
  name: 'Python Labs',
  // the menu: [path, text, access, bold, icon] — the icon (a name of Icon.vue) stands for the word in a menu of icons
  links: [
    ...SECTIONS.slice(0, 2).map(link),
    ['/my/game', 'Гра', null, true, 'gamepad'],  // the student's own game — bold, right after the catalog of games «Ігри» (T291 §9)
    ...SECTIONS.slice(2).map(link), ['/lessons', 'Пари', 'admin', false, 'cap'],  // students see it later
    ['/ludopedia', 'Ігротека', 'admin', false, 'books'],  // the corpus of reference games — the teacher's while it is v1 (T260)
    ['/students', 'Студи', 'admin', false, 'users'], ['/deadlines', 'Строки', null, false, 'alarm'], ['/defenses', 'Захисти', null, false, 'shield'], ['/table', 'Звід', null, false, 'table'],  // a student reaches /students as «Ігри студентів» from the games catalog
    ['/activity', 'Актив', null, false, 'chart'], ['/polls', 'Polls', null, false, 'bars'], ['/week', 'Тиждень', null, false, 'calendar'], ['/my/profile', 'Профіль', null, false, 'user'],
  ],
  guide: [...SECTIONS.flatMap((s) => (s.slug === 'labs' ? [s, ...LABS] : [s])), CHANGES],
  colls: {
    student_games: 'гра', game_parts: 'обʼєкт гри', claims: 'заявка', rules: 'правило',
    tasks: 'картка каталогу', games: 'гра каталогу', refs: 'ідея', defenses: 'захист', remarks: 'зауваження',
    defense_days: 'день захистів', defense_turns: 'запис на захист',
  },
  start: { week: true, note: '🐙 GitHub у профілі поки можна не заповнювати — репозиторій створиш, коли обереш гру й назву проєкту' },
  profile: {
    repo: 'https://github.com/username/python-labs',
    github: [
      'Репозиторій має бути <b>приватним</b>, назву оберіть самостійно',
      '<b>Єдиний</b> на всі лаби — це один великий проєкт, без папок Lab1/Lab2',
      '<b>Розшар</b> його на викладача: Settings → Collaborators → <code>2vitalik</code>',
    ],
  },
  students: {
    page: 'Гра', pic: 'gamepad',
    cols: [{ title: 'Гра', text: (s) => s.game.title, to: (s) => `/students/${s.nick}` }],
    facets: [
      { key: 'game', text: '🎮 гра', title: 'Гра створена', about: 'Чи створив студент гру в „Моїй грі“', has: (s) => s.game.id },
      { key: 'review', text: '⏳ є що перевірити', title: 'Є заявки, що чекають вердикту', has: (s) => s.game.waiting, keep: true, table: false },
    ],
    cards: StudentCards,
    inGallery: (s) => s.game.id,  // the gallery is of games: no card without one
    asStudent: { title: 'Ігри студентів', crumbs: [['/method', 'Методичка'], ['/games', 'Ігри']] },
  },
  table: {  // /table, the site's own columns (T240, T470): the game, the defense and the chat (T459), the checks (T456)
    emojiPanel: EmojiPanel,
    cols: [...GAME_COLS, ...FINAL_COLS, ...MOVED_COLS, ...FACT_COLS, ...CHECK_COLS],
    student: dossierTo,  // where a name of the table leads (T540)
    scopes: [  // the two parts of the stream: their credits fall on different days
      { key: '1-2', text: '1–2', title: 'групи 1–2', last: [1, 2] },
      { key: '3-6', text: '3–6', title: 'групи 3–6', last: [3, 4, 5, 6] },
    ],
  },
}
