// a picture for every offered word of a rule (T419): slot → key → a line WordPic.vue draws (its header has the alphabet).
// Space words are a scene «було | стало», abstract ones a sign or a short formula. А is the one the rule is about, Б the
// other; effects that are usually about the other one (зникає, шкода) show Б. Words put off (vocab_help.py OFF) have none
export const PICS = {
  triggers: {
    contact: 'A✶B', enter: 'A→B|..@', leave: '@.|BA', adjacent: 'A.B|AB', line_of_sight: 'A⇢⇢B', in_range: '○○○/○A○/○○B',
    blocked: 'A✕#', reach: 'A→⚑', edge: '..A→',
    input: '⌨', timer: '⏱×N', tick: '⏱', idle: '💤', schedule: '📅', phase_start: '①|②', turn_start: '▶A', turn_end: 'A■',
    counter: '4|5✓', hp_zero: '♥=0', state_on: 'A|S', state_off: 'S|A', all_gone: 'AA|aa', all_on: '@@✓',
    no_moves: '.✕./✕A✕/.✕.', pattern: 'CCC✓', settled: 'B/./B|./B/B',
    level_start: '▶1', level_end: '🏁', wave_start: '▶🌊', wave_cleared: '🌊✓', spawned: '.|A', died: 'A|☠',
    all_constraints_met: '✓✓✓', constraint_broken: '✓✓✕', custom: '✎',
  },
  conditions: {
    free: 'A.✓', occupied: 'AB✓', adjacent_count: '.B./BA./...', count: 'BBB=3', path_exists: 'A→→B', connected: 'AA./.AA',
    in_check: 'B⇢⇢X', fits: 'CC/..✓', state: 'S?', has: '🎒🗝?', counter: 'N≥5?', same: 'C=C', facing: 'A⇢?', moving: 'A→?',
    in_range: '○○○/○A○/○○B', line_of_sight: 'A⇢⇢B', turn_of: '▶A?', legal: 'A→.✓', level: '🗺≥2', mode: '«режим»', first_time: '1-й',
    chain: '✶✶✶', prob: '🎲%', unique: '123✓', sum: 'Σ=10', no_adjacent: 'AA✕', no_2x2: 'AA/AA✕', region_size: '▦=4',
    single_loop: '◯×1', cover_all: 'BBB/BBB✓', run_lengths: '2  1/AA.A', custom: '✎',
  },
  effects: {
    disappear: 'B|b', spawn_at: '.|B', transform: 'B|C', respawn: '☠|A',
    block: 'A→#|A✕#', push: 'AB.|.AB', pull: 'BA.|.BA', move: 'A.|.A', slide: 'A..#|..A#', teleport: 'A...|a..A',
    wrap: '..A→|A..', swap: 'AB|BA', rotate: '⇡/A|A⇢', fall: 'A/./#|./A/#', bounce: 'A→#|←A#', face: 'A⇢', shift: 'ABC|CAB',
    stun: 'A⏸', speed: 'A→|A→→', attach: 'A🔗B',
    damage: 'B♥♥|B♥', heal: 'A♥|A♥♥', lives: '♥♥♥|♥♥', score: '★+1', currency: '🪙+1', counter: 'N+1', set_value: 'A=5',
    multiplier: '★×2', set_state: 'A|S', clear_state: 'S|A', grow: 'A|AA', set_side: '⚑A|⚑B',
    pickup: '🎒+🗝', take: '🎒−🗝', place: '🎒|.B',
    set_cell: '.|#', mark: '.|*', unmark: '*|.', reveal: '~~|1.', hide: '.B|~~', clear: 'CCC|ccc', merge: 'BB|C', explode: 'A|✶✶✶',
    win: '🏆', lose: '💀', draw: '🤝', next_level: '▶▶', restart: '↺', undo: '↶', end_turn: '▶A|▶B', extra_move: '▶A×2',
    choose: '①②?', window: '🪟', message: '💬', sound: '🔊', timer: '⏱▶', custom: '✎',
  },
}

export const picOf = (dic, key) => PICS[dic]?.[key] || '…'
