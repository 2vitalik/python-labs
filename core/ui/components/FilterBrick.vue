<script setup>
import { computed, ref } from 'vue'

import { BRICK } from '../bricks.js'
import { partText, viewsText } from '../brickWords.js'
import { useTable } from '../tableCtx.js'
import { dropCond, setCond } from '../tableWhere.js'
import Icon from './Icon.vue'

// a condition of «Фільтри» that names a brick (T474): «не», the brick's name, ✕ — and under it, quiet, what its filter asks,
// in how many views it stands, «відвʼязати»: its conditions take its place here. One that two levels cannot hold where it
// stands stays a brick, and a note says why for a few seconds — floating, so nothing under it moves
const props = defineProps({ c: { type: Object, required: true }, i: { type: Number, required: true }, j: { type: Number, required: true } })
const t = useTable()
const stuck = ref(false)
let timer = 0
const says = computed(() => partText('filter', props.c.brick.part, t.cols, t.state.lab))
const put = (patch) => t.setWhere(setCond(t.state.where, props.i, props.j, patch))
function untie() {
  if (t.untie(props.c.brick)) return
  stuck.value = true
  clearTimeout(timer)
  timer = setTimeout(() => (stuck.value = false), 6000)
}
</script>

<template>
  <div class="fbrick">
    <div class="fbrick-head">
      <button type="button" class="fbrick-not" :class="{ on: c.not }" :aria-pressed="c.not" @click="put({ not: !c.not })"
              :title="c.not ? '«не»: лишає тих, хто під умову не підходить — клік: як є' : '«не» — навпаки: лишити тих, хто під умову не підходить'">не</button>
      <span aria-hidden="true">{{ BRICK }}</span>
      <span class="fbrick-title" :title="c.brick.about || null">{{ c.brick.title }}</span>
      <button type="button" class="iact mini ms-auto" title="Зняти умову" @click="t.setWhere(dropCond(t.state.where, i, j))"><Icon name="x" /></button>
    </div>
    <div class="fbrick-says" :title="says">{{ says }}</div>
    <div class="fbrick-foot">
      <span v-if="c.brick.archived_at" title="Цеглинка в архіві: серед готових її нема, але цей вид і далі її читає">в архіві</span>
      <span v-else>{{ viewsText(t.usesOf(c.brick).length) }}</span>
      <button type="button" class="fbrick-link" title="Вміст лишиться в цьому виді як свій; зміни цеглинки сюди більше не дійдуть" @click="untie">відвʼязати</button>
    </div>
    <div v-if="stuck" class="fbrick-stuck" role="status">
      <template v-if="c.not">Цю цеглинку тут не розкласти: у ній кілька умов, а «не» стоїть перед усіма разом. Зніми «не» або лиши її цеглинкою.</template>
      <template v-else>Цю цеглинку тут не розкласти: вона складніша за один рядок умов. Зніми сусідні умови або лиши її цеглинкою.</template></div>
  </div>
</template>

<style scoped>
.fbrick { position: relative; flex: 1 1 11rem; min-width: 0; max-width: 100%; }
.fbrick-head { display: flex; align-items: center; gap: .35rem; min-width: 0; margin-bottom: .2rem; }
.fbrick-not { flex-shrink: 0; padding: 0 .3rem; border: 1px solid var(--bs-border-color); border-radius: .3rem; background: none;
              color: var(--bs-tertiary-color); font-size: .72rem; line-height: 1.35; }
.fbrick-not:hover { background: var(--bs-tertiary-bg); color: var(--bs-body-color); }
.fbrick-not.on { background: var(--bs-warning-bg-subtle); border-color: var(--bs-warning-border-subtle); color: var(--bs-body-color); font-weight: 600; }
.fbrick-title { min-width: 0; overflow: hidden; font-weight: 600; text-overflow: ellipsis; white-space: nowrap; }
.fbrick-says { display: -webkit-box; overflow: hidden; color: var(--bs-secondary-color); font-size: .76rem; line-height: 1.35;
               -webkit-box-orient: vertical; -webkit-line-clamp: 2; overflow-wrap: anywhere; }
.fbrick-foot { display: flex; align-items: baseline; gap: .5rem; color: var(--bs-secondary-color); font-size: .7rem; }
.fbrick-link { padding: 0 .15rem; border: 0; background: none; color: var(--bs-secondary-color); font-size: .72rem; text-decoration: underline dotted;
               text-underline-offset: .2em; }
.fbrick-link:hover { color: var(--bs-body-color); }
.fbrick-stuck { position: absolute; z-index: 5; top: calc(100% + .2rem); right: 0; left: 0; padding: .3rem .5rem; border: 1px solid var(--bs-warning-border-subtle);
                border-radius: .375rem; background: var(--bs-body-bg); box-shadow: 0 .25rem .75rem rgb(0 0 0 / .12); font-size: .76rem; line-height: 1.35; }
</style>
