"""Cycle 62: rebase 03 on supervisor's v2, strip old highlights, apply rename + new text as {.mark .new}.
Usage: apply_c62.py v2.md out.md IMPACT_SENTENCE"""
import re, sys
src, dst, impact = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src).read()

# 1. strip old {.mark} spans (balanced brackets); in table rows pad to keep columns
def strip_marks(line):
    tag = ']{.mark}'
    while tag in line:
        j = line.index(tag)
        depth, i = 0, j - 1
        while i >= 0:
            if line[i] == ']': depth += 1
            elif line[i] == '[':
                if depth == 0: break
                depth -= 1
            i -= 1
        inner = line[i + 1:j]
        pad = ' ' * (len(tag) + 1) if line.startswith('  ') else ''
        line = line[:i] + inner + pad + line[j + len(tag):]
    return line
s = '\n'.join(strip_marks(l) for l in s.split('\n'))
assert '{.mark' not in s

N = lambda t: '[' + t + ']{.mark .new}'
def rep(old, new, count=1):
    global s
    c = s.count(old)
    assert c == count, (old, c)
    s = s.replace(old, new)

# 2. Figure 5 image -> v4 (box titles renamed)
rep('media_03_v2/media/image5.png', 'fig5_module4_v4.png')

# 3. rename Pillars -> Major functionalities, Themes -> Research capacities
rep('The platform consists of four modules (Figure 1), and the research program is organized in three pillars and five research themes.',
    'The platform consists of four modules (Figure 1), ' + N('which provide three major functionalities and support five research capacities') + '.')
for k in '123':
    rep('**Pillar %s:' % k, '**' + N('Major functionality %s' % k) + ':')
    rep('**Pillar %s methodology**' % k, '**' + N('Major functionality %s' % k) + ' methodology**')
rep('this pillar will show', N('this functionality') + ' will show')
rep('**Research themes**', '**' + N('Research capacities') + '**')
for k in 'ABCDE':
    rep('**Theme %s:' % k, '**' + N('Research capacity %s' % k) + ':')
rep('The principle of Pillar 2', 'The principle of ' + N('Major functionality 2'))
rep('The principle of Pillar 3', 'The principle of ' + N('Major functionality 3'))
rep('verified inflow (Pillar 1)', 'verified inflow (' + N('Major functionality 1') + ')')
rep('each pillar is led', 'each ' + N('major functionality') + ' is led')
rep('all three pillars operate', 'all three ' + N('major functionalities') + ' operate')
rep('computing power of all three pillars, in particular the real-time control of Pillars 1 and 2 and the DAWT of Pillar 3 (Themes C and E)',
    'computing power of all three ' + N('major functionalities') + ', in particular the real-time control of ' + N('Major functionalities 1 and 2')
    + ' and the DAWT of ' + N('Major functionality 3') + ' (' + N('Research capacities C and E') + ')')
rep('Table 3 matches each item to the pillars and research themes', 'Table 3 matches each item to the ' + N('major functionalities and research capacities'))
rep('*(● essential, ○ supporting; P1 to P3: pillars; A to E: research themes, Section 1.1.)*',
    '*(● essential, ○ supporting; ' + N('F1 to F3: major functionalities; A to E: research capacities') + ', Section 1.1.)*')
# Table 3 header cells: same width, highlighted after build
rep('  Item                            P1      P2    P3 ', '  Item                            F1      F2    F3 ')
# Table 1 rows (simple table, keep width by trimming spaces)
for k, a in (('1', 'Closed-loop inflow convergence'), ('2', 'Autonomous campaigns and validation'), ('3', 'First public DAWT release')):
    m = re.search(re.escape(a) + r' \(Pillar ' + k + r'\)( *)', s)
    old = m.group(0); sp = m.group(1)
    new = a + ' (Major functionality ' + k + ')' + ' ' * max(1, len(sp) - len('Major functionality ') + len('Pillar '))
    s = s.replace(old, new)
# remaining Pillar N / Theme(s) in running text
def sub_text(pat, fn):
    global s
    s = re.sub(pat, fn, s)
sub_text(r'\bPillars (\d) and (\d)\b', lambda m: N('Major functionalities %s and %s' % m.groups()))
sub_text(r'\bPillar (\d)\b', lambda m: N('Major functionality ' + m.group(1)))
sub_text(r'\bThemes ([A-E](?:, [A-E])*(?: (?:and|to) [A-E]))\b', lambda m: N('Research capacities ' + m.group(1)))
sub_text(r'\bTheme ([A-E])\b', lambda m: N('Research capacity ' + m.group(1)))
sub_text(r'in all themes', lambda m: 'in all ' + N('research capacities'))

# 4. 1.1 novelty downplayed + modular
rep('First, the first experimental database of urban wind fields that spans',
    'First, ' + N('to the team\'s knowledge, one of the first experimental databases') + ' of urban wind fields that spans')
rep('To the team\'s knowledge, however, no existing wind tunnel combines all four modules in one facility, and in particular a data-assimilated wind twin (Module 4) that connects the inflow control, the robotic sampling and the flow reconstruction in a single loop.',
    N('To the team\'s knowledge, however, the proposed facility will be among the first to combine all four modules') + ', and in particular a data-assimilated wind twin (Module 4) that connects the inflow control, the robotic sampling and the flow reconstruction in a single loop. '
    + N('Also, the platform is modular: each module can be adopted by other Canadian wind tunnel facilities, separately or together, and its control and reconstruction software will be shared openly.'))
# 5.1 economic benefits
rep('can be transferred to other test facilities.',
    'can be transferred to other test facilities. ' + N('Since the platform is modular, other Canadian wind tunnels can adopt one or more of its modules according to their needs.'))

# 5. 2.2 RWDI / IMPACT sentence (start of the engineering firms bullet text)
rep('*Engineering consulting firms.*\xa0Wind engineering consultancies such as RWDI and WSP will be engaged',
    '*Engineering consulting firms.*\xa0' + N(impact) + ' Wind engineering consultancies such as RWDI and WSP will be engaged')

# 6. ECR paragraph in 2.1, before the HQP subheading
ecr = open(sys.argv[4]).read().strip()
rep('**Highly qualified personnel for installation and integration**', N(ecr) + '\n\n**Highly qualified personnel for installation and integration**')

open(dst, 'w').write(s)
left = [l for l in s.split('\n') if re.search(r'\b(Pillar|pillar|Theme|theme)', l)]
for l in left: print('LEFT:', re.findall(r'.{40}(?:[Pp]illar|[Tt]heme).{30}', l))
