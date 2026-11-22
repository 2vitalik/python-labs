<script setup>
// «клік — змінити» made seen (T400): two quiet words at the right of a text that turns into its field on a click.
// The host is `position: relative` and wears `edit-host`: the words wake when the mouse is over it. Not a pencil —
// the pencil on «Гра» switches the page's tools. They sit on the host's edge, like a caption on a frame: inside, they
// would cover the first line of a narrow text. `edge="bottom"` — where the row above the host is busy (a phone wraps it
// to the full width)
defineProps({ word: { type: String, default: 'клік — змінити' }, edge: { type: String, default: 'top' } })
</script>

<template>
  <span class="edit-mark" :class="{ low: edge === 'bottom' }" aria-hidden="true">{{ word }}</span>
</template>

<style>
.edit-mark { position: absolute; top: 0; right: .5rem; transform: translateY(-50%); padding: 0 .3rem; border-radius: .3rem; background: var(--bs-body-bg);
             color: var(--bs-secondary-color); font-size: .7rem; font-weight: 400; line-height: 1.3; white-space: nowrap; opacity: .85; pointer-events: none;
             transition: opacity .15s, color .15s; }
.edit-mark.low { top: auto; bottom: 0; transform: translateY(50%); }
.edit-host:hover > .edit-mark, .edit-host:focus-visible > .edit-mark { color: var(--bs-body-color); opacity: 1; }
</style>
