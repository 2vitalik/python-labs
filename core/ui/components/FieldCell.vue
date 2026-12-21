<script setup>
import { computed, nextTick, ref, watch } from 'vue'

import { vHint } from '../hint.js'
import { useTable } from '../tableCtx.js'
import { SLOTS, draft, fits, samples } from '../tableLook.js'
import { abs, isRel, rel } from '../tableViews.js'
import ColPick from './ColPick.vue'
import Icon from './Icon.vue'
import Pop from './Pop.vue'
import TableCellLook from './TableCellLook.vue'

// a composite cell put together in the form of one's own column (T473): a line per part — what it is, the column that
// gives it (picked out of the catalog: ColPick, only those that will do), a cross to take it off; under them the cell as
// it will stand, on a few rows of the table — to look at only (inert: its links do not lead away). `form.cell` — a column's
// id per part (tableLook.js toForm); a field on labs says a lab's columns of «this lab». `open` — the part being picked:
// the form's Esc shuts it first
const props = defineProps({ form: { type: Object, required: true }, self: { type: String, default: '' } })
const open = defineModel('open', { type: String, default: '' })
const t = useTable()
const root = ref()
// the picker shut — a pick, Esc, a click aside — and a part taken off hand the focus to that part's button: what had it is
// gone from the page, and the next Esc must be the form's still
const focus = (k) => nextTick(() => root.value?.querySelector(`[data-part="${k}"]`)?.focus())
watch(open, (now, was) => !now && was && focus(was))
function drop(k) {
  props.form.cell[k] = ''
  focus(k)
}
const lab = computed(() => (props.form.scope === 'lab' ? t.state.lab : 0))
const colOf = (id) => t.byKey[abs(id, lab.value)]
function pick(s, c) {
  props.form.cell[s.k] = c.lab && c.lab === lab.value ? rel(c.key, c.lab) : c.key
  open.value = ''
}
const shots = computed(() => (props.form.cell.main || props.form.cell.or ? samples(draft(props.form, t.byKey, t.state.lab), t.rows) : []))
// a field on a student knows no «this lab»: such parts go
watch(() => props.form.scope, (s) => s === 'student' && SLOTS.forEach(({ k }) => isRel(props.form.cell[k]) && (props.form.cell[k] = '')), { immediate: true })
</script>

<template>
  <div ref="root" class="fc">
    <div class="fc-cap">З чого складена клітинка · кожна частина — колонка з каталогу</div>
    <div v-for="s in SLOTS" :key="s.k" class="fc-line">
      <span v-hint="s.hint" class="fc-word">{{ s.word }}</span>
      <Pop :model-value="open === s.k" width="24rem" @update:model-value="(on) => (open = on ? s.k : '')">
        <template #trigger="{ toggle }">
          <button type="button" class="fc-pick" :class="{ none: !form.cell[s.k], gone: form.cell[s.k] && !colOf(form.cell[s.k]) }" :data-part="s.k"
                  :aria-expanded="open === s.k" @click="toggle">
            <template v-if="colOf(form.cell[s.k])">{{ colOf(form.cell[s.k]).icon }} {{ colOf(form.cell[s.k]).name }}</template>
            <template v-else-if="form.cell[s.k]"><Icon name="warn" /> {{ form.cell[s.k] }} — колонки вже нема</template>
            <template v-else>＋ колонка</template>
          </button>
        </template>
        <div class="fc-for">{{ s.word }} — з якої колонки</div>
        <ColPick :only="(c) => fits(s, c, form.scope, self)" @pick="(c) => pick(s, c)" />
      </Pop>
      <button v-if="form.cell[s.k]" type="button" class="iact mini del" title="Прибрати частину" @click="drop(s.k)"><Icon name="x" /></button>
    </div>
    <div class="fc-shots">
      <span class="fc-word">у таблиці</span>
      <span v-for="(v, i) in shots" :key="i" class="fc-shot" :title="v.title"><TableCellLook :v inert /></span>
      <span v-if="!shots.length" class="fc-none">вибери велике значення — тут зʼявиться клітинка</span>
    </div>
  </div>
</template>

<style scoped>
.fc-cap { margin-bottom: .2rem; color: var(--bs-secondary-color); font-size: .72rem; }
.fc-line { display: flex; align-items: center; gap: .4rem; min-height: 1.75rem; font-size: .8rem; }
.fc-line > .pop { min-width: 0; }
.fc-word { flex: 0 0 7.2rem; color: var(--bs-secondary-color); font-size: .78rem; }
.fc-pick { display: block; max-width: 100%; padding: .05rem .5rem; overflow: hidden; border: 1px solid var(--bs-border-color); border-radius: .35rem;
           background: var(--bs-body-bg); color: var(--bs-body-color); text-overflow: ellipsis; white-space: nowrap; }
.fc-pick:hover { background: var(--bs-tertiary-bg); }
.fc-pick.none { border-style: dashed; background: none; color: var(--act-add); }
.fc-pick.gone { border-color: var(--bs-warning-border-subtle); background: var(--bs-warning-bg-subtle); color: var(--bs-warning-text-emphasis); }
.fc-for { margin-bottom: .3rem; color: var(--bs-secondary-color); font-size: .72rem; }
/* as tall with the cells as without: the first part picked moves nothing under the form */
.fc-shots { display: flex; flex-wrap: wrap; align-items: center; gap: .4rem; min-height: 3rem; margin-top: .35rem; padding-top: .35rem;
            border-top: 1px solid var(--bs-border-color-translucent); }
.fc-shot { padding: .15rem .3rem; border: 1px solid var(--bs-border-color-translucent); border-radius: .35rem; background: var(--bs-body-bg); font-size: .95rem; line-height: 1.15; }
.fc-none { color: var(--bs-secondary-color); font-size: .76rem; }
</style>
