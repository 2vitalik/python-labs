<script setup>
import { computed, ref, watch } from 'vue'

import { useDragSort } from '../dragSort.js'
import { useTable } from '../tableCtx.js'
import { NAME, sortOf } from '../tableViews.js'
import Icon from './Icon.vue'
import TableHeadMenu from './TableHeadMenu.vue'
import TableHeadName from './TableHeadName.vue'
import TableSortHint from './TableSortHint.vue'

// the grid's head (T315 §3–4, T460 §4, T470 §6): a band over the columns of one group, then a header per column — its icon
// over its word, the full name and what it means under the mouse — and only the marks that say something next to the icon:
// the sort's way (and its level, when there are several), a filter, a grouping. A click
// sorts by the column — its first way, the other way, off; with Shift — as one more level. The small arrow (or the right
// button) opens the column's menu, one for the table; a drag puts the column in another place. `names`, `groups` — how
// «Студент» says them (tableWho.js)
defineProps({ names: { type: Object, required: true }, groups: { type: Object, required: true } })
const t = useTable()
const menu = ref(null)  // { c, el } — the header whose menu is open
const hint = ref(null)  // the header by which «усередині груп» is said
let dropped = 0  // browsers send no click after a drag as a rule; this keeps a stray one from sorting
const CLICK = 'клік — порядок за колонкою (ще раз — навпаки, втретє — зняти; з Shift — ще одним рівнем)\nстрілочка або права кнопка — меню колонки · перетягни — на інше місце'
const drag = useDragSort((from, to) => t.move(t.shown[from.i].id, t.shown[to.i]?.id || ''), { axis: 'x' })
const bands = computed(() => t.shown.reduce((out, c) => {
  if (c.key !== NAME && !out.at(-1)?.who && out.at(-1)?.name === c.group) out.at(-1).span++
  else out.push({ name: c.group, span: 1, who: c.key === NAME })
  return out
}, []))
const levels = computed(() => t.state.sort.map(sortOf).filter((l) => t.col(l.id)))
const marks = computed(() => Object.fromEntries(t.shown.map((c) => {
  const n = levels.value.findIndex((l) => l.id === c.id)
  const m = { sort: n < 0 ? '' : levels.value[n].desc ? 'down' : 'up', level: levels.value.length > 1 ? n + 1 : 0,
              filter: !!t.state.filters[c.id], group: t.state.group.includes(c.id) }
  return [c.key, m.sort || m.filter || m.group ? m : null]
})))
const ended = () => (dropped = Date.now())
watch(() => t.shown, (cols) => {  // its column hidden or turned to another lab: the header it hangs on is gone
  if (menu.value && !cols.some((c) => c.key === menu.value.c.key)) menu.value = null
  if (hint.value && !hint.value.isConnected) hint.value = null
}, { flush: 'post' })
watch(() => t.state.group.length, (n) => n || (hint.value = null))
function sort(c, e) {
  if (Date.now() - dropped < 400) return
  menu.value = null
  t.sortClick(c.id, e.shiftKey)
  // the groups stay and the order goes inside them: said by the header, with the way to have everyone in one list
  hint.value = t.state.group.length && !levels.value.some((l) => l.id === c.id && l.desc !== ['number', 'date'].includes(c.type)) ? e.currentTarget : null
  if (hint.value) t.flash('groups')
}
function open(c, e) {
  hint.value = null
  menu.value = menu.value?.c.key === c.key ? null : { c, el: e.currentTarget.closest('th') }
}
</script>

<template>
  <tr class="bands">
    <th v-for="(b, i) in bands" :key="i" :colspan="b.span" :class="{ name: b.who, stuck: b.who && t.state.stick }">{{ b.name }}</th>
  </tr>
  <tr>
    <th v-for="(c, i) in t.shown" :key="c.key" v-bind="drag.item(i)" class="hd"
        :class="{ name: c.key === NAME, stuck: c.key === NAME && t.state.stick, quiet: t.quiet(c), on: marks[c.key]?.filter, open: menu?.c.key === c.key }"
        :title="[c.title, c.about, c.off, CLICK].filter(Boolean).join('\n')"
        @click="sort(c, $event)" @contextmenu.prevent="open(c, $event)" @dragend="ended">
      <span class="ic">{{ c.icon }}<span v-if="marks[c.key]" class="mk">
        <Icon v-if="marks[c.key].sort" :name="marks[c.key].sort" /><sub v-if="marks[c.key].sort && marks[c.key].level">{{ marks[c.key].level }}</sub>
        <Icon v-if="marks[c.key].filter" name="filter" />
        <Icon v-if="marks[c.key].group" name="layers" />
      </span></span>
      <span class="wd" :class="{ solo: !c.icon }">{{ c.word }}</span><TableHeadName v-if="c.key === NAME" :names :groups />
      <button type="button" class="more" title="Меню колонки" aria-label="Меню колонки" @click.stop="open(c, $event)"><Icon name="more" /></button>
    </th>
  </tr>
  <TableHeadMenu v-if="menu" :key="menu.c.key" :c="menu.c" :anchor="menu.el" @close="menu = null" />
  <TableSortHint v-if="hint" :anchor="hint" @close="hint = null" />
</template>

<style scoped>
.bands th { text-align: center; font-size: .72rem; font-weight: 500; color: var(--bs-secondary-color); border-bottom: 0; padding-bottom: 0; }
.bands th + th { border-left: 1px solid var(--bs-border-color); }
.hd { position: relative; min-width: 2.6rem; text-align: center; font-size: .85rem; line-height: 1.2; vertical-align: top; cursor: pointer; user-select: none; }
.hd.name { text-align: start; vertical-align: bottom; }
.hd:hover { --bs-table-bg: var(--bs-tertiary-bg); }
.hd.on { --bs-table-bg: var(--bs-warning-bg-subtle); }
.hd.open { --bs-table-bg: var(--bs-secondary-bg); }
/* the icon's line in every header, even when there is none: the icons stand level; a long word takes a second line, then «…» */
.ic { display: block; height: 1.3rem; font-size: .95rem; line-height: 1.3rem; white-space: nowrap; }
.wd { display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 2; max-width: 5.5rem; margin: 0 auto; overflow: hidden; overflow-wrap: break-word;
      white-space: normal; font-size: .68rem; font-weight: 500; line-height: 1.25; color: var(--bs-secondary-color); }
.wd.solo { font-size: .76rem; color: var(--bs-body-color); }  /* no icon over it: the word is the head */
.hd.name .wd { display: inline-block; margin: 0; vertical-align: middle; }  /* its arrow stands by the word */
.mk { display: inline-flex; align-items: center; gap: .1rem; margin-left: .15rem; font-size: .68rem; color: var(--bs-secondary-color); vertical-align: middle; }
.mk sub { bottom: 0; margin-left: -.1rem; font-size: .85em; }
/* the menu's arrow lies over the header's corner and takes no room: the columns stay as wide as they were */
.more { position: absolute; top: 0; right: 0; padding: 0 .05rem; border: 0; border-radius: 0 0 0 .3rem; background: var(--bs-secondary-bg);
        color: var(--bs-secondary-color); font-size: .62rem; line-height: 1.5; opacity: 0; transition: opacity .12s; }
.hd:hover .more, .hd.open .more, .more:focus-visible { opacity: 1; }
.more:hover { color: var(--bs-body-color); }
@media (hover: none) { .more { opacity: .55; } }
</style>
