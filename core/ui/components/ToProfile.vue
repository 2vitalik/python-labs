<script setup>
import { user } from '../user.js'
import Icon from './Icon.vue'

// the teacher's way to a student's profile beside a name that has a job of its own: filters the feed, opens the whole card.
// Everywhere else the name itself is the link — studentTo() of students.js. `box` — a button, as the eye it stands next to
defineProps({ nick: String, box: Boolean })
</script>

<template>
  <RouterLink v-if="nick && user?.status === 'admin'" :to="`/students/${nick}/edit`" :class="box ? 'ibtn' : 'quiet'" title="Профіль студента"
              aria-label="Профіль студента" @click.stop><Icon name="user" /></RouterLink>
</template>

<style scoped>
.quiet { color: var(--bs-tertiary-color); text-decoration: none; }
.quiet:hover { color: var(--bs-body-color); }
</style>
