<script setup>
// «клік — змінити» made seen (T400): two quiet words at the top right of a text that turns into its field on a click.
// The host is `position: relative` and wears `edit-host`: the words wake when the mouse is over it. Not a pencil —
// the pencil on «Гра» switches the page's tools
defineProps({ word: { type: String, default: 'клік — змінити' } })
</script>

<template>
  <span class="edit-mark" aria-hidden="true">{{ word }}</span>
</template>

<style>
.edit-mark { position: absolute; top: .15rem; right: .35rem; padding: 0 .3rem; border-radius: .3rem; background: var(--bs-body-bg);
             color: var(--bs-secondary-color); font-size: .7rem; line-height: 1.4; opacity: .55; pointer-events: none; transition: opacity .15s; }
.edit-host:hover > .edit-mark, .edit-host:focus-visible > .edit-mark { opacity: 1; }
</style>
