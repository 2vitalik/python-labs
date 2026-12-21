<script setup>
import Icon from './Icon.vue'

// one word of the setup line (T315 §2.4, T460): an icon and a word, grey while nothing is set; what is set follows the word
// in the text's own colour, cut with «…» when the line is short — the whole of it is the `title`. `bare` — no colon
// («Колонки 14»); `clear` — the title of a small × that takes off what is set without opening the panel; `lit` — it blinks
defineProps({ icon: String, word: String, set: Boolean, open: Boolean, bare: Boolean, title: String, clear: String, lit: Boolean })
const emit = defineEmits(['open', 'clear'])
</script>

<template>
  <span class="setup-chip" :class="{ set, open, flash: lit }">
    <button type="button" class="setup-chip-b" :title :aria-expanded="open" @click="emit('open')">
      <Icon :name="icon" /><span class="setup-chip-w">{{ word }}<template v-if="set && !bare">:</template></span>
      <span v-if="set" class="setup-chip-v"><slot /></span>
    </button>
    <button v-if="set && clear" type="button" class="setup-chip-x" :title="clear" :aria-label="clear" @click="emit('clear')"><Icon name="x" /></button>
  </span>
</template>

<style scoped>
.setup-chip { display: inline-flex; align-items: stretch; max-width: 100%; border: 1px solid var(--bs-border-color); border-radius: 1rem;
              color: var(--bs-secondary-color); font-size: .85rem; overflow: hidden; }
.setup-chip.open { border-color: var(--bs-secondary-color); background: var(--bs-tertiary-bg); }
.setup-chip.set { color: var(--bs-body-color); }
.setup-chip-b { display: inline-flex; align-items: center; gap: .3rem; min-width: 0; padding: .12rem .6rem; border: 0; background: none; color: inherit;
                white-space: nowrap; overflow: hidden; }
.setup-chip-b:hover { background: var(--bs-tertiary-bg); }
.setup-chip.set .setup-chip-b > .icon { color: var(--bs-secondary-color); }
.setup-chip-w { flex-shrink: 0; }
.setup-chip-v { min-width: 0; overflow: hidden; text-overflow: ellipsis; }
.setup-chip-b:has(+ .setup-chip-x) { padding-right: .2rem; }
.setup-chip-x { display: inline-flex; flex-shrink: 0; align-items: center; padding: 0 .5rem 0 .25rem; border: 0; background: none;
                color: var(--bs-secondary-color); font-size: .7rem; }
.setup-chip-x:hover { background: var(--bs-tertiary-bg); color: var(--bs-body-color); }
</style>
