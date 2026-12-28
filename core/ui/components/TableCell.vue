<script setup>
import { computed, ref } from 'vue'

import { cell, flip, isLong, subParts } from '../tableCell.js'
import { note } from '../tableNote.js'
import DateChip from './DateChip.vue'
import Icon from './Icon.vue'
import TableCellLook from './TableCellLook.vue'
import TableCellNote from './TableCellNote.vue'
import TableEdit from './TableEdit.vue'
import '../tablePaint.css'

// one cell: the text, a line under it, the hover (tableCell.js); a date reads as a chip (DateChip), a composite cell — as
// TableCellLook. A lab cell asks the grid for the editor; an editable checkmark flips (flip()), another editable cell opens
// its small editor (TableEdit) under itself — but a link that has an address opens it, its pencil edits. An editable cell
// wears a faint dashed frame at rest, a solid one under the mouse
const props = defineProps({ col: { type: Object, required: true }, row: { type: Object, required: true } })
const emit = defineEmits(['pick', 'save'])  // save(value, touch)
const el = ref()
const editing = ref(false)
const v = computed(() => cell(props.col, props.row))
const parts = computed(() => (v.value.sub && !v.value.look ? subParts(v.value.subStrong ? v.value.subPre : v.value.sub) : []))
const paint = computed(() => (v.value.moot ? { sub: v.value.paint } : { big: v.value.paint }))  // the colour goes to the number that counts
// a long free text reads as a note (tableNote.js); an address (`wide`) stays whole
const memo = computed(() => (props.col.type === 'text' && !props.col.wide && !v.value.link && !v.value.logo && v.value.cls !== 'none' ? note(v.value.text) : null))
const editable = computed(() => !!props.col.edit)
const pen = computed(() => editable.value && props.col.type === 'link' && !!v.value.link)
const inner = computed(() => v.value.link && v.value.link.startsWith('/'))
function click() {
  if (props.col.type === 'lab') emit('pick')
  else if (!editable.value || pen.value) return
  else if (props.col.type === 'bool') {
    const f = flip(props.col, props.row)
    emit('save', f.value, !!f.touch)
  } else editing.value = !editing.value
}
function save(value) {
  editing.value = false
  emit('save', value, false)
}
</script>

<template>
  <div ref="el" class="c" :class="[v.cls, { act: editable || col.type === 'lab', still: pen, open: editing, dim: v.dim, moot: v.moot, keep: v.keep, wide: col.wide, long: isLong(v), soft: parts.length > 1 }]" :title="v.title" @click="click">
    <TableCellLook v-if="v.look" :v />
    <RouterLink v-else-if="inner" :to="v.link" class="lnk" :class="paint.big" @click.stop>{{ v.text }}</RouterLink>
    <a v-else-if="v.link" :href="v.link" target="_blank" rel="noopener" class="lnk" :class="paint.big" @click.stop><i v-if="v.logo" class="logo" :class="v.logo" role="img" :aria-label="v.text" /><template v-else>{{ v.text }}</template></a>
    <span v-else-if="v.parts" class="t"><span v-for="(p, i) in v.parts" :key="i" :class="p.cls">{{ p.text }}</span></span>
    <DateChip v-else-if="v.at" :at="v.at" :age="v.age" :title="v.title" />
    <TableCellNote v-else-if="memo" :note="memo" />
    <span v-else class="t" :class="paint.big">{{ v.text }}</span>
    <template v-if="!v.look">
      <small v-if="v.subAt" class="sub"><DateChip plain :pre="v.subPre" :at="v.subAt" /></small>
      <small v-else-if="v.sub" class="sub"><template v-for="(p, i) in parts" :key="i">{{ i ? ' ' : '' }}<span>{{ p }}<b v-if="v.subStrong && i === parts.length - 1" :class="paint.sub">{{ v.subStrong }}</b></span></template></small>
    </template>
    <button v-if="pen" type="button" class="pen" title="Змінити посилання" aria-label="Змінити посилання" @click.stop="editing = !editing"><Icon name="pencil" /></button>
    <TableEdit v-if="editing" :col :row :anchor="el" @save="save" @close="editing = false" />
  </div>
