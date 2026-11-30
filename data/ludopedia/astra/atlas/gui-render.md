---
id: gui-render
written: template
kind: catalog
name_ua: "GUI-рендер"
zone: interface/render
games: 57
coin: silver
coin_seen: {}
---
# GUI-рендер

## Суть
Партія йде у вікні (pygame, tkinter, arcade): кожен тип клітини — свій спрайт чи фігура; ходиш клавішами чи мишею у вікні, а не через input() у консолі; кадр перемальовується після ходу чи щокадру, вікно закривається хрестиком без помилки. Стан — «Панель стану», розмір під вікно — «Масштабування поля». Поверх «Поле на екрані» з лаби 1: рахуються обидві.

## Як це буває
| Вісь | Значення в іграх | Гра для кожного значення |
|---|---|---|
| Яка частина поля видима і в якому масштабі | Клітинний real-time з першої особи: рендер коридору з глибиною з 2D-мапи · 3D-вежі · Рендер обʼєму зрізами (z-шари) у консолі або 2D-GUI — ; повноцінний 3D з камерою-орбітою | `roguelike/dungeon-master` · `pencil-logic/skyscrapers` · `build-sim/3d-life` |

У каталозі слотів немає. Для обговорення можна взяти вісь «яка частина поля видима і в якому масштабі».

## Приклади
1. **Dungeon Master** (`roguelike/dungeon-master`) — Клітинний real-time з першої особи: рендер коридору з глибиною з 2D-мапи. [Джерело](<https://en.wikipedia.org/wiki/Dungeon_Master_(video_game)>)
2. **Skyscrapers (Towers, Хмарочоси)** (`pencil-logic/skyscrapers`) — 3D-вежі. [Джерело](<https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/towers.html>)
3. **3D Life (тривимірне «Життя» Картера Бейза)** (`build-sim/3d-life`) — Рендер обʼєму зрізами (z-шари) у консолі або 2D-GUI — ; повноцінний 3D з камерою-орбітою. [Джерело](<https://store.steampowered.com/app/1089890/3D_Life/>)
4. **A Confusing Map** (`thinky/a-confusing-map`) — Автотайл: спрайт дороги з 4 сусідів (бітова маска → кадр + кут) (класика tile-based рендеру). [Джерело](<https://ludipe.itch.io/a-confusing-map>)
5. **Non-Euclidean Minesweeper** · **Для першого прототипу** (`hidden-deduction/non-euclidean-minesweeper`) — Рендер у диску Пуанкаре з панорамуванням (перетворення Мебіуса). [Джерело](<https://store.steampowered.com/app/3380320/NonEuclidean_Minesweeper/>)

## Ціна
Каталог — 🥈. Окремої оцінки, однозначно прив’язаної до цієї механіки, у вибірці не знайдено.

## Сусіди
`status-panel` — Смуга чи бічна панель на ігровому екрані показує разом щонайменше два показники — життя, очки, час, рівень, запас бомб — і оновлюється, щойно вони змінились.

## Непевне
—
