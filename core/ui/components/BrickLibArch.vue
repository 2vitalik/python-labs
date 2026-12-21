<script setup>
import { computed, inject } from 'vue'

import { archiveBrick } from '../brickStore.js'
import { plural } from '../plural.js'
import { say } from '../viewNotice.js'
import Icon from './Icon.vue'

// the right end of a brick's row (T474): into the archive only while no live view names it — the server refuses it then,
// so the button says why beforehand and keeps the focus for that; an archived brick comes back from here
const props = defineProps({ brick: { type: Object, required: true }, live: { type: Number, default: 0 } })
const lib = inject('viewsLib')
const why = computed(() => (props.live
  ? `Її ${props.live === 1 ? 'називає' : 'називають'} ${props.live} ${plural(props.live, 'вид', 'види', 'видів')} — спершу відвʼяжи її там`
  : 'В архів: зникне зі списків готових. Не видаляється — повернеш звідси'))
// put away, with a line at the page's foot that brings it back — as a view is
const archive = () => !props.live && lib.act(async () => {
  const { slug, title } = props.brick
  await archiveBrick(slug)
  say(`«${title}» — в архіві`, 'повернути', () => archiveBrick(slug, false))
})
</script>

<template>
  <button v-if="brick.archived_at" type="button" class="barch-back" title="Цеглинка знову стане серед готових"
          @click="lib.act(() => archiveBrick(brick.slug, false))"><Icon name="back" /> повернути з архіву</button>
  <button v-else type="button" class="iact" :class="{ off: live }" :aria-disabled="live > 0" :title="why" @click="archive"><Icon name="archive" /></button>
</template>

<style scoped>
.iact.off { opacity: .35; cursor: not-allowed; }
.iact.off:hover { background: none; color: var(--bs-secondary-color); }
.barch-back { display: inline-flex; flex: none; align-items: center; gap: .25rem; padding: .1rem .3rem; border: 0; border-radius: .3rem; background: none;
              color: var(--bs-secondary-color); font-size: .78rem; white-space: nowrap; }
.barch-back:hover { background: var(--bs-tertiary-bg); color: var(--bs-body-color); }
</style>
