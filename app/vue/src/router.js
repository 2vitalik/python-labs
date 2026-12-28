import ActivityPage from '@core/pages/ActivityPage.vue'
import AttendancePage from '@core/pages/AttendancePage.vue'
import DeadlinesPage from '@core/pages/DeadlinesPage.vue'
import GuidePage from '@core/pages/GuidePage.vue'
import HistoryPage from '@core/pages/HistoryPage.vue'
import LessonEditPage from '@core/pages/LessonEditPage.vue'
import LessonPage from '@core/pages/LessonPage.vue'
import LessonsPage from '@core/pages/LessonsPage.vue'
import LoginPage from '@core/pages/LoginPage.vue'
import MethodPage from '@core/pages/MethodPage.vue'
import MyWeekPage from '@core/pages/MyWeekPage.vue'
import NotFoundPage from '@core/pages/NotFoundPage.vue'
import PollEditPage from '@core/pages/PollEditPage.vue'
import PollMatrixPage from '@core/pages/PollMatrixPage.vue'
import PollPage from '@core/pages/PollPage.vue'
import PollTemplatesPage from '@core/pages/PollTemplatesPage.vue'
import PollsPage from '@core/pages/PollsPage.vue'
import ProfilePage from '@core/pages/ProfilePage.vue'
import StudentEditPage from '@core/pages/StudentEditPage.vue'
import StudentsPage from '@core/pages/StudentsPage.vue'
import TablePage from '@core/pages/TablePage.vue'
import ViewsPage from '@core/pages/ViewsPage.vue'
import WeekPage from '@core/pages/WeekPage.vue'
import { makeRouter } from '@core/router.js'

import AsksPage from './pages/AsksPage.vue'
import CardHistoryPage from './pages/CardHistoryPage.vue'
import Colors2Page from './pages/Colors2Page.vue'
import ColorsPage from './pages/ColorsPage.vue'
import DefensePage from './pages/DefensePage.vue'
import DefensesPage from './pages/DefensesPage.vue'
import DossierPage from './pages/DossierPage.vue'
import GameEditPage from './pages/GameEditPage.vue'
import GameHistoryPage from './pages/GameHistoryPage.vue'
import GamePage from './pages/GamePage.vue'
import GamesPage from './pages/GamesPage.vue'
import HomePage from './pages/HomePage.vue'
import LudoGamePage from './pages/LudoGamePage.vue'
import LudopediaPage from './pages/LudopediaPage.vue'
import MyGamePage from './pages/MyGamePage.vue'
import MyRemarksPage from './pages/MyRemarksPage.vue'
import RefsPage from './pages/RefsPage.vue'
import StudentGamePage from './pages/StudentGamePage.vue'
import TasksPage from './pages/TasksPage.vue'
import { setSandbox } from './sandbox.js'
import { CHANGES, SECTIONS } from './site.js'
import { setEditing } from './teacher.js'

