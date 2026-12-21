<script setup>
import { computed } from 'vue'

import { BRICK } from '../bricks.js'
import { viewsText } from '../brickWords.js'
import { useTable } from '../tableCtx.js'

// the bricks the look names in a panel's kind (T474), a line each: whose its columns or levels are, in how many views it
// stands, «відвʼязати» — what it holds stays here as the view's own, and the brick's later changes no longer come
const props = defineProps({ kind: { type: String, required: true } })
const t = useTable()
const list = computed(() => [t.tied[props.kind]].flat().map((s) => t.brick(s)).filter(Boolean))
</script>

<template>
  <div v-if="list.length" class="bties">
    <div v-for="b in list" :key="b.slug" class="btie">
      <span aria-hidden="true">{{ BRICK }}</span>
      <span class="btie-title" :title="b.about || null">{{ b.title }}</span>
      <span v-if="b.archived_at" class="btie-n" title="Цеглинка в архіві: серед готових її нема, але цей вид і далі її читає">в архіві</span>
      <span v-else class="btie-n">{{ viewsText(t.usesOf(b).length) }}</span>
      <button type="button" class="btie-x" title="Вміст лишиться в цьому виді як свій; зміни цеглинки сюди більше не дійдуть" @click="t.untie(b)">відвʼязати</button>
    </div>
  </div>
</template>

<style scoped>
.bties { display: flex; flex-direction: column; gap: .15rem; margin-bottom: .5rem; }
.btie { display: flex; align-items: center; gap: .35rem; min-width: 0; padding: .1rem .35rem; border-radius: .3rem; background: var(--bs-tertiary-bg); font-size: .8rem; }
.btie-title { min-width: 0; overflow: hidden; font-weight: 600; text-overflow: ellipsis; white-space: nowrap; }
.btie-n { flex-shrink: 0; color: var(--bs-secondary-color); font-size: .7rem; white-space: nowrap; }
.btie-x { flex-shrink: 0; margin-left: auto; padding: 0 .2rem; border: 0; background: none; color: var(--bs-secondary-color); font-size: .72rem;
          text-decoration: underline dotted; text-underline-offset: .2em; white-space: nowrap; }
.btie-x:hover { color: var(--bs-body-color); }
</style>
