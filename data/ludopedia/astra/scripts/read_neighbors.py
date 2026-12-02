"""Read each proposed comparison with its game gloss before recording a decision."""
import argparse
from check_tail_review import table
from corpus import ASTRA, ROOT, catalog, read_yaml

DIR=ASTRA/'tail-review'

def show(batch, first, last):
    rows={r['тег']:r for r in table(DIR/'queue.tsv')}
    excerpts={r['тег']:r['уривок із гри'] for r in table(DIR/'neighbors-source.tsv')}
    reviewed=read_yaml(DIR/'reviewed-aliases.yaml')
    definitions={r['id']:r for r in read_yaml(DIR/'reviewed-clusters.yaml')}
    cards=catalog(ROOT/'data/catalog/tasks.yaml')
    def gloss(tag):
        if tag in cards:
            return (cards[tag].get('description') or cards[tag]['title'])[:150]
        if tag in reviewed:
            c=definitions[reviewed[tag]]
            return c['name_ua']+' — '+c['definition'][:110]
        return excerpts.get(tag) or rows[tag]['рядок із гри']
    for r in table(DIR/'neighbors.tsv'):
        if r['купка']!=batch or not first<=int(r['номер'])<=last:continue
        key=r['тег']
        print(r['номер'],key,rows[key]['гра'],gloss(key))
        for k in r['кандидати за подібністю'].split():print(' ',k,gloss(k)[:135])

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('batch')
    parser.add_argument('first',type=int)
    parser.add_argument('last',type=int)
    args=parser.parse_args()
    show(args.batch,args.first,args.last)
