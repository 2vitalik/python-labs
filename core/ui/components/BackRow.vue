<script setup>
import Icon from './Icon.vue'

// «← куди веде» over a small form that has taken a menu's place (T497, T514): a click goes back; the slot — what the form is about
</script>

<template>
  <button type="button" class="back"><Icon name="left" /> <span><slot /></span></button>
</template>

<style scoped>
.back { display: flex; align-items: center; gap: .3rem; max-width: 100%; margin-bottom: .35rem; padding: 0; border: 0; border-radius: .2rem; background: none;
        color: var(--bs-secondary-color); font-size: .8rem; font-weight: 400; text-align: start; }
.back > span { min-width: 0; overflow-wrap: anywhere; }
.back:hover { color: var(--bs-body-color); }
</style>