const router = makeRouter([
  { path: '/', component: HomePage },
  ...[...SECTIONS, CHANGES].filter((s) => s.page).map((s) => ({ path: s.path, component: GuidePage, meta: { title: s.nav, slug: s.slug } })),  // the guide is open to all, a guest too (T214)
  { path: '/labs/:n', component: GuidePage, meta: { title: 'Лаби' } },
  { path: '/method', component: MethodPage, meta: { title: 'Методичка' } },
  { path: '/method/history', component: HistoryPage, meta: { title: 'Історія правок', access: 'admin' } },
  { path: '/login', component: LoginPage, meta: { title: 'Вхід' } },
  { path: '/my/profile', component: ProfilePage, meta: { title: 'Профіль', access: 'active' } },
  { path: '/profile', redirect: '/my/profile' },  // old links in bot messages and the guide
  { path: '/my/game', component: MyGamePage, meta: { title: 'Моя гра', access: 'active', wide: 'game' } },  // a student picks their game here; its insides stay the admin's for now (T216)
  { path: '/my/game/history', component: GameHistoryPage, meta: { title: 'Історія гри', access: 'active' } },  // who changed what (T278 §12)
  { path: '/my/week', component: MyWeekPage, meta: { title: 'Мій тиждень', access: 'active' } },
  // meetings with their transcripts: signed-in students read what is published (T218)
  { path: '/lessons', component: LessonsPage, meta: { title: 'Пари', access: 'active', filters: true } },
  { path: '/lessons/new', component: LessonEditPage, meta: { title: 'Нова пара', access: 'admin' } },
  { path: '/lessons/:slug', component: LessonPage, meta: { title: 'Пари', access: 'active' } },
  { path: '/lessons/:slug/edit', component: LessonEditPage, meta: { title: 'Пари', access: 'admin' } },
  { path: '/attendance', component: AttendancePage, meta: { title: 'Відвідування', access: 'admin', wide: true, filters: true } },  // students × lessons, from Zoom (T222)
  // a student's own week; the teacher's summary on the whole window, /week/3 — one day of it (T186)
  { path: '/week/:day(\\d)?', component: WeekPage, meta: { title: 'Тиждень', access: 'active', filters: true, stay: true, wide: 'admin' } },
  // a student sees the slice of these two the API gives them: «Ігри студентів» (site.js students.asStudent)
  { path: '/students', component: StudentsPage, meta: { title: 'Студенти', access: 'active' } },
  { path: '/students/:nick', component: StudentGamePage, meta: { title: 'Студенти', access: 'active', wide: 'game' } },
  { path: '/students/:nick/history', component: GameHistoryPage, meta: { title: 'Історія гри', access: 'active' } },  // the API lets in the owner and the teacher
  { path: '/students/:nick/edit', component: StudentEditPage, meta: { title: 'Студенти', access: 'admin' } },
  { path: '/students/:nick/dossier', component: DossierPage, meta: { title: 'Досьє', access: 'admin' } },  // all the columns of /table know of a student, on one page (T540)
  { path: '/deadlines', component: DeadlinesPage, meta: { title: 'Дедлайни', access: 'admin', wide: true, filters: true } },  // students × labs: who met which deadline (T235)
  { path: '/table', component: TablePage, meta: { title: 'Звід', access: 'admin', wide: 'table', filters: true } },  // students × anything, in views (T240, T315)
  { path: '/table/views', component: ViewsPage, meta: { title: 'Види', access: 'admin', filters: true } },  // the library of those views: folders, origin, versions
  // defenses (T326): the queue for everyone (T448) and the teacher's list, the desk of one defense; a student's remarks with their answers
  { path: '/defenses', component: DefensesPage, meta: { title: 'Захисти', access: 'active' } },
  { path: '/defenses/:id', component: DefensePage, meta: { title: 'Захисти', access: 'admin' } },
  { path: '/my/remarks', component: MyRemarksPage, meta: { title: 'Після захисту', access: 'active' } },  // the result, the grade (T441), the remarks
  { path: '/activity', component: ActivityPage, meta: { title: 'Активність', access: 'admin', filters: true } },
  { path: '/polls', component: PollsPage, meta: { title: 'Опитування', access: 'admin', filters: true } },
  { path: '/polls/new', component: PollEditPage, meta: { title: 'Нове опитування', access: 'admin' } },
  { path: '/polls/templates', component: PollTemplatesPage, meta: { title: 'Шаблони опитувань', access: 'admin' } },
  { path: '/polls/matrix', component: PollMatrixPage, meta: { title: 'Хто як відповідав', access: 'admin', wide: true, filters: true } },
  { path: '/polls/:id', component: PollPage, meta: { title: 'Опитування', access: 'admin' } },
  { path: '/polls/:id/edit', component: PollEditPage, meta: { title: 'Опитування', access: 'admin' } },
  { path: '/ideas', component: RefsPage, meta: { title: 'Знахідки', access: 'active' } },  // students too, not guests (T214)
  { path: '/refs', redirect: '/ideas' },
  { path: '/rules', component: () => import('./pages/RulesGuide.vue'), meta: { title: 'Правила' } },  // how rules are built, the lock inside (T419)
  { path: '/games', component: GamesPage, meta: { title: 'Ігри' } },
  { path: '/games/history', component: CardHistoryPage, meta: { title: 'Історія ігор', kind: 'games', access: 'admin' } },
  { path: '/games/new', component: GameEditPage, meta: { title: 'Нова гра', access: 'admin' } },
  { path: '/games/:slug', component: GamePage, meta: { title: 'Ігри', filters: true } },
  { path: '/games/:slug/edit', component: GameEditPage, meta: { title: 'Ігри', access: 'admin' } },
  // the corpus of reference games (data/ludopedia, T253/T260): the teacher's reading while the descriptions are v1
  // «Ігротека» on screen (T291 §9); the address and the code keep the working name
  { path: '/ludopedia', component: LudopediaPage, meta: { title: 'Ігротека', access: 'admin', wide: true, filters: true } },
  { path: '/ludopedia/:slug', component: LudoGamePage, meta: { title: 'Ігротека', access: 'admin' } },
  { path: '/colors', component: ColorsPage, meta: { title: 'Кольори', access: 'admin' } },
  { path: '/colors2', component: Colors2Page, meta: { title: 'Кольори v2', access: 'admin' } },
  { path: '/tasks', component: TasksPage, meta: { title: 'Таски', wide: true, filters: true } },
  { path: '/tasks/history', component: CardHistoryPage, meta: { title: 'Історія завдань', kind: 'tasks', access: 'admin' } },
  { path: '/tasks/asks', component: AsksPage, meta: { title: 'Запити', access: 'admin' } },  // the cards «за запитом» students added (T319)
  // a card is edited on itself now (T271): the old links land on the catalog, on the card when there is one
  { path: '/tasks/new', redirect: '/tasks' },
  { path: '/tasks/:slug/edit', redirect: (to) => ({ path: '/tasks', query: { q: to.params.slug } }) },
  { path: '/:pathMatch(.*)*', component: NotFoundPage, meta: { title: 'Такої сторінки нема' } },  // the server answers any path with index.html, so 404 is ours to show
])
// the sample's sandbox never outlives its page: else «Моя гра» would read and write the scratch copy (T274 §7)
router.afterEach((to, from) => { if (to.path !== from.path) setSandbox('') })
router.afterEach((to, from) => { if (to.path !== from.path) setEditing('') })  // the same for the teacher in a student's game (T282 Б)
export default router
