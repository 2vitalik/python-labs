import { reactive } from 'vue'

// a view dragged in the side panel of /table into a folder there (T497): `row(slug)` — what a view's row needs to be taken,
// `into(path, done)` — what a folder (its head and all under it) needs to take one; '' — the list itself: out of the
// folders. The place that would take the view wears .drop-into; `done(slug, path)` is the panel's
const s = reactive({ slug: '', over: null })
const end = () => Object.assign(s, { slug: '', over: null })
export const dragging = () => !!s.slug

export const row = (slug) => ({
  draggable: true,
  onDragstart: (e) => {
    s.slug = slug
    e.dataTransfer.effectAllowed = 'move'
    e.dataTransfer.setData('text/plain', slug)  // Firefox drags nothing without data
  },
  onDragend: end,
})
// still over the place? — by where the pointer is: an older WebKit names no relatedTarget on dragleave
const inside = ({ currentTarget: el, clientX: x, clientY: y }) => {
  const r = el.getBoundingClientRect()
  return x > r.left && x < r.right && y > r.top && y < r.bottom
}
export const into = (path, done) => ({
  class: { 'drop-into': !!s.slug && s.over === path },
  onDragover: (e) => {
    if (!s.slug) return
    e.preventDefault()
    e.stopPropagation()
    s.over = path
  },
  onDragleave: (e) => inside(e) || (s.over = null),
  onDrop: (e) => {
    if (!s.slug) return
    e.preventDefault()
    e.stopPropagation()
    const { slug } = s
    end()
    done(slug, path)
  },
})