</template>

<style scoped>
.c { position: relative; display: block; min-width: 2.4rem; max-width: 11rem; margin-inline: auto; padding: .15rem .3rem; border: 1px solid transparent; border-radius: .35rem; line-height: 1.15;
     font-size: .95rem; overflow: hidden; text-overflow: ellipsis; }
/* an address cut in its middle is no address: for some the only way to reach them */
.c.wide { max-width: 20rem; }
.c.act { border-style: dashed; border-color: color-mix(in srgb, var(--bs-border-color) 70%, transparent); cursor: pointer; }
.c.act.still { cursor: default; }
/* a cell that may get a line under (a checkmark watching a date) is two lines tall from the start, its one line in the middle:
   «є нове» coming or going moves no row, and the mark stands level with its neighbours */
.c.keep { display: flex; flex-direction: column; justify-content: center; min-height: 2.2rem; }
.c.act:hover, .c.open { border-style: solid; border-color: var(--bs-border-color); background: var(--bs-tertiary-bg); }
.t { display: block; overflow: hidden; text-overflow: ellipsis; }
.sub { display: block; font-size: .66rem; color: var(--bs-secondary-color); white-space: nowrap; }
.sub b { color: var(--bs-body-color); }
.moot .t { color: var(--bs-secondary-color); }
/* one line while the table fits; when it does not, the browser narrows the columns that have where to break (T510 §5): the
   line under — between its parts, a long value — anywhere, to three lines and no narrower than 7rem. A line of parts may be
   a little wider than a value: «комітів: 14, за добу до строку 12» stays whole */
.soft { max-width: 12rem; }
.soft > .sub { white-space: normal; }
.soft > .sub > span { white-space: nowrap; }
.c.long { min-width: 7rem; }
/* a note is read, not glanced at: wider than a value, its small text from the left */
.c:has(> .note) { min-width: 12rem; max-width: 18rem; text-align: start; }
.long > .t, .long > .lnk { display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 3; overflow: hidden; white-space: normal; overflow-wrap: anywhere; }
.none .t { color: var(--bs-tertiary-color); }
.zero .t { color: var(--bs-tertiary-color); }
.num .t { font-variant-numeric: tabular-nums; }
.t > span { margin-right: .15rem; }
.t > .doubt { text-decoration: line-through; text-decoration-color: var(--bs-danger); text-decoration-thickness: 2px; opacity: .7; }
.lnk { text-decoration: none; }
.lnk:hover { text-decoration: underline; }
.logo { display: inline-block; width: 18px; height: 18px; vertical-align: middle; }
.logo.tg { background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Ccircle cx='12' cy='12' r='12' fill='%232aabee'/%3E%3Cpath fill='%23fff' d='M16.906 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z'/%3E%3C/svg%3E") center / contain no-repeat; }
/* an own checkmark: the sign and the day it was set; something new since — the warning's colour */
.tick .t { color: var(--bs-success-text-emphasis); font-size: .85rem; font-variant-numeric: tabular-nums; }
.news { background: var(--bs-warning-bg-subtle); }
.news .t, .news .sub { color: var(--bs-warning-text-emphasis); }
.news .t { font-size: .85rem; font-variant-numeric: tabular-nums; }
.dim .t, .dim .sub { opacity: .55; }
.pen { position: absolute; top: 0; right: 0; padding: 0 .15rem; border: 0; border-radius: 0 0 0 .3rem; background: var(--bs-tertiary-bg);
       color: var(--bs-secondary-color); font-size: .68rem; line-height: 1.4; opacity: 0; transition: opacity .12s; }
.c:hover .pen, .pen:focus-visible { opacity: 1; }
.pen:hover { color: var(--act-edit); }
@media (hover: none) { .pen { opacity: .55; } }
</style>
