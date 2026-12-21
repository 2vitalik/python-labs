<script setup>
import { KINDS } from '../bricks.js'
import { KIND } from '../brickWords.js'
import Icon from './Icon.vue'

// the switches of the bricks' library (T474), all of them in the URL: a search over the name, «для чого», the section and
// what a brick holds in words; one kind; the archived ones shown too — that switch is there while there are any
defineProps({ f: { type: Object, required: true }, archived: { type: Number, default: 0 } })
const emit = defineEmits(['set'])
const chip = (on) => (on ? 'btn-secondary' : 'btn-outline-secondary')
</script>

<template>
  <div class="bbar d-flex flex-wrap align-items-center gap-2 mb-2">
    <label class="bbar-q">
      <Icon name="search" />
      <input type="search" class="form-control form-control-sm" :value="f.q" placeholder="назва, опис, розділ, вміст" aria-label="Пошук цеглинок"
             @input="emit('set', { bq: $event.target.value || undefined })">
    </label>
    <div class="d-flex flex-wrap gap-1" role="group" aria-label="Рід цеглинок">
      <button type="button" class="btn btn-sm chip" :class="chip(!f.kind)" :aria-pressed="!f.kind" @click="emit('set', { kind: undefined })">усі</button>
      <button v-for="k in KINDS" :key="k" type="button" class="btn btn-sm chip" :class="chip(f.kind === k)" :aria-pressed="f.kind === k"
              @click="emit('set', { kind: f.kind === k ? undefined : k })"><Icon :name="KIND[k].icon" /> {{ KIND[k].many }}</button>
    </div>
    <button v-if="archived" type="button" class="bbar-arch ms-auto" :class="{ on: f.arch }" :aria-pressed="f.arch"
            :title="f.arch ? 'Сховати цеглинки з архіву' : 'Показати й цеглинки з архіву — бліді, з «повернути»'"
            @click="emit('set', { arch: f.arch ? undefined : '1' })"><Icon name="archive" /> архів ({{ archived }})</button>
  </div>
</template>

<style scoped>
.bbar-q { position: relative; flex: 1 1 11rem; max-width: 18rem; margin: 0; }
.bbar-q .icon { position: absolute; top: 50%; left: .55rem; transform: translateY(-50%); color: var(--bs-secondary-color); pointer-events: none; }
.bbar-q input { padding-left: 1.75rem; }
.chip { --bs-btn-padding-y: .1rem; --bs-btn-font-size: .8rem; }
.chip .icon { margin-right: .15rem; }
.bbar-arch { display: inline-flex; align-items: center; gap: .3rem; padding: 0; border: 0; background: none; color: var(--bs-secondary-color); font-size: .8rem; white-space: nowrap; }
.bbar-arch:hover { color: var(--bs-body-color); }
.bbar-arch.on { color: var(--bs-body-color); font-weight: 600; }
</style>
