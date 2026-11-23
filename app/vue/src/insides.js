import { computed } from 'vue'

import { vocab } from './catalog.js'
import { user } from '@core/user.js'

// the lock on a game's insides (T407; the API's insides.py): false — this reader has a game's head alone (base, title,
// description) and the catalog to read, as the site was before; the teacher and the test students have everything.
// The signed-in carry the word with them (/api/me); a guest's comes with the catalog — once the site is open to students,
// a guest reads the catalog and the samples as they do
export const insides = computed(() => !!(user.value ? user.value.insides : vocab.value.insides))
