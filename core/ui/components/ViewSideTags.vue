<script setup>
import { computed } from 'vue'

import { liveViews } from '../viewStore.js'
import { tagsOf } from '../viewTree.js'

// the tags of the views as chips over the side panel (T460 §6), each with how many views wear it: a click keeps the views
// with that tag, a click again lets them all back. v-model — the tag picked, '' — none
const tag = defineModel({ type: String, default: '' })
const tags = computed(() => tagsOf(liveViews()))
</script>

<template>
  <div v-if="tags.length" class="vside-tags">
    <button v-for="x in tags" :key="x.tag" type="button" class="vside-tag" :class="{ on: tag === x.tag }" :aria-pressed="tag === x.tag"
            :title="tag === x.tag ? 'Зняти — показати всі види' : `Лише види з тегом «${x.tag}»`" @click="tag = tag === x.tag ? '' : x.tag">
      {{ x.tag }}<span class="vside-tn">{{ x.n }}</span></button>
  </div>
</template>

<style scoped>
.vside-tags { display: flex; flex-wrap: wrap; gap: .25rem; margin-bottom: .45rem; }
.vside-tag { padding: 0 .45rem; border: 1px solid var(--bs-border-color); border-radius: 1rem; background: none; color: var(--bs-secondary-color); font-size: .76rem; line-height: 1.5; }
.vside-tag:hover { background: var(--bs-tertiary-bg); color: var(--bs-body-color); }
.vside-tag.on { border-color: var(--bs-secondary); background: var(--bs-secondary); color: var(--bs-body-bg); }
.vside-tn { margin-left: .3rem; opacity: .7; }
</style>
