from corpus import *
PILOT=['game-screen','cell-click','sequential-levels','keyboard-controls','end-screen']
NAMES='minesweeper tetris sokoban kwirk chips-challenge wordle sudoku chess nonogram 2048 frogger reversi hexcells baba-is-you picross-ds battleship flow-free slitherlink nethack boulder-dash portal pac-man lightbot rush-hour into-the-breach super-mario-bros spelunky advance-wars tetris-attack plants-vs-zombies snake qbert tictactoe breakthrough simon-tatham-net net untangle flood-fill lemmings pipesweeper'.split()
def lines(g,t):
    keys={'game-screen':'ui','end-screen':'ui','cell-click':'controls','keyboard-controls':'controls','sequential-levels':'features'}
    a=g['sections']
    out=[l for l in a.get(keys[t],'').splitlines() if t in l]
    if not out:out=a.get(keys[t],'').splitlines()[:2]
    if t=='sequential-levels':out += [l for l in a.get('catalog_map','').splitlines() if t in l]
    return ' '.join(out)[:280]
if __name__=='__main__':
    gs=games(); idx=by_tag(gs)
    for t in PILOT:
        print('\n',t)
        for gid in sorted(idx[t]):
            if gid.split('/')[1] in NAMES:
                g=gs[gid];print(gid,lines(g,t))
