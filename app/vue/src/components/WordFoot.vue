<script setup>
import { mark } from '@core/pick.js'
import { picOf } from '../wordPics.js'
import WordPic from './WordPic.vue'

// the word picker's bottom strip (T419): the word under the mouse or the keys — its bigger picture, the sentence's shape,
// a line of help and an example; a word put off says what to use instead. Its height is fixed: nothing in the panel moves
defineProps({ item: Object, dic: String, qs: Array, now: Boolean })
const said = (shape) => /\p{L}/u.test(shape || '')  // «… … …» (a counter's word) tells nothing
</script>

<template>
  <div class="wfoot">
    <template v-if="item">
      <span class="pic"><WordPic :spec="picOf(dic, item.key)" :size="3.4" /></span>
      <span class="txt">
        <span class="name"><b v-html="mark(item.title, qs)" /><span v-if="said(item.shape)" class="shape"> · {{ item.shape }}</span><span v-if="now" class="now"> · зараз</span></span>
        <span v-if="item.off" class="line off">відкладене слово: {{ item.off }}</span>
        <span v-else-if="item.hint" class="line" v-html="mark(item.hint, qs)" />
        <span v-if="item.eg" class="line eg" v-html="mark(item.eg, qs)" />
      </span>
    </template>
    <span v-else class="rest">наведи на слово — тут буде пояснення й приклад</span>
  </div>
</template>

<style scoped>
.wfoot { display: flex; align-items: center; gap: .6rem; height: 4.4rem; padding-top: .4rem; overflow: hidden; border-top: 1px solid var(--bs-border-color-translucent); }
.pic { display: flex; flex-shrink: 0; justify-content: center; width: 7.5rem; }
.txt { display: flex; flex-direction: column; gap: .05rem; min-width: 0; line-height: 1.25; }
.name, .line { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.name { font-size: .85rem; }
.shape, .now { color: var(--bs-secondary-color); font-size: .78rem; }
.line { font-size: .76rem; }
.eg { color: var(--bs-secondary-color); font-style: italic; }
.off { color: var(--bs-warning-text-emphasis); }
.rest { font-size: .78rem; color: var(--bs-secondary-color); }
@media (max-width: 575px) {
  .pic { width: 4.5rem; }
  .line { white-space: normal; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; }
  .eg { display: none; }
}
</style>
