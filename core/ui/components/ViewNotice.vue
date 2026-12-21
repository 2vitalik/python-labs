<script setup>
import { onBeforeUnmount, ref, watch } from 'vue'

import { hush, notice } from '../viewNotice.js'

// one quiet line at the page's foot (T460 §6): what was just done to a view and a way to take it back — «в архіві ·
// повернути». It floats, moves nothing and goes by itself; the mouse over it keeps it
const busy = ref(false)
const error = ref('')
let timer = 0
const hold = () => clearTimeout(timer)
const wait = () => { hold(); if (notice.text) timer = setTimeout(hush, notice.ms || 9000) }
watch(() => notice.at, () => { error.value = ''; wait() })
onBeforeUnmount(() => { hold(); hush() })
async function act() {
  busy.value = true
  try {
    const at = notice.at
    await notice.run()
    if (notice.at === at) hush()  // the action may say a line of its own («у папці „Чернетки“ · на вкладки»): that one stays
  } catch (e) {
    error.value = e.message
  } finally {
    busy.value = false
  }
}
</script>

<template>
  <Teleport to="body">
    <div v-if="notice.text" class="vnotice shadow" role="status" @mouseenter="hold" @mouseleave="wait">
      <span>{{ notice.text }}</span>
      <button v-if="notice.act" type="button" class="btn btn-sm btn-outline-secondary py-0" :disabled="busy" @click="act">{{ notice.act }}</button>
      <span v-if="error" class="text-danger">{{ error }}</span>
      <button type="button" class="btn-close" aria-label="Закрити" title="Закрити" @click="hush"></button>
    </div>
  </Teleport>
</template>

<style scoped>
/* centred by its margins, not by a shift from the middle: that one leaves it half the window to grow in */
.vnotice { position: fixed; z-index: 1055; inset-inline: 1rem; bottom: 1.25rem; width: fit-content; max-width: min(48rem, calc(100vw - 2rem)); margin-inline: auto; display: flex; flex-wrap: wrap;
           align-items: center; gap: .3rem .7rem; padding: .45rem .7rem; border: 1px solid var(--bs-border-color); border-radius: .6rem;
           background: var(--bs-body-bg); font-size: .9rem; }
.vnotice .btn { max-width: calc(100% - 1.8rem); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }  /* the cross stays beside it */
.vnotice .btn-close { margin-left: auto; font-size: .6rem; }
</style>
