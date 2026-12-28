"""Render a conservative Mermaid dependency diagram from a JSON edge list."""
import json,re,sys
def render(edges):
    lines=['flowchart LR']
    nodes={}
    def node(label):
        if not re.fullmatch(r'[\w .:/-]+',label) or not label.strip():
            raise ValueError('Expected plain node name')
        return 'n'+str(nodes.setdefault(label,len(nodes)))+'["'+label+'"]'
    for edge in edges:
        confirmed=edge.get('status')=='confirmed' and bool(str(edge.get('evidence') or '').strip())
        arrow=' --> ' if confirmed else ' -. uncertain .-> '
        lines.append('    '+node(edge['from'])+arrow+node(edge['to']))
    return '\n'.join(lines)
if __name__=='__main__':
    print(render(json.load(sys.stdin)))
