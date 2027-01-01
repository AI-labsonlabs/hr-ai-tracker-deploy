"""Run python3 scripts/check_result_scope.py index.html before publishing."""
import ast
import json
from pathlib import Path
import re
import sys

# Match common reporting phrases, including future vendors outside the catalog.
ATTR = re.compile(r'^(?P<who>[\w&.+’/-]+(?: [\w&.+’/-]+){0,3}?) (?:also )?(?:reports?|reported|says|said|states|stated|claims|claimed|estimated?|estimates|measured|calculated|counted|recorded|observed|found|tracked|cites|surveyed|projects)\b')
AMOUNT = re.compile(r'\d|[%$]|\b(?:half|third|double[ds]?|tripled|twice|hundred|thousand|million|billion|fewer|more than|less than)\b', re.I)
NON_NAMES = set('A An The It Its She We He This That They One My Some Any In Across All After Before Of From Their For As When Other Only At By Each Among During With Since Without On No Neither These Our Several Those'.split())
ROLES = set('HR Staff Users Employees Managers Management Visitors Recruiters Reviewers Apprentices Researchers Interviewers Participants Applicants Leaders Workers Candidates Analysts People Consultants'.split())
def ambiguous(text, company, unit='', result=False):
    for sentence in re.split(r'(?<![A-Z]\.)(?<=[.!?])\s+', text):
        m=ATTR.match(sentence)
        if not m: continue
        who=m['who']
        first=who.split()[0]
        if first in NON_NAMES or who in ROLES or first in ROLES and who!= 'People Matters': continue
        if any(w[0].islower() for w in who.split()[1:]):continue
        if not (result or AMOUNT.search(sentence[m.end():])):continue
        if any(n and n.casefold() in sentence.casefold() for n in (company,unit)):continue
        if who.casefold() in company.casefold():continue
        if who in ('Individual','Combining') and m[0].endswith(' reports'):continue
        # Allow an unambiguous short form, such as Delta for Delta Air Lines.
        root = company.split()[0]
        if len(root)>=4 and root not in ('United','First','National','American','University','Global','General','People','Health') and re.search(r'\b'+re.escape(root)+r'\b',sentence):continue
        if re.search(r'\bacross (?:its |all |multiple )?(?:customers|employers|clients)\b',sentence,re.I):continue
        yield sentence

def review(html):
    data=json.JSONDecoder().raw_decode(html.split('roster:R,groups:U}=',1)[1])[0]
    short=json.JSONDecoder().raw_decode(html.split(' const functionCopy=',1)[1])[0]
    quick=ast.literal_eval(html.split('const quick=',1)[1].split('.filter(([id])',1)[0])
    employer=ast.literal_eval(html.split('const employerCopy=',1)[1].split(';\nfunction employerResult',1)[0])
    briefs={}
    for brief in data['briefs']:
        for section in brief['sections']:
            entries=briefs.setdefault(section['case'], [])
            entries.extend(section.get(k,'') for k in ('heading','text','lesson'))
            entries.extend(section.get('compare',[]))
            for step in section.get('steps',[]):entries.extend(step)
    for c in data['cases']:
        key=c['id']
        fields={'story':c['story'],'scope':c['scope'],'short':short.get(key,''),
                'feature':c.get('feature',{}).get('finding','')}
        for id_,area,title,description in quick:
            if id_==key:fields['highlight']=description
        for j,part in enumerate(employer.get(key,[])):fields[f'employer{j}']=part
        for j,part in enumerate(briefs.get(key,[])):fields[f'brief{j}']=part
        for j,r in enumerate(c.get('results',[])):
            fields['result'+str(j)]=r['context']
        for field,text in fields.items():
            for sentence in ambiguous(text,c['company'],c.get('unit'),field.startswith('result')):
                yield key,field,sentence

if __name__=='__main__':
    path=Path(sys.argv[1] if len(sys.argv)>1 else 'index.html')
    issues=list(review(path.read_text(encoding='utf-8')))
    for issue in issues:print(*issue,sep=' | ')
    print(f'{len(issues)} result attribution flags')
    sys.exit(bool(issues))
