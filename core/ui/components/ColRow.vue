<script setup>
import { computed, ref } from 'vue'

import { vHint } from '../hint.js'
import { mark } from '../pick.js'
import { SRC, twinOf, usedText } from '../tableCatalog.js'
import { useTable } from '../tableCtx.js'
import { NAME } from '../tableViews.js'
import ColQuiet from './ColQuiet.vue'
import ColWhy from './ColWhy.vue'
import Icon from './Icon.vue'

// a column on a line of the catalog (T470 §7): the box says whether the view shows it now — a click adds it at the end
// («Студент» — first) or hides it; its icon and name, a pencil on one's own; where its values come from, in how many views it
// stands, the eye «другорядна» (ColQuiet). Under it, small: what it means, and when there is — why a search
// found it, the column that says the same, why it stands empty on this site. `more` — the family's others under «▸ ще N»
const props = defineProps({ col: { type: Object, required: true }, qs: { type: Array, default: () => [] }, more: { type: Number, default: 0 }, open: Boolean, small: Boolean })
const emit = defineEmits(['more'])
const t = useTable()
const cut = ref(false)  // the about runs past the line: the mouse on it shows it whole
const shown = computed(() => t.shown.find((s) => s.key === props.col.key))
// added to the state's own ids, not the shown ones: a family there (polls:lab) keeps growing with new polls
const flip = () => (shown.value ? t.hide(shown.value.id) : t.show(props.col.id))
const quiet = computed(() => t.quiet(props.col))
const twin = computed(() => twinOf(props.col, t.byKey))
const lit = (s) => mark(s, props.qs)
const FROM = { auto: 'Сайт рахує сам: з профілю, комітів, опитувань, перевірок', hand: 'Ставить викладач', ai: 'Висновок моделі чи агента — варто глянути очима' }
</script>

<template>
  <div class="crow" :class="{ small, off: col.off, quiet: quiet && !shown, found: qs.length }">
    <div class="crow-line">
      <button v-hint="{ title: col.title, text: shown ? 'клік — сховати з виду' : 'клік — додати у вид' }" type="button" class="crow-flip" :class="{ on: shown }"
              :aria-pressed="!!shown" @click="flip">
        <Icon :name="shown ? 'boxcheck' : 'box'" class="crow-box" />
        <span class="crow-icon">{{ col.icon }}</span>
        <span class="crow-name" v-html="lit(col.name)"></span>
      </button>
      <button v-if="col.own" v-hint="`Змінити колонку «${col.name}»`" type="button" class="iact mini" @click="t.ui.field = col.field"><Icon name="pencil" /></button>
      <button v-if="more" type="button" class="more-field crow-more" :aria-expanded="open" @click="emit('more')"><Icon :name="open ? 'down' : 'right'" /> ще {{ more }}</button>
      <span class="crow-meta">
        <span v-hint="FROM[col.src]" class="crow-src" :class="col.src">{{ SRC[col.src] }}</span>
        <span v-hint="'Скільки збережених видів показують цю колонку'" class="crow-used">{{ usedText(t.used(col)) }}</span>
        <ColQuiet v-if="col.key !== NAME" :col="col" />
        <span v-else class="crow-quiet-gap"></span>
      </span>
    </div>
    <div v-if="col.about" v-hint="cut ? col.about : ''" class="crow-sub crow-about" @mouseenter="cut = $event.currentTarget.scrollWidth > $event.currentTarget.clientWidth"
         v-html="lit(col.about)"></div>
    <ColWhy v-if="col.why" :why="col.why" :qs="qs" class="crow-sub" />
    <div v-if="twin" class="crow-sub crow-note">≈ те саме в „{{ twin.name }}“</div>
    <div v-if="col.off" class="crow-sub crow-note"><Icon name="info" /> {{ col.off }}</div>
  </div>
</template>

<style scoped>
.crow { padding: .1rem 0 .2rem; }
.crow-line { display: flex; align-items: center; gap: .2rem; min-width: 0; }
.crow-flip { display: inline-flex; flex: 0 1 auto; align-items: center; gap: .3rem; min-width: 0; padding: .05rem .3rem .05rem .15rem; border: 0; border-radius: .3rem;
             background: none; color: var(--bs-body-color); font-size: .82rem; line-height: 1.4; text-align: start; }
.crow-flip:hover { background: var(--bs-tertiary-bg); }
.crow-box { flex-shrink: 0; color: var(--bs-secondary-color); }
.crow-flip.on .crow-box { color: var(--bs-primary); }
.crow-flip.on .crow-name { font-weight: 600; }
.crow-icon { flex: 0 0 1.3em; text-align: center; }
.crow-name { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.crow-more { display: inline-flex; flex-shrink: 0; align-items: center; gap: .1rem; font-size: .72rem; }
.crow-meta { display: inline-flex; flex-shrink: 0; align-items: center; gap: .35rem; margin-left: auto; padding-left: .3rem; }
.crow-src { padding: 0 .3rem; border-radius: .25rem; color: var(--bs-secondary-color); font-size: .66rem; line-height: 1.45; }
.crow-src.hand { background: color-mix(in srgb, var(--bs-warning) 20%, transparent); color: var(--bs-warning-text-emphasis); }
.crow-src.ai { background: color-mix(in srgb, var(--bs-info) 20%, transparent); color: var(--bs-info-text-emphasis); }
.crow-used { min-width: 4.4rem; color: var(--bs-secondary-color); font-size: .7rem; text-align: right; white-space: nowrap; }
.crow:hover .cq { opacity: 1; }
.crow-quiet-gap { width: 1.1rem; }
.crow-sub { margin-left: 1.3rem; color: var(--bs-secondary-color); font-size: .72rem; line-height: 1.3; }
.crow-about { overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }
.crow.found .crow-about { white-space: normal; }
.crow-note { font-style: italic; }
.crow.small .crow-flip { font-size: .76rem; }
.crow.small .crow-sub { font-size: .68rem; }
.crow.off .crow-icon, .crow.off .crow-name, .crow.quiet .crow-name { opacity: .65; }
</style>
