<script setup>
import { mark } from '@core/pick.js'
import { picOf } from '../wordPics.js'
import WordPic from './WordPic.vue'

// a word of the dictionary on the rules page (T419): picture, label, the sentence's shape, help, example; the core marked
defineProps({ it: Object, dic: String, qs: Array })
const said = (shape) => /\p{L}/u.test(shape || '')  // «… … …» (a counter's word) tells nothing
</script>

<template>
  <div class="gword">
    <WordPic :spec="picOf(dic, it.key)" :size="2.4" />
    <div class="txt">
      <div><b v-html="mark(it.title, qs)" /><span v-if="it.core" class="core" title="основне: на першому екрані панелі">основне</span></div>
      <div v-if="said(it.shape)" class="shape">{{ it.shape }}</div>
      <div v-if="it.hint" class="small" v-html="mark(it.hint, qs)" />
      <div v-if="it.eg" class="eg" v-html="mark(it.eg, qs)" />
      <div v-if="it.why" class="why" v-html="mark(it.why, qs)" />
    </div>
  </div>
</template>

<style scoped>
.gword { display: flex; gap: .6rem; padding: .4rem 0; }
.gword > :first-child { flex: 0 0 5rem; }
.txt { min-width: 0; line-height: 1.3; }
.core { margin-left: .4rem; padding: 0 .3rem; border-radius: .25rem; background: var(--bs-success-bg-subtle); color: var(--bs-success-text-emphasis); font-size: .66rem; }
.shape, .why { font-size: .75rem; color: var(--bs-secondary-color); }
.eg { font-size: .78rem; font-style: italic; color: var(--bs-secondary-color); }
</style>
