"""Build complete instrument comparison views from retained evidence, without research/network."""
from collections import defaultdict
import hashlib
import html
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
PLAN = Path('/tmp/instrumentfx-comparison-plan.json')

def norm(text):
    text = re.sub(r'\[([^\]]+)\](?:\([^)]*\)|\[[^\]]*\])', r'\1', text)
    return re.sub(r'[^a-z0-9]', '', text.lower())

def slug(text):
    return re.sub(r'[^\w\- ]', '', text.lower()).replace(' ', '-')

def identity():
    assert 'git@github.com:kokizzu/instrumentfx.git' in (ROOT / '.git/config').read_text()

def sections(text):
    matches = list(re.finditer(r'^## (.+)$', text, re.M))
    return [(m[1], text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)]) for i,m in enumerate(matches)]

def prose_paragraphs(text):
    """Separate ATX headings even without blank lines; preserve fenced examples."""
    pending = []
    fence = None
    for line in text.splitlines():
        if fence is not None:
            pending.append(line)
            if re.fullmatch(r' {0,3}' + re.escape(fence[0]) + r'{' + str(len(fence)) + r',}[ \t]*', line):
                fence = None
            continue
        opening = re.match(r' {0,3}(`{3,}|~{3,})', line)
        if opening:
            fence = opening[1]
            pending.append(line)
        elif re.match(r' {0,3}#{1,6}(?:[ \t]+|$)', line):
            if pending:
                yield '\n'.join(pending).strip()
                pending = []
            yield line.strip()
        elif not line.strip():
            if pending:
                yield '\n'.join(pending).strip()
                pending = []
        else:
            pending.append(line)
    if pending:
        yield '\n'.join(pending).strip()


def tables(text, strict=False, source="comparison evidence"):
    """Reject malformed canonical rows instead of silently losing findings."""
    lines = text.splitlines()
    context = ''
    i = 0
    while i < len(lines):
        if lines[i].startswith('#'):
            context = lines[i].lstrip('# ').strip()
        if i+1 < len(lines) and lines[i].startswith('|') and re.fullmatch(r'\|[\s:|\-]+\|', lines[i+1]):
            headers = [c.strip() for c in lines[i].strip('|').split('|')]
            i += 2
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                row = [c.strip() for c in lines[i].strip('|').split('|')]
                if strict:
                    assert len(row) == len(headers), (
                        f"{source}: table row {i+1} has {len(row)} cells; "
                        f"header has {len(headers)}. Repair the evidence table before rebuilding."
                    )
                if len(row)==len(headers):
                    rows.append(row)
                i += 1
            yield headers, rows, context
        else:
            if strict:
                assert not lines[i].startswith('|'), (
                    f"{source}: orphan table row {i+1}; missing header/separator "
                    "or an interrupted evidence table. Repair before rebuilding."
                )
            i += 1

def aliases(brand, model):
    names = {model, brand+' '+model}
    cleaned = re.sub(r' original$', '', model)
    names |= {cleaned, brand+' '+cleaned}
    for suffix in (' MP-50',' MP-100',' MP-350',' MP-380',' MP-300',' MP-80',' QME-50',' QME-20',' QME-10',' QME-100',' QME-200',' QCE-50',' NME-5',' NME-3',' FB-100'):
        if model.endswith(suffix):
            names |= {model[:-len(suffix)], suffix.strip()}
    extra = {
        'GEM BOX original':['GEM BOX','Original GEM BOX'],
        'POD Go':['POD Go standard','POD Go, standard non-Wireless'],
        'CUBE BABY electric':['CUBE BABY','Cube Baby Electric','Cube Baby electric'],
        'ANN Blackbox':['ANN Blackbox','ANN BLACK BOX'],
        'Ampero Mini MP-50':['Ampero Mini'],
        'Matribox QME-50':['Matribox','Sonicake Matribox, QME-50'],
        'Matribox II QME-100':['Matribox II','Sonicake Matribox II, QME-100'],
        'Matribox II Pro QME-200':['Matribox II Pro','Sonicake Matribox II Pro, QME-200'],
        'TRIDENT NME-5':['TRIDENT'],
    }
    names |= set(extra.get(model, []))
    return {norm(n) for n in names}

def relink(value, source, refs):
    value = re.sub(r'(?<!!)[\[]([^\]]+)\]\[([^\]]*)\]', lambda m: '['+m[1]+']('+refs[(m[2] or m[1]).lower()]+')' if (m[2] or m[1]).lower() in refs else m[0], value)
    value = re.sub(r'(?<!!)(?<!\\)\[([^\[\]]+)\](?![\[(])', lambda m: '['+m[1]+']('+refs[m[1].lower()]+')' if m[1].lower() in refs else m[0], value)
    def link(m):
        target = m[2]
        if '://' in target or target.startswith('mailto:'):
            return m[0]
        path, sep, anchor = target.partition('#')
        absolute = (ROOT / source).parent / unquote(path) if path else ROOT / source
        target = str(absolute.resolve().relative_to(ROOT)) + (sep+anchor if sep else '')
        return '['+m[1]+']('+target+')'
    return re.sub(r'(?<!!)\[([^\]]+)\]\(([^)]+)\)', link, value)

def comparison_body(body):
    """Use an explicitly maintained comparison without repeating the retained archive."""
    start = '<!-- comparison evidence begins -->'
    end = '<!-- comparison evidence ends -->'
    if start not in body and end not in body:
        return body
    assert body.count(start) == body.count(end) == 1, 'Ambiguous comparison evidence markers'
    selected = body.split(start, 1)[1].split(end, 1)[0]
    assert body.index(start) < body.index(end) and selected.strip(), 'Invalid comparison evidence range'
    return selected

def natural_key(text):
    return tuple((0,int(part)) if part.isdigit() else (1,part) for part in re.split(r'(\d+)',text.casefold()))

def model_references(text, heading):
    """Keep duplicate source labels attached to their model after section moves."""
    prefix=text.split('\n## ',1)[0]
    selected=dict(sections(text))[heading]
    refs={m[1].lower():m[2] for m in re.finditer(r'^\[([^\]]+)\]:\s*(\S+)',text,re.M)}
    refs.update({m[1].lower():m[2] for m in re.finditer(r'^\[([^\]]+)\]:\s*(\S+)',prefix+'\n'+selected,re.M)})
    return refs

def source_map(state, files):
    result = {}
    root_aliases = {'Line 6':'brand/LINE6.md', 'M-VAVE':'brand/M-VAVE.md', 'IK Multimedia':'brand/IK-MULTIMEDIA.md'}
    for brand, models in state['inventory_by_brand'].items():
        for model in models:
            key = brand+'::'+model
            alias = aliases(brand, model)
            canonical = None
            for filename, listed in state['root_brand_content'].items():
                if model in listed:
                    # Model names Core etc. are unique across this inventory.
                    for heading, body in sections(files[filename]):
                        if norm(heading) in alias or (model in ('POD Go','POD Go Wireless') and heading=='POD Go and POD Go Wireless'):
                            canonical = (filename, heading, comparison_body(body))
                            break
            result[key] = dict(brand=brand, model=model, aliases=alias, canonical=canonical)
    return result


def field_value(headers, row):
    """Retain a technical finding's separate evidence column, when present."""
    value = row[1]
    if len(headers) == 3 and row[2].strip():
        value += ' — ' + headers[2] + ': ' + row[2]
    return value


def manifest_findings(state, files, destination):
    """Keep explicit full-body provenance when filename aliases omit a model code."""
    return {entry['source'] for entry in state.get('consolidation_and_price_findings', [])
            if entry.get('verification_kind') == 'complete-source-body-v1'
            and entry.get('destination') == destination
            and '/findings/' in entry.get('source', '') and entry['source'] in files}


def verify_evidence_owners(records, guards):
    """Pin reviewed exact-item evidence to its model, including negative sibling checks."""
    for guard in guards:
        token, owner = guard['token'], guard['model']
        actual = {key for key, record in records.items()
                  if any(token in fact['value'] for fact in record['facts'])}
        assert actual == {owner}, ('Evidence model mismatch', token, owner, sorted(actual))

def test_evidence_owners():
    guards = [{'token': 'seller/item123', 'model': 'Brand::Model'}]
    valid = {'Brand::Model': {'facts': [{'value': 'seller/item123'}]},
             'Brand::Sibling': {'facts': []}}
    verify_evidence_owners(valid, guards)
    for invalid in (
        {'Brand::Model': {'facts': []}, 'Brand::Sibling': {'facts': [{'value': 'seller/item123'}]}},
        {key: {'facts': [{'value': 'seller/item123'}]} for key in valid},
        {key: {'facts': []} for key in valid},
    ):
        try:
            verify_evidence_owners(invalid, guards)
        except AssertionError:
            pass
        else:
            raise AssertionError('Wrong, duplicated or missing item ownership was accepted')
    print('PASS: exact evidence ownership rejects sibling placement, duplication and omission.')

def make_plan(persist=True):
    identity()
    from firmware_pitch import without_generated_blocks, comparison_facts
    files = {str(p.relative_to(ROOT)):p.read_text() for p in ROOT.rglob('*.md') if '.git' not in p.parts and 'history' not in p.name}
    state = json.loads((ROOT/'research-state.json').read_text())
    records = source_map(state, files)
    references = {path:{m[1].lower():m[2] for m in re.finditer(r'^\[([^\]]+)\]:\s*(\S+)', text, re.M)} for path,text in files.items()}
    facts = defaultdict(list)
    root_models = set(records)
    finding_for = defaultdict(set)
    # Exact model names in model-column tables; no substring matching across variants.
    for path, text in files.items():
        if not path.startswith('effects/') or '/findings/' in path:
            continue
        if any(x in path for x in ('COVERAGE','RESUME','MIGRATION','README','OWNERSHIP','SCOPE','METHODOLOGY','shopee-indonesia')):
            continue
        for headers, rows, context in tables(text):
            if 'model' not in headers[0].lower():
                continue
            if any(x in ' '.join(headers).lower() for x in ('findings commit','original findings','initial findings','individually saved','original model commit')) and len(headers)<4:
                continue
            for row in rows:
                label = norm(row[0])
                matches = [k for k,r in records.items() if label in r['aliases']]
                # Certain legacy tables abbreviate these exact variants.
                if path.endswith('shopee-multifx-6.md'):
                    short={'plus':'GE150 Plus','plusli':'GE150 Plus Li','max':'GE150 Max','maxli':'GE150 Max Li'}
                    if label in short:
                        matches=['MOOER::'+short[label]]
                for key in matches:
                    for h,v in zip(headers[1:],row[1:]):
                        facts[key].append(dict(field=h,value=relink(v,path,references[path]),source=path,context=context))
                    # Complete model findings linked in the original model cell.
                    resolved = relink(row[0], path, references[path])
                    for link in re.findall(r'\]\(([^)#]+)',resolved):
                        if link in files and '/findings/' in link:
                            finding_for[key].add(link)
    # Some findings are not linked by name in a newer comparison. Resolve by filename alias,
    # with a unique longest match, never by sibling-model specification substitution.
    for path in files:
        if '/findings/' not in path:
            continue
        name = re.sub(r'^\d{4}-\d{2}-\d{2}-','',Path(path).stem)
        name = re.sub(r'-display-idr$','',name)
        n=norm(name)
        matches=[(len(a),k) for k,r in records.items() for a in r['aliases'] if len(a)>4 and n==a]
        if matches:
            longest=max(x[0] for x in matches)
            keys={k for length,k in matches if length==longest}
            if len(keys)==1:
                finding_for[next(iter(keys))].add(path)
    for key,r in records.items():
        if r['canonical']:
            filename, heading, body = r['canonical']
            sources=[(filename,body)]
            r['link']=filename+'#'+slug(heading)
            finding_for[key].update(manifest_findings(state, files, r['link']))
            # Canonical records supersede stale legacy summaries (e.g. POD Express dimensions).
            facts[key]=[]
        else:
            sources=[(p,files[p]) for p in sorted(finding_for[key])]
            r['link']=next(iter(sorted(finding_for[key])),facts[key][0]['source'] if facts[key] else '')
            if key=='BOSS::GM-800':
                sources=[('effects/specialist.md',dict(sections(files['effects/specialist.md']))['Eligible record: BOSS GM-800'])]
                r['link']='effects/specialist.md#eligible-record-boss-gm-800'
        for path,text in sources:
            # Shared canonical headings must not transfer one model's dated audit
            # to its sibling. Audit rows are added from the exact ledger key below.
            text = without_generated_blocks(text)
            refs=(model_references(files[path], r['canonical'][1]) if r['canonical'] and path==r['canonical'][0] else references[path])
            for headers, rows, context in tables(text, strict=bool(r['canonical']), source=path+' ['+key+']'):
                field_table = len(headers) in (2,3) and any(x in headers[0].lower() for x in ('field','required'))
                price_table = any(x in ' '.join(headers).lower() for x in ('amount','idr','price','condition','seller')) and not field_table
                family_table = path=='brand/LINE6.md' and headers[1].startswith('POD Go,')
                if not field_table and not price_table and not family_table and ('category' in headers[0].lower() or re.search(r'fx/|^fx$|^fx/wah',headers[0],re.I)):
                    values=['; '.join(h+': '+v for h,v in zip(headers,row)) for row in rows]
                    facts[key].append(dict(field='Category choices, dated source table',value=relink(' / '.join(values),path,refs),source=path,context=context))
                for row in rows:
                    if family_table:
                        col=2 if r['model']=='POD Go Wireless' else 1
                        value=row[col]
                        if col==2 and value.startswith('Same'):
                            value=row[1]+'; Wireless: '+value
                        facts[key].append(dict(field=row[0],value=relink(value,path,refs),source=path,context=context))
                    elif field_table:
                        facts[key].append(dict(field=row[0],value=relink(field_value(headers,row),path,refs),source=path,context=context))
                    elif price_table:
                        if r['model'] in ('POD Go','POD Go Wireless'):
                            if ('Wireless' in row[0]) != (r['model']=='POD Go Wireless'):
                                continue
                        facts[key].append(dict(field='IDR '+row[0],value=relink(' — '.join(row[1:]),path,refs),source=path,context=context))
            # Preserve model-specific prose evidence, excluding source lists and stale next cursors.
            prose_heading=''
            for paragraph in prose_paragraphs(text):
                paragraph=paragraph.strip()
                if paragraph.startswith('#'):
                    prose_heading=paragraph.lstrip('# ').strip()
                if path=='brand/LINE6.md' and r['model']=='POD Go' and prose_heading=='Wireless-specific operation':
                    continue
                if re.search(r'provenance',prose_heading,re.I):
                    continue
                if not paragraph or paragraph.startswith(('|','#','[','Sources:','Source:','Original source')):
                    continue
                if 'Next:' in paragraph or 'Next model' in paragraph or 'next model' in paragraph:
                    continue
                if re.search(r'Rp[\d\s.]',paragraph):
                    facts[key].append(dict(field='IDR observations and qualifications',value=relink(paragraph.replace('\n',' '),path,refs),source=path,context='model-specific price prose'))
                elif not r['canonical'] and re.search(r'display|screen|rotary|footswitch|current|looper',paragraph,re.I):
                    facts[key].append(dict(field='Follow-up '+('display' if re.search('display|screen',paragraph,re.I) else 'technical correction'),value=relink(paragraph.replace('\n',' '),path,refs),source=path,context='model-specific follow-up prose'))
                elif r['canonical'] and paragraph.startswith('Ports:'):
                    facts[key].append(dict(field='Ports',value=relink(paragraph,path,refs),source=path,context='canonical model-specific prose'))
                elif r['canonical'] and re.search(r'ports|connections|i/o|power|software|routing|category|firmware|recording|stage|operation',prose_heading,re.I) and not re.search(r'source|provenance|verification|idr|price|remaining',prose_heading,re.I):
                    label=prose_heading
                    plain=paragraph.replace('**','')
                    if plain.startswith('Power:'):
                        label='Power'
                    elif plain.startswith('Pro Control full editor:'):
                        label='Editor platforms'
                    elif plain.startswith('USB') or plain.startswith('Normal USB mode:'):
                        label='USB audio / recording / routing'
                    elif plain.startswith('Rear diagram:') or plain.startswith('One') or plain.startswith('Four send/return'):
                        label='Audio/control ports'
                    elif plain.startswith('AMP OUT'):
                        label='I/O routing'
                    elif plain.startswith('Looper'):
                        label='Looper / live'
                    facts[key].append(dict(field=label,value=relink(paragraph.replace('\n',' '),path,refs),source=path,context='canonical model-specific prose'))
        facts[key].extend(comparison_facts(state, key))
        r['facts']=facts[key]
        r['sources']=sorted({f['source'] for f in facts[key]})
        r['findings']=sorted(finding_for[key])
    serial = {k:{a:b for a,b in r.items() if a not in ('canonical','aliases')} for k,r in records.items()}
    verify_evidence_owners(serial, state.get('evidence_identity_guards', []))
    verify_field_coverage(serial)
    missing=[k for k,r in serial.items() if not r['facts'] or not r['link']]
    payload={'input_hashes':{p:hashlib.sha256(text.encode()).hexdigest() for p,text in files.items()},'ledger_hash':hashlib.sha256((ROOT/'research-state.json').read_bytes()).hexdigest(),'records':serial,'missing':missing}
    payload.update(render(serial,state,write_preview=persist))
    archives=archive_outputs(files)
    payload['outputs'].update(archives)
    payload['outputs']['README.md'] = readme_counts(files['README.md'], state, payload['view_membership'])
    payload['outputs']['MULTI-EFFECTS.md'] = category_counts(files['MULTI-EFFECTS.md'], state)
    if not persist:
        return payload
    PLAN.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
    print(f'Preview saved: {PLAN}; {len(serial)} records; missing evidence: {missing}')
    print('Per-model evidence fields:')
    for k,r in serial.items():
        print(k+' | '+r['link']+' | '+str(len(r['facts']))+' fields')

def archive_outputs(files):
    if all(p in files for p in ('single-guitar.md','single-bass.md','single-vocal.md')):
        return {}
    path='effects/specialist.md'
    original=files[path]
    marker='## Excluded archive — not part of the multi-effects comparison'
    before,archive=original.split(marker,1)
    archive=marker+archive
    migrated=archive.replace('[SCOPE.md](SCOPE.md)','[SCOPE.md](effects/SCOPE.md)')
    guitar='# Single-purpose guitar effects — separate archive\n\n[All guitar multi-effects](all-guitar.md) · [Single bass](single-bass.md) · [Single vocal](single-vocal.md) · [Repository](README.md)\n\nDedicated synthesis, acoustic simulation, vocoding and pitch pedals are kept here, **outside ALL-GUITAR and active multi-effects counts**. This is preserved partial research checked 2026-10-14, reorganized 2026-10-16, not a new price/specification verification. A mode or preset count is not a simultaneous multi-effects architecture.\n\n'+migrated
    # Every original archive fact, qualifier, URL and date survives the relocation.
    assert migrated.replace('[SCOPE.md](effects/SCOPE.md)','[SCOPE.md](SCOPE.md)')==archive
    redirect='## Excluded archive — not part of the multi-effects comparison\n\nThe complete five-model dedicated-effect archive was moved losslessly to [single-guitar.md](../single-guitar.md). It remains excluded from active counts. GM-800 above remains eligible because of its independent MFX architecture.\n\n'
    for heading in re.findall(r'^### (.+)$',archive,re.M):
        redirect+='### '+heading+'\n\n[Complete preserved archive](../single-guitar.md#'+slug(heading)+').\n\n'
    specialist=before+redirect
    fvpath='effects/findings/2026-10-14-flamma-fv01.md'
    fv=files[fvpath]
    fvbody=fv.split('\n',1)[1]
    migrated_fv=re.sub(r'^## ', '### ',fvbody,flags=re.M).replace('(../SCOPE.md)','(effects/SCOPE.md)')
    vocal='# Single-purpose and explicitly excluded vocal effects\n\n[All vocal multi-effects](all-vocal.md) · [Single guitar](single-guitar.md) · [Repository](README.md)\n\nThis archive is separate from the active multi-effects comparisons. FV01 is retained because the user explicitly excluded it, not because every supporting effect must be denied. BOSS VO-1 is a dedicated vocoder with microphone input; its complete preserved record is in [SINGLE-GUITAR](single-guitar.md#archived-processing-and-memory), not the vocal multi-effects table. No new technical or market verification is claimed.\n\n## Flamma FV01 Corrector\n'+migrated_fv
    assert migrated_fv.replace('(effects/SCOPE.md)','(../SCOPE.md)').replace('\n### ','\n## ')==fvbody
    fvredirect=fv.split('\n',1)[0]+'\n\nThe complete archived record is now [single-vocal.md](../../single-vocal.md#flamma-fv01-corrector). It remains explicitly excluded; no facts or sources were discarded.\n\n'
    for heading in re.findall(r'^## (.+)$',fvbody,re.M):
        fvredirect+='## '+heading+'\n\n[Preserved section](../../single-vocal.md#'+slug(heading)+').\n\n'
    bass='# Single-purpose bass effects — separate archive\n\n[All bass multi-effects](all-bass.md) · [Single guitar](single-guitar.md) · [Repository](README.md)\n\nDedicated pedals are not promoted to bass multi-effects merely because they have multiple sounds or memories. These are shared records, not new active catalogue entries. No new price or specification verification is claimed.\n\n| Dedicated model | Bass-related function | Complete preserved comparison |\n|---|---|---|\n| BOSS SY-1 | Standard-input guitar/bass synthesizer; one selected engine, 121 sounds | [Controls, memory, I/O, power, historical prices and sources](single-guitar.md#archived-hardware-and-expression) |\n| BOSS SY-200 | Standard-input guitar/bass synthesizer; one selected engine, 171 sounds and 128 memories | [Full archive](single-guitar.md#archived-processing-and-memory) |\n\nOther dedicated bass-effect records have not been researched here. Absence is not a negative capability claim or market-coverage claim.\n'
    return {'single-guitar.md':guitar,'single-vocal.md':vocal,'single-bass.md':bass,path:specialist,fvpath:fvredirect}

def ensure_specialist_archive_metadata(state, input_hashes):
    if 'separate_specialist_archives' not in state:
        state['separate_specialist_archives'] = {'single-guitar.md':['BOSS SY-1','BOSS SY-200','BOSS AC-3','BOSS VO-1','BOSS XS-100'],'single-bass.md':['BOSS SY-1','BOSS SY-200'],'single-vocal.md':['Flamma FV01','BOSS VO-1 (cross-reference)'],'counted_as_active':False,'moved_on':'2026-10-16','legacy_anchor_redirects_preserved':True,'source_before_move_sha256':{p:input_hashes[p] for p in ('effects/specialist.md','effects/findings/2026-10-14-flamma-fv01.md')}}


def migration_counts(state, membership):
    """Derive live resume summaries without touching dated preservation evidence."""
    return {
        'root_category_and_instrument_views': f"Four-table comparisons: {len(membership['all-guitar.md'])} guitar, {len(membership['all-bass.md'])} documented bass-capable, {len(membership['all-vocal.md'])} vocal; technical and market verification remain incomplete.",
        'warning': f"{state['canonical_root_model_count']} root-canonical models;{state['legacy_only_model_count']} legacy-only. Specification and market research remain incomplete.",
    }


def apply_plan():
    identity()
    payload=json.loads(PLAN.read_text())
    assert not payload['missing'],payload['missing']
    for path,digest in payload['input_hashes'].items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest,'Concurrent change: '+path
    assert hashlib.sha256((ROOT/'research-state.json').read_bytes()).hexdigest()==payload['ledger_hash'],'Concurrent ledger change'
    for path in payload['outputs']:
        assert path in payload['input_hashes'] or not (ROOT/path).exists(),'Concurrent new file: '+path
    # Rollback is the pre-apply Git commit; only exact reviewed documents are written.
    for path,text in payload['outputs'].items():
        (ROOT/path).write_text(text)
        assert (ROOT/path).read_text()==text
    state=json.loads((ROOT/'research-state.json').read_text())
    state['user_requested_comparison_rebuild']['status']='implemented_pending_validation'
    state['user_requested_comparison_rebuild']['next']='Validate all four table memberships, exclusions, model-specific variant values, root/archive links and saved commits; then resume '+state['cursor']['model']+'.'
    state['migration'].update(migration_counts(state, payload['view_membership']))
    state['comparison_membership']=payload['view_membership']
    state['comparison_bass_basis']=payload['bass_membership_basis']
    state['comparison_model_sources']={k:{'link':r['link'],'source_files':r['sources'],'finding_files':r['findings']} for k,r in payload['records'].items()}
    state['instrument_views']['all-guitar.md']={'record_count':len(payload['view_membership']['all-guitar.md']),'scope':'All recorded eligible guitar/acoustic multi-effects; four complete comparison tables, not navigation only','technical_refresh':False}
    state['instrument_views']['all-bass.md']={'record_count':len(payload['view_membership']['all-bass.md']),'bass_focused_record_count':len(BASS_FOCUSED),'shared_bass_capable_count':len(BASS_SHARED),'scope':'All positively documented bass-capable records in current classification, compared across four tables; remaining guitar classification explicitly unresolved','technical_refresh':False}
    state['instrument_views']['all-vocal.md']={'record_count':len(payload['view_membership']['all-vocal.md']),'vocal_only_count':len(VOCAL_ONLY),'combined_instrument_count':len(VOCAL_SHARED),'scope':'All retained vocal/live-mic records across four comparison tables','technical_refresh':False}
    ensure_specialist_archive_metadata(state, payload['input_hashes'])
    state['validation'].update(validation_counts(state, payload['view_membership']))
    (ROOT/'research-state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
    print('Applied reviewed plan: '+', '.join(payload['outputs']))


def category_counts(text, state):
    """Refresh only the live category introduction; preserve historical source counts."""
    prefix, separator, retained = text.partition('## Built-in expression')
    assert separator, 'Category introduction boundary missing'
    prefix, count = re.subn(r'(?<=selected model records from the )\d+(?= root-canonical profiles)', str(state['canonical_root_model_count']), prefix)
    assert count == 1, 'Ambiguous category catalogue count'
    return prefix + separator + retained


def readme_counts(text, state, membership):
    """Project inventory counts into the existing navigation without changing evidence."""
    rows = {
        'all-guitar.md': (r'(\|)\d+ guitar/acoustic', r'\g<1>' + str(len(membership['all-guitar.md'])) + ' guitar/acoustic'),
        'all-bass.md': (r'(\|)\d+ documented bass-capable models: \d+ bass-focused plus \d+ shared', r'\g<1>' + str(len(membership['all-bass.md'])) + ' documented bass-capable models: ' + str(len(BASS_FOCUSED)) + ' bass-focused plus ' + str(len(BASS_SHARED)) + ' shared'),
        'all-vocal.md': (r'(\|)\d+ vocal/live', r'\g<1>' + str(len(membership['all-vocal.md'])) + ' vocal/live'),
    }
    lines = text.splitlines(keepends=True)
    for filename, (pattern, replacement) in rows.items():
        matching = [i for i,line in enumerate(lines) if line.startswith('| **[' + filename + ']')]
        assert len(matching) == 1, 'Ambiguous README view: ' + filename
        i = matching[0]
        lines[i], count = re.subn(pattern, replacement, lines[i])
        assert count == 1, 'README count format changed: ' + filename
    for filename, models in state['root_brand_content'].items():
        prefix = '| [' + filename + '](' + filename + ') |'
        matching = [i for i, line in enumerate(lines) if line.startswith(prefix)]
        assert len(matching) == 1, 'Ambiguous README brand: ' + filename
        assert all('|' not in model and '\n' not in model for model in models), 'Invalid model label'
        labels = {'brand/VALETON.md': {'GP-200': 'GP-200 (GP-200X variant)'}}
        lines[matching[0]] = prefix + ' ' + ', '.join(labels.get(filename, {}).get(model, model) for model in sorted(models,key=natural_key)) + ' |\n'
    indexes=[i for i,line in enumerate(lines) if any(line.startswith('| ['+name+']('+name+') |') for name in state['root_brand_content'])]
    ordered=sorted((lines[i] for i in indexes),key=natural_key)
    for i,row in zip(indexes,ordered):lines[i]=row
    text = ''.join(lines)
    count = state['canonical_root_model_count']
    for pattern, replacement in (
        (r'All \d+ recorded models have root brand sections\.', f'All {count} recorded models have root brand sections.'),
        (r'(Organization migration is (?:incomplete|verified):\*\*) \d+ detailed models are root-canonical; \d+ still rely on legacy source records\.', r'\g<1> '+f"{count} detailed models are root-canonical; {state['legacy_only_model_count']} still rely on legacy source records."),
        (r'(?<=profiles; )\d+ detailed models are root-canonical', f'{count} detailed models are root-canonical'),
        (r'\*\*\d+ active model records', f"**{state['active_model_count']} active model records"),
        (r'(?m)^(\*\*\d+ active model records · )\d+( brands ·)', r'\g<1>' + str(sum(bool(models) for models in state['inventory_by_brand'].values())) + r'\g<2>'),
    ):
        text, matches = re.subn(pattern, replacement, text)
        assert matches == 1, 'README catalogue count format changed: ' + pattern
    return text

def validation_counts(state, membership):
    """Derive live validation metadata from the exact rendered membership."""
    bass = set(membership['all-bass.md'])
    vocal = set(membership['all-vocal.md'])
    return dict(
        unique_brand_model_pairs=state['active_model_count'],
        canonical_root_models=state['canonical_root_model_count'],
        legacy_only_models=state['legacy_only_model_count'],
        guitar_view_models=len(membership['all-guitar.md']),
        bass_view_models=len(bass),
        bass_focused_models=len(bass & set(BASS_FOCUSED)),
        bass_shared_models=len(bass & set(BASS_SHARED)),
        vocal_only_models=len(vocal & set(VOCAL_ONLY)),
        vocal_view_models=len(vocal),
    )


def verify_output_freshness(expected, actual):
    for filename, text in expected.items():
        assert actual.get(filename) == text, (
            'Stale generated comparison: ' + filename +
            '; run comparison-plan, review its outputs, then comparison-apply')

def verify_note_scopes(documents, guards):
    """Keep protected model notes under their intended root model heading."""
    for guard in guards:
        text = documents[guard['file']]
        heading = guard['heading']
        pattern = r'^' + re.escape(heading) + r'$'
        assert len(re.findall(pattern, text, re.M)) == 1, 'Missing/duplicate note: ' + heading
        owned = [body for name, body in sections(text) if name == guard['model']]
        assert len(owned) == 1 and re.search(pattern, owned[0], re.M), (
            guard['file'] + ': note outside ' + guard['model'] + ': ' + heading)


def test_note_scopes():
    guard = {'file': 'BRAND.md', 'model': 'One', 'heading': '### One — verified note'}
    good = '## One\n\n### One — verified note\nEvidence.\n\n## Two\nOther.\n'
    verify_note_scopes({'BRAND.md': good}, [guard])
    for bad in ('## One\nEvidence.\n## Two\n### One — verified note\n',
                good + '\n### One — verified note\n', good.replace(guard['heading'], '### Other note')):
        try:
            verify_note_scopes({'BRAND.md': bad}, [guard])
        except AssertionError:
            pass
        else:
            raise AssertionError('Accepted misplaced, duplicate or missing model note')
    print('PASS: model notes reject wrong owners, duplicate headings and missing headings')


def verify_views():
    identity()
    scope_state = json.loads((ROOT/'research-state.json').read_text())
    scope_guards = scope_state.get('model_note_scope_guards', [])
    verify_note_scopes({g['file']: (ROOT/g['file']).read_text() for g in scope_guards}, scope_guards)
    # Re-extract current brand evidence; never trust an old preview or row counts.
    current = make_plan(persist=False)
    verify_output_freshness(current['outputs'],
                            {name: (ROOT/name).read_text() for name in current['outputs']})
    state=json.loads((ROOT/'research-state.json').read_text())
    assert set(state['comparison_model_sources'])=={b+'::'+m for b,ms in state['inventory_by_brand'].items() for m in ms}
    for field, expected in validation_counts(state, state['comparison_membership']).items():
        assert state['validation'][field] == expected, 'Live validation count is stale: ' + field
    for field, expected in migration_counts(state, state['comparison_membership']).items():
        assert state['migration'][field] == expected, 'Live migration count is stale: ' + field
    category = (ROOT/'MULTI-EFFECTS.md').read_text()
    assert category_counts(category, state) == category, 'Category catalogue count is stale'
    readme = (ROOT/'README.md').read_text()
    assert readme_counts(readme, state, state['comparison_membership']) == readme, 'README catalogue/view counts are stale'
    for filename,ids in state['comparison_membership'].items():
        assert len(ids)==len(set(ids))
        text=(ROOT/filename).read_text()
        comparison_tables=[(h,r,c) for h,r,c in tables(text) if h[0]=='Model / complete evidence']
        assert len(comparison_tables)==4,(filename,len(comparison_tables))
        rendered = {key: {'facts': []} for key in ids}
        labels = {key.replace('::', ' '): key for key in ids}
        for headers, rows, context in comparison_tables:
            for row in rows:
                label = re.match(r'\[([^\]]+)\]', row[0])[1]
                if label in labels:
                    rendered[labels[label]]['facts'].append({'value': ' '.join(row[1:])})
        verify_evidence_owners(rendered, [g for g in state.get('evidence_identity_guards', []) if g['model'] in ids])
        expected=[k.replace('::',' ') for k in ids]
        for headers,rows,context in comparison_tables:
            actual=[re.match(r'\[([^\]]+)\]',r[0])[1] for r in rows]
            assert actual==expected,(filename,context,'membership mismatch')
            assert not set(actual)&set(state['excluded_models'])
        assert '](#)' not in text
        print(f'PASS {filename}: {len(ids)} exact models in each of 4 comparison tables; no excluded model rows')
    for filename in ('all-guitar.md','all-bass.md'):
        assert (ROOT/filename).read_text().count('[Line 6 HX Effects](brand/LINE6.md#hx-effects)')>=4
        assert 'Darkglass::Anagram' in state['comparison_membership'][filename], 'Anagram supports guitar and bass on KosmOS 1.21.1'
        assert 'BOSS::ME-90B' in state['comparison_membership'][filename], 'Documented ME-90B guitar/bass membership missing'
        assert (ROOT/filename).read_text().count('[BOSS ME-90B](brand/BOSS.md#me-90b)')>=4
    for filename in ('all-guitar.md','all-bass.md'):
        rows=[r for h,rs,c in tables((ROOT/filename).read_text()) if h[0]=='Model / complete evidence' and c=='Hardware and expression' for r in rs]
        wireless=next(r for r in rows if r[0].startswith('[Line 6 POD Go Wireless]'))
        standard=next(r for r in rows if r[0].startswith('[Line 6 POD Go]'))
        assert '**2.5 kg**' in wireless[-1] and '**2.35 kg**' not in wireless[-1]
        assert '**2.35 kg**' in standard[-1]
        all_standard_rows=[r for h,rs,c in tables((ROOT/filename).read_text()) if h[0]=='Model / complete evidence' for r in rs if r[0].startswith('[Line 6 POD Go]')]
        assert not any('Wireless-specific operation' in ' '.join(r) for r in all_standard_rows), 'Wireless-only prose leaked into standard POD Go'

    assert (ROOT/'single-guitar.md').exists() and (ROOT/'single-vocal.md').exists() and (ROOT/'single-bass.md').exists()
    assert not list((ROOT/'.github/workflows').glob('*'))
    print('PASS: HX Effects guitar/bass inclusion, POD Go variant mass, specialist segregation and no workflows')

# Instrument membership is explicit and reviewable. It is not inferred from a shared
# enclosure, a BASS tone knob, a capture microphone, or an output connector.
BASS_FOCUSED = [
    'DigiTech::BP355',
    'Yamaha::Magicstomp Bass','Korg::AX3B', 'Zoom::B2', 'Zoom::506II', 'Korg::AX5B', 'Korg::AX3000B', 'VOX::StompLab 1B', 'Sonicake::B Factory QDS-05','Valeton::Rushead Max Bass RH-101','Soran::Go Rig B','BOSS::GT-10B','Korg::AX10B','Zoom::B1X original','Zoom::607','Tech 21::Bass Fly Rig v2','BOSS::ME-50B','Zoom::B2.1u','Flamma::FB200','Zoom::708II','Valeton::Dapper Bass Mini MES-2','Valeton::Dapper Bass VES-2','VOX::StompLab 2B','BOSS::ME-20B','BOSS::GT-1B','BOSS::GX-1B','M-VAVE::TANK-B','M-VAVE::CUBE BABY BASS','Line 6::POD Express Bass','Zoom::B1 FOUR','Zoom::B1X FOUR','Zoom::B2 FOUR','Zoom::B6','Zoom::B1Xon','Zoom::B3n','Zoom::MS-60B','Zoom::MS-60B Plus','Zoom::B1on','Zoom::B3']
VOCAL_ONLY = ['TC-Helicon::VoiceTone Create XT','Flamma::FV05 Recorder','Roland::VT-4','TC-Helicon::Critical Mass','JOYO::R-16 Vocal Lab','Flamma::FV04 Harmony','Flamma::FV03 Character','Flamma::FV02 Doubling','TC-Helicon::Harmony Singer 2','TC-Helicon::Duplicator','TC-Helicon::Mic Mechanic 2','HeadRush::VX5','BOSS::VE-5','TC-Helicon::PERFORM-VE','TC-Helicon::PERFORM-VK','TC-Helicon::PERFORM-V','Audota::AVE-100','BOSS::VE-1','BOSS::VE-2','BOSS::VE-500','BOSS::VE-22','BOSS::VE-20','TC-Helicon::VoiceLive Play','Zoom::V3','Zoom::V6-SP']
VOCAL_SHARED = ['XRecer::XR1','MOD Audio::Duo','Zoom::A3','Alesis::NanoVerb','Behringer::DSP2024P','MOOER::GS1000 Li', 'TC-Helicon::VoiceLive Touch 2','BOSS::SE-50','MOOER::Prime M2','MOOER::Prime P2','Eventide::H90','Zoom::RFX-2200','Zoom::1201','BOSS::GT-001','Zoom::RFX-1000','Yamaha::REV500','TC Electronic::M-One XL','Lexicon::MPX100','Alesis::MIDIverb III','TC Electronic::M350','TC Electronic::M100','Zoom::RFX-2000','Yamaha::SPX1000','Yamaha::SPX2000','Lexicon::MX400','Lexicon::MX300','DigiTech::GNX4','Zoom::RFX-1100','Yamaha::SPX990','Yamaha::SPX900','Alesis::MIDIverb 4','Alesis::MicroVerb 4','Behringer::FX2000','Lexicon::MX200','Line 6::POD X3 Live','Line 6::POD HD500X','Line 6::Helix Stadium XL Floor','Line 6::Helix Floor','TC-Helicon::PERFORM-VG','TC-Helicon::VoiceLive 3 Extreme','BOSS::VE-8','TC-Helicon::Play Acoustic','HeadRush::Core','HeadRush::Prime','Hotone::Ampero II MP-350','Hotone::Ampero II Stage MP-380','Fender::Tone Master Pro','MOOER::GS1000']
BASS_SHARED = {
    'Darkglass::Anagram':'Darkglass documents bass processing in the [Anagram manual](https://www.darkglass.com/pages/anagram-manual) and made 25 guitar blocks available to every Anagram in [KosmOS 1.21.1](https://www.darkglass.com/products/darkglass-suite).',
    'NUX::MG-50Li':'Exact MG-50Li global manufacturer explicitly supports guitar and bass;US manufacturer also identifies bassists. Not inferred from EQ,capture loading or a sibling. https://nuxaudio.com/product/mg50li/ https://www.nux.us/products/mg-50li',
    'MOD Audio::Duo':'Exact original Duo manufacturer product explicitly supports guitar,bass andvoice withindependent processing;noDuoX inference. https://mod.audio/mod-duo/',
    'Fractal Audio::FM9 Turbo':'Own3.x manual explicitly coversTurbo andaccepts guitar/bass atInput1,p21;notMKII sibling inference. https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf',
    'Fractal Audio::FM9 original':'Original/Turbo3.x own manualp21 explicitly accepts guitar/bass atInput1 andalso permits instruments atInputs2/3;notMKII model inference. https://www.fractalaudio.com/downloads/manuals/FM9/FM9-Owners-Manual.pdf',
    'Fractal Audio::FM3 original':'Original1.x manufacturer manualp21 explicitly permits electric guitar,acoustic andbass atinstrument input;notMKII specification transfer. https://manualzz.com/doc/61301482/fractal-fm3-owner-s-manual',
    'Fractal Audio::AM4':'Own AM4 manufacturer product explicitly supports guitar/bass amp and cab processing; not sibling or generic EQ inference. https://www.fractalaudio.com/am4/',
    'Fractal Audio::VP4':'Own VP4 manual v1.06 p24 explicitly lists Bank S bass presets; effects-only guitar/bass processing, no sibling inference. https://www.fractalaudio.com/downloads/manuals/VP4/VP4-Owners-Manual.pdf',
    'BOSS::GS-10':'Own manufacturer product explicitly supports guitar and bass and bass amp modeling; no sibling or generic EQ inference. https://www.boss.info/global/products/gs-10/',
    'BOSS::GX-1':'Own GX-1 OD/DS table explicitly documents bass-tuned drives and bass DI models; not GX-1B equivalence. https://static.roland.com/manuals/gx-1_parameter/en-US/358369163362518667.html',
    'Yamaha::Magicstomp Guitar MK2':'Yamaha MK2 library-linked base manual p10 explicitly permits bass input; MK2 supplement refers to that owner manual. Input suitability only, not Bass-edition algorithms or universal low-end performance. https://usa.yamaha.com/files/download/other_assets/3/334073/magicstomp_mk2_en.pdf',
    'Yamaha::Magicstomp original Guitar':'Original Guitar owner manual p10 explicitly supports bass input alongside guitar and line-level instruments; no Bass-edition algorithms borrowed. https://ca.yamaha.com/files/download/other_assets/7/334107/magicstomp_en.pdf',
    'Tech 21::Acoustic Fly Rig':'Own exact-model product explicitly supports acoustic/electric guitar and bass. https://www.tech21nyc.com/products/flyrig/acoustic-fly-rig/',
    'Zoom::A3':'Own manual p34 lists UprightBass modeling a 3/4 upright bass; not an electric-bass voicing claim. https://manualzz.com/doc/9009531/zoom-a3-acoustic-guitar-preamp-and-effects-operation-manual',
    'MOOER::Prime P1':'Own page explicitly documents bass library and dual bass chains. https://www.mooeraudio.com/products/180.html',
    'Zoom::MS-100BT':'Zoom developer release notes document downloadable bass processing;loaded-effects requirement andcurrent transfer uncertainty retained. https://apps.apple.com/us/app/stompshare/id567649359',
    'LEKATO::ME-01':'Own brand ME-01 page explicitly allocates amp/IR entries16–20 to bass. https://lekatodeal.com/products/lekato-me-01-multi-effects-processor-guitar-pedal-w-6-effects-modules-80-presets-20-irs',
    'Blackstar::ID:X Floor One':'Own family manual256401M-VA-1 01/26 explicitly names One and lists three bass voices/input use. https://www.kirstein.de/docs/manuals/00118929/manual_EN.pdf?h=2b60f8933d3a40a7df062be52bf93b84',
    'Blackstar::ID:X Floor Three':'Own manual256401M-VA-1 01/26 lists three bass voices and guitar/bass/acoustic input use. https://www.kirstein.de/docs/manuals/00118929/manual_EN.pdf?h=2b60f8933d3a40a7df062be52bf93b84',
    'DK::iE-350':'Own manufacturer manual pp11–12 lists bass drive,amp/cabinet models andbass chorus. Not inferred from EQ or sibling iE550. https://www.manualslib.com/manual/4152133/Dk-Ie-350.html?page=12',
    'Lexicon::MX200':'Own manufacturer guide p19 explicitly documents bass-track compression. Use suitable line-level preamp/mixer or recorded-track routing; not direct passive-bass input proof. https://lexiconpro.com/en-US/product_documents/mx200manual_bpdf',
    'BOSS::SE-50':'Own French manufacturer manual,©1990,introduction andguitar/bass connection section explicitly support bass. [Manual mirror](https://fr.scribd.com/document/644989539/Boss-SE-50-fr). Not inferred from SE-70 or a controller.',
    'Behringer::DSP2024P':'Ownmanual explicitly names guitar/bass after appropriate preamplification,section2.7. [Manufacturer manual](https://manualzz.com/doc/1522565/behringer-virtualizer-pro-dsp2024p-user-s-manual).',
    'MOOER::GS1000 Li':'Shared manufacturer manual explicitly covers Li and standard editions, documents guitar/bass input and bass amp/cab library; Li power and mass listed separately.',
    'Valeton::GP-50':'Own manual lists Classic Bass, Foxy Bass, Mess Bass and Bass OD with dry blend. [Manual](https://www.hotone.jp/manuals/valeton/GP-50.pdf).',
    'Valeton::GP-5':'Firmware1.0.3 includes three bass amps and Bass OD. [Own manual pp22–28](https://www.hotone.jp/manuals/valeton/GP-5.pdf).',
    'MOOER::Prime S1':'Exact S1 firmware1.3.4 adds bass amp/cabinet modules and bass presets; Studio1.6.9 notes2024-08-27. Launch guitar-only statement is historical. [Manufacturer](https://cn.mooeraudio.com/Downloads_xq/1.html).',
    'BOSS::MS-3':'Exact manufacturer explicitly documents guitar/bass effects and six simultaneous internal blocks. [Product](https://www.boss.info/global/products/ms-3/).',
    'BOSS::ME-90B':'Bass-oriented processor with documented guitar processing: own Parameter Guide p12 lists GTR CRUNCH, GTR HI GAIN and GTR MODDED as Tone Studio-selectable PREAMP/EQ replacements. Independent multi-effects retained; guitar/bass capability does not imply identical voicing. [Guide](https://static.roland.com/assets/media/pdf/ME-90B_Parameter_eng01_W.pdf).',
    'Soran::Dual Stomp Lite':'Own exact product supports guitar/bass;25guitar+5bass amps/cabs. [Product](https://soranaudio.com/products/27.html).',
    'Soran::Dual Stomp':'Own exact product explicitlysupports guitar/bass and25guitar+5bass amps/cabs;internalLitewordingconflict retained. [Product](https://soranaudio.com/products/28.html).',
    'Soran::Tiny Stomp':'Own manufacturer product andmanual explicitly support guitar/bass;25guitar/5bass amps andmatching cabinets. [Product](https://soranaudio.com/products/34.html).',
    'MOOER::Prime M2':'Own manufacturer manual tone library explicitly selects guitar or bass and lists bass preamps/cabinets. [Manual](https://media.rockboard.de/Artikell_PDF/Manual_PDF/Mooer/EN/ME_Prime_M2_Manual_V2.0_EN.pdf).',
    'MOOER::Prime M1':'Exact manufacturer identifies guitar and bass;20 versus21 bass model conflict retained. [Product](https://www.mooeraudio.com/products/211.html).',
    'MOOER::Prime P2':'Exact P2 release notes add bass amp/cabinet models in Studio1.6.8 and1.6.9. [Manufacturer](https://www.mooeraudio.com/Downloads_xq/2.html).',
    'NUX::MG-300 MKII':'Exact model global page documents eight bass cabinet IRs; amp-count conflict retained. [Manufacturer](https://nuxaudio.com/product/mg300mkii/).',
    "Neural DSP::Quad Cortex": "Exact manufacturer product page explicitly identifies guitar and bass algorithms. [Manufacturer](https://neuraldsp.com/quad-cortex).",
    "Kemper::PROFILER Head MK2": "Exact Head MK2 manufacturer page explicitly identifies electric guitar and bass. [Manufacturer](https://www.kemper-amps.com/store/en/profiler-head-b.html).",
    "Kemper::PROFILER PowerRack MK2": "Exact PowerRack MK2 manufacturer page explicitly identifies electric guitar and bass. [Manufacturer](https://www.kemper-amps.com/store/en_ca/profiler-powerrack-b.html).",
    "Kemper::PROFILER PowerHead MK2": "Exact manufacturer PowerHead MK2 page explicitly identifies electric guitar and bass. [Manufacturer](https://www.kemper-amps.com/store/en/profiler-powerhead-b.html).",
    "Kemper::PROFILER Rack MK2": "Exact manufacturer Rack MK2 page explicitly identifies electric guitar and bass. [Manufacturer](https://www.kemper-amps.com/store/uk/profiler-rack-b.html).",
    "Kemper::PROFILER Stage MK2": "Manufacturer Stage guide p.7 explicitly supports bass; current MK2 store identifies complete Stage processing architecture. [Guide](https://www.kemper-amps.com/download/static/263/Profiler%20Stage%20Quick%20Start%202021.pdf). Exact bass library/low-end performance not certified.",
    "Fractal Audio::FM9 MKII Turbo": "Exact MKII Turbo manufacturer store explicitly supports guitar and bass. [Manufacturer](https://shop.fractalaudio.com/products/fm9-mark-ii-turbo-amp-modeler-multi-fx-floor-unit).",
    "Kemper::PROFILER Player": "Official Player bundle explicitly describes bass use and bass PROFILE/DI routing. [Manufacturer](https://www.kemper-amps.com/store/au/profiler-player-power-bundle.html).",
    "Fractal Audio::FM3 MKII Turbo": "Manufacturer explicitly identifies guitar and bass processing. [Product](https://www.fractalaudio.com/fm3/).",
    "Sonicake::Matribox II QME-100": "Own Matribox II product explicitly lists guitar/bass/acoustic effects. Shared bass,not inferred from Pro or an EQ control. [Manufacturer](https://www.sonicake.com/products/matribox-ii).",
    "Sonicake::Matribox QME-50": "Own original Matribox product explicitly supports guitar/bass/acoustic processing. Shared bass,not low-end performance certification. [Manufacturer](https://www.sonicake.com/products/matribox).",
    "Sonicake::Pocket Master QME-10": "Own Pocket Master product explicitly lists guitar/bass/acoustic amp types. Shared bass;exact bass inventory/performance unresolved. [Manufacturer](https://www.sonicake.com/products/pocket-master).",
    "Sonicake::Matribox II Pro QME-200": "Own firmware1.1.1 manual pp41,44 lists A BassVT/A BassFT bass amps and bass cabinets. Shared bass capability;not performance certification. [Official regional manual](https://www.hotone.jp/files/brands/sonicake/products/matribox-ii-pro/manual/20260803-070736-v5r131-matribox_ii_pro_jp.pdf).",
    "Sonicake::Smart Box QME-20": "Manufacturer Smart Box page explicitly describes presets optimized for guitar and bass. Shared bass capability; bass-specific algorithms and low-end performance remain unverified. [Manufacturer product](https://www.sonicake.com/products/smart-box).",
    'Donner::Arena2000': "Own2022 Arena2000 manual p4 explicitly identifies input for guitar/bass;not connector-only inference. Bass-specific models/low-end performance remain unverified. [Original manufacturer manual](https://device.report/m/173567df81806b4e2da08b004d48be3265a7446aaebd91f140530baca984eb05_optim.pdf).",
    'Eventide::H90': 'Own manual1.12.5 Global Source Type explicitly lists Bass(Tenor) and Sub(Bass), adapting pitch tracking, filters and tone controls. Not sibling or EQ-knob inference. [Manufacturer manual](https://cdn.eventideaudio.com/manuals/h90/1.12.5/content/system-menu/global.html).',
    'Eventide::H9 Max': 'Own H9 User Guide p43 explicitly offers BASS and SYN.BAS source modes optimizing pitch algorithms and filter ranges; not inferred from an EQ knob or sibling. [Manufacturer manual](https://cdn.eventideaudio.com/uploads/2020/07/H9-Manual.pdf).',
    'Zoom::1201': 'Own1201 manual p4 explicitly covers electric guitar or bass through a preamp/compact effect;not direct high-impedance input. [Manufacturer manual](https://www.zoom.co.jp/sites/default/files/products/downloads/pdfs/E_1201.pdf).',
    "Hotone::Ampero Mini MP-50": "Own Mini firmware V2.2 manual explicitly lists five bass amp/preamp models, including SVT and B-15 models; model-specific processing evidence, not inferred from an EQ knob or sibling. [Manufacturer manual](https://res.hotoneaudio.com/prod/support/Ampero%20Mini_Online%C2%A0Manual_EN_Firmware%20V2.2.1773036333483.pdf).",
    'Line 6::Floor POD Plus': 'Own EnglishRevB section2•11 explicitly recommends TubePreamp as direct box for bass;not inferred from Bassman ancestry. [Manual](https://line6.com/data/l/0a060072caf7499051779818f/application/pdf/Floor_POD_Plus_user_manual.pdf)',
    'Behringer::V-AMP 3': 'Manufacturer manual p8 documents two bass-preset banks, with recording-oriented qualification;not bass-specialist equivalence. [Source](https://mediadl.musictribe.com/media/sys_master/h56/hb7/8849514528798.pdf)',
    "Line 6::POD HD300": "Own HD300/HD400 Flash2.0+ Advanced Guide includes Flip Top bass amp and115FlipTop bass cab;installed firmware must be checked.",
    "Fender::Mustang Micro": "Own PR5833 manual Studio Preamp explicitly ideal for bass/acoustic instruments;not inferred from plug compatibility.",
    'BOSS::KATANA:GO':'Own product explicitly provides bass mode3amps and30memories. https://www.boss.info/global/products/katana-go/',
    'Fender::Mustang Micro Plus':'Firmware1.1.11 adds10bassamps;installedfirmware must be checked. https://support.fender.com/hc/en-us/articles/45453482607899-Fender-Mustang-Micro-Plus-Firmware-Update-Instructions',
    'NUX::Mighty Plug MP-2':'Own product explicitly supports guitar and bass processing. https://nuxaudio.com/product/mightyplug/',
    'NUX::Mighty Plug Pro MP-3':'Own product explicitly identifies guitar and bass processing. https://nuxaudio.com/product/mightyplugpro/',
    'TC Electronic::PLETHORA X5':'Own official product explicitly documents bass-oriented global cabinet simulation. https://www.tcelectronic.com/en/products/0709-AIK',
    'Lexicon::MX400':'Own combined MX400/MX400XL manual p25 explicitly lists bass-track compression; appropriate line-level preamp/mixer or recorded-track routing required. https://adn.harmanpro.com/product_documents/documents/921_1516997571/MX400_and_MX400XL_Manual_18-0446V-F_original.pdf',
    'Lexicon::MX300':'Own manufacturer manual E p25 explicitly lists bass-track compression; use suitable line-level preamp/mixer or recorded-track routing. https://adn.harmanpro.com/product_documents/documents/916_1515793555/MX300_Manual_18-0473V-E_original.pdf',
    'Yamaha::SPX990':'Own Yamaha operation manual preset applications explicitly include Bass, Guitar and Vocal, printed pp12–13; suitable line-level preamp/mixer routing. [Manual](https://www.audiorama-berlin.de/pdf/yamahaspx990man.pdf).',
    'Behringer::FX2000':'Manufacturer explicitly lists bass,guitar andvocals;use suitable line-level amp/mixer routing. [Product](https://www.behringer.com/en/products/0828-AAG).',
    'DigiTech::GNX4':'Own manual p19 explicitly connects guitar or bass and documents amp modeling for both. https://digitech.com/wp-content/uploads/2022/09/GNX4Manual_original.pdf',
    'DigiTech::GNX3':'Manufacturer explicitly documents bass amp modeling for recording rhythm tracks. [GNX3 product](https://digitech.com/dp/gnx3/).',
    "Line 6::POD HD400":"Own HD300/400 Advanced Guide RevA for Flash2.0 lists Flip Top bass amp and115 Flip Top bass cab,pp5•9–11. [Official guide](https://line6.com/data/6/0a06434df9be5005ac8bcc52f/application/pdf/POD%20HD300%20Advanced%20Guide%20%28%20Rev%20A%20%29.pdf).",
    'Line 6::POD XT Live':'Conditional: manufacturer Bass Expansion listing explicitly includes PODxt Live and adds28 bass amps/22 cabinets. Optional authorization required; seller license and current activation unverified. [Manufacturer listing](https://shop-us.line6.com/standard-model-packs/bass-expansion-pack/).',
    'Line 6::POD X3 Live':'Own Live product documentation explicitly lists bass amp/cab models and instrument input. [Product](https://line6.com/legacy/podx3live?locale=en_US).',
    'Behringer::Bass V-AMP PRO':'Own manufacturer manual explicitly covers rack PRO for bass, acoustic/electric guitar and keyboards, with its own rack I/O columns. [Manual](https://images.thomann.de/pics/atg/atgdata/document/manual/163587_manual_engl.pdf).',
    'Behringer::Bass V-AMP':'Manufacturer explicitly advertises desktop Bass V-AMP for bass, acoustic/electric guitar and keyboards; shared multi-instrument classification preserves its bass role. [Product](https://www.behringer.com/en/products/0709-AAC).',
    'Line 6::AMPLIFi FX100':'Manufacturer AMPLIFi/Firehawk model descriptions explicitly describe Tube Instrument Preamp as intended for piezo acoustic or bass. [Model descriptions](https://kb.line6.com/full-list-of-amplifi-firehawk-series-amps-effects-and-cabs).',
    'Line 6::POD HD500X':'Own Advanced Guide Rev A section6•4 explicitly recommends Flip Top bass amp/cab; section7•9 documents Vintage Pre with bass amps. [Official guide](https://l6c-acdn2.line6.net/data/6/0a06434c6fb051e03e8ab63dc/application/pdf/POD%20HD500X%20Advanced%20Guide%20%28%20Rev%20A%20%29.pdf).',
    'Line 6::Helix Stadium XL Floor':'Own Stadium rear manual explicitly supports bass amplifiers in4/7cable setups;USB chapter explicitly identifies bass DI input processing.',
    'Line 6::Helix Floor':'Own Floor product AUX input explicitly accepts active bass;own Cheat Sheet says guitar or bass instrument input.',
    'HeadRush::Pedalboard':'Own official Pedalboard product explicitly models Ampeg B15/SVT bass amps and Darkglass bass preamp; not inferred from a BASS EQ knob or sibling.',
    'HeadRush::Gigboard':'Own official Gigboard product explicitly identifies instrument input for guitars and basses; not inferred from other boards.',
    'BOSS::Pocket GT':'Own Parameter Guide Rev02 pp17–18 explicitly labels presets71–90 for bass guitar; not inferred from GT1 sibling or EQ.',
    'Line 6::HX One':'Official HX One FAQ explicitly identifies guitarists and bassists; product input instructions explicitly include bass guitar. One selected model plus gate.',
    'Line 6::Pocket POD':'Own Reference Manual §3•2 explicitly suggests Tube Preamp as a direct box for bass; not general certification of all guitar models.',
    'Line 6::M9':'Official M5/M9/M13 FX Parameters §3•6 explicitly documents Bass Octaver for bass; algorithm suitability varies.',
    'Line 6::M5':'Official M5/M9/M13 FX Parameters §3•6 explicitly describes Bass Octaver as great for bass; §3•9 also documents bass use for 4 Band Shift EQ. One selected model plus gate; suitability varies by algorithm.',
    "Line 6::POD HD500":"Original HD500 Advanced Guide v2.10 Rev A pp.6•4,6•6,6•13,6•15 explicitly recommends Flip Top bass amp, matching 1×15 cabinet and eight bass-cab microphone models. This establishes model-specific bass support without relying on HD500X or later paid packs. [Official guide](https://l6c-acdn2.line6.net/data/6/0a06434dc1a55085c5d6532bf/application/pdf/POD%20HD500%20Advanced%20Guide%20v2.10%20%28%20Rev%20A%20%29.pdf).",
    'Korg::PANDORA stomp':'Korg specifies guitar/bass input and explicitly marks bass-specific amps/cabs/effects.',
    'Zoom::MS-70CDR Plus':'Own manufacturer preset Ver1.00 patch004 Phase Room explicitly covers guitar or bass;own effects include bass chorus andbass autowah. Not original/seller inference. [Preset list](https://zoomcorp.com/media/documents/E_MS-70CDRplus_Patchlist.pdf).',
    'Zoom::MS-70CDR':'Original manufacturer MS-70CDR product explicitly identifies guitar/bass effects and manual p.4 bass input. Not inferred from plus or a BASS EQ knob. [Primary product](https://zoomcorp.com/en/us/multi-effects/multistomp-pedals/ms-70cdr/).',
    'Zoom::A1X FOUR':'Official shared A1 FOUR/A1X FOUR product explicitly names acoustic bass. Scope is acoustic bass;A1 FOUR demonstration is not an A1X-specific demonstration or universal electric-bass certification. [Primary product](https://zoomcorp.com/en/gb/multi-effects/acoustic/A1-FOUR-A1X-FOUR/).',
    'Zoom::A1 FOUR':'Official A1 FOUR/A1X FOUR product page explicitly names acoustic bass and demonstrates A1 FOUR with upright bass; octaves and piezo processing. Scope is acoustic/upright bass,not universal electric-bass equivalence. [Primary product](https://zoomcorp.com/en/gb/multi-effects/acoustic/A1-FOUR-A1X-FOUR/).',
    'Neural DSP::Nano Cortex':'Exact manufacturer product page explicitly describes a complete guitar or bass rig; device list includes four bass amp captures, a bass drive capture and two bass cabinets. [Primary product](https://neuraldsp.com/nano-cortex).',
    'IK Multimedia::TONEX Pedal':'Standard TONEX Pedal manufacturer-authored manual v1.0.4 pp.4,13 explicitly identifies guitar/bass use; current standard Reloaded preset documentation includes bass banks. [Original manual mirror](https://files.kraftmusic.com/media/ownersmanual/TONEX_Pedal_User_Manual.pdf). Not inferred from Bass Edition.',
    'IK Multimedia::TONEX ONE':'Standard TONEX ONE manufacturer announcement24April2024 explicitly identifies guitar/bass rigs; original model manual v1.0rev05 pp.4,32 confirms. Not inferred from Bass Edition or a BASS EQ knob. [Primary announcement](https://www.ikmultimedia.com/news/index.php?id=TonexOneAnnounced).',
    'Line 6::Helix LT':'LT-specific manufacturer comparison chart v1.03 explicitly lists twelve bass amp models and Return1/2 guitar/bass inputs; not sibling inference.',
    'MOOER::GS1000':'Exact manufacturer manual specifies guitar/bass input, ten bass amp models and ten bass cabinet models; regional product confirms bass use.',
    'HeadRush::Prime':'Model-specific manufacturer Prime input/routing and bass library evidence; not inferred from Core.',
    'Audota::AME-200':'Model-specific finding explicitly describes guitar/bass capability.',
    'Audota::AME-200 Pro':'Separate Pro finding explicitly describes guitar/bass capability.',
    'BOSS::GT-1000CORE':'Bass mode and bass drive types in retained BOSS comparison.',
    'BOSS::GT-1000':'Guitar/bass processing in retained BOSS comparison.',
    'BOSS::GX-10':'Nine bass amps in the documented 32-amp library.',
    'BOSS::GX-100':'Version 2 adds six bass amps; retained dated primary evidence.',
    'BOSS::GM-800':'GK-5B/Serial GK bass use; requires divided pickup/interface.',
    'HeadRush::Core':'Guitar/bass processing retained in existing bass classification; mic is separate.',
    'HeadRush::MX5':'Root model explicitly identifies guitar/bass processing.',
    'HeadRush::Flex Prime':'Root model explicitly documents guitar/bass library.',
    'Fender::Tone Master Pro':'Root model explicitly identifies guitar/bass processing.',
    'Hotone::Ampero MP-100':'Complete model-specific finding identifies guitar/bass multi-effects.',
    'Hotone::Ampero II Stomp MP-300':'Complete model-specific finding identifies guitar/bass multi-effects.',
    'Hotone::Ampero II MP-350':'Complete model-specific finding explicitly identifies guitar/bass/vocal processing.',
    'Hotone::Ampero II Stage MP-380':'Separate Stage finding explicitly identifies guitar/bass/vocal processing.',
    'Hotone::Ampero One MP-80':'Manufacturer input and model-specific acoustic/bass library evidence.',
    'Line 6::HX Stomp':'Documented bass-capable HX processing in retained bass classification.',
    'Line 6::HX Effects':'Manufacturer FAQ explicitly identifies guitar and bass rigs.',
    'Line 6::HX Stomp XL':'Firmware 3.80 appendix includes seventeen bass amp models.',
    'Line 6::POD Go':'Model-specific bass amps and firmware 2.50 bass additions.',
    'Line 6::POD Go Wireless':'Explicit manufacturer-shared POD Go documentation includes bass models.',
    'MOOER::GE1000':'Model-specific appendix includes bass preamps and cabinets.',
    'MOOER::GE1000 Li':'Manufacturer shared manual explicitly covers Li; guitar/bass finding retained.',
    'MOOER::GE250':'Existing bass view documents bass-capable library; count conflicts retained.',
    'M-VAVE::TANK MINI':'Five bass amps and factory bass banks.',
    'M-VAVE::MK-20':'Model-specific finding explicitly identifies guitar/bass processing.',
    'M-VAVE::MK-300':'Thirty bass amps and twenty-five bass cabinets in retained library.',
    'M-VAVE::TANK-PRO':'Model-specific bass EQ/amp entries.',
    'M-VAVE::ANN Blackbox':'Five bass amps/cabs and bass factory presets.',
    'M-VAVE::Pocket Amp':'Five bass amps/cabs in the model-specific library.',
    'NUX::MG-300 original':'Model-specific root profile retains firmware-added bass processing.',
    'NUX::MG-400':'Model-specific acoustic/bass cabinet content documented; no blanket bass-amp claim.',
    'NUX::MG-30':'Five bass amps in manufacturer 35-amp breakdown.',
    'Roland::GR-55':'Separate guitar/bass modes with bass modeling and firmware-qualified factory memory; GK required.',
    'Valeton::GP-100':'Forty-five guitar/bass/acoustic amp models in retained evidence.',
    'Valeton::GP-150':'Ten bass factory presets in retained model-specific record.',
    'Valeton::GP-180':'Documented bass-related processing in retained bass comparison; full profile remains partial.',
    'Valeton::GP-200':'Explicit guitar/bass/acoustic amp/cab library.',
    'Valeton::GP-200LT':'Root record explicitly identifies guitar/bass/acoustic processing.',
    'Valeton::GP-200JR':'Root record explicitly identifies guitar/bass/acoustic processing; manual copy errors retained.',
    'XRecer::XR1':'The [XR1 FAQ](https://www.xrecer.com/pages/faq) explicitly supports bass through an instrument input with its own effects and routing.',
    'Zoom::G11':'V2 adds nine bass amps and bass effects; root record retains dated distinctions.',
}

GROUPS = {
    'expression': r'expression|\bEXP\b|^external control|^control / FS01 assignments$',
    'controls': r'^level / source conflict$|k/f/b|knob|rotary|footswitch|buttons|^controls|physical controls|expression.*controls',
    'display': r'display|screen|diagonal|monochrome|touch|^evidence and remaining uncertainty$',
    'body': r'dimension|width|w×|weight|body|size|mass|^physical$',
    'processing': r'^delay /|^(?:eq|amp|cab|cabinet) /|^delay / (?:source wording|time limits)$|^historical count conflict$|^delay claim conflict$|^firmware-qualified model|processing|simultaneous|architecture|model-total disagreement|block|categor|choice|library|^modules|factory amps|efx|^effects',
    'memory': r'^factory /.*reset|memory|preset|storage',
    'sound': r'^pitch /|^bass drive /|^vocal / bass scope$|^bass capability|^(?:bass / (?:instrument|vocal)|instrument) scope$|synth|acoustic|harmony|special sound|^sound|^vocal$|^instrument/function$',
    'loading': r'\birs?\b|capture|\bnam\b|loading|import(?:ing|s)?\b|proprietary',
    'io': r'^midi\b|^control / usb$|^audio(?: /| levels| noise)|^instrument / input requirements$|^midi / backup$|^analog|^conversion(?: /|$)|^audio(?:/control| inputs?| outputs?)$|^level conflict$|^built-in instrument wireless$|\bports?\b|connections?|i/o|^inputs?|^(?:main )?outputs?|^aux|headphones?|fx loop|microphone|phantom|pickup|midi.*usb|usb.*control|data.*control|control.*data|instrument.*loop|instrument.*aux',
    'power': r'^manual / revision conflicts$|power|battery|^dc|^supply$',
    'editor': r'^usb\b|app|software|edit|config|record|usb.*audio|^audio$|^usb$|^digital|^audio interface$',
    'live': r'\btuner\b|^save / tuner / gate$|^tuner / bypass$|automation|live|practice|practical|stage|loop|drum|^extra|^other.*feature|^feature|scene|firmware|routing|operation',
}

def clean(value):
    # Source marker shorthand is resolved through the linked full model record;
    # never leave broken reference-style links in generated standalone views.
    value=re.sub(r'(?<!!)\[([^\]]+)\](?!\()',r'\1',value)
    value=value.replace('|','&#124;').replace('\n',' ')
    return re.sub(r'\s+',' ',value).strip()

def verify_field_coverage(records):
    """Reject unclassified evidence before generating catalogue comparisons."""
    provenance = {'Documentation', 'Manufacturer verification limits',
                  'Manufacturer identity', 'Manufacturer identity / revision'}
    missing = []
    for key, record in records.items():
        for fact in record['facts']:
            field = fact['field']
            if field in provenance or re.search(r'IDR|USD|price|retail|used evidence|commit', field, re.I):
                continue
            if not any(re.search(pattern, field, re.I) for pattern in GROUPS.values()):
                missing.append((key, field))
    assert not missing, ('Unclassified comparison evidence', sorted(set(missing)))

def cell(record, group):
    selected=[]
    seen=set()
    # Canonical/complete field rows take precedence over looser legacy summary rows.
    for fact in record['facts']:
        field=fact['field']
        if re.search(r'IDR|USD|price|retail|used evidence|commit',field,re.I):
            continue
        if not re.search(GROUPS[group],field,re.I):
            continue
        if group=='loading' and re.search(r'analog|converter',field,re.I) and not re.search(r'\bIRs?\b|\bNAM\b|capture',field,re.I):
            continue
        if group=='loading' and re.match(r'^(?:editor|software)\b',field,re.I) and not re.search(r'\bIRs?\b|\bNAM\b|capture|loading|conversion|synth',field,re.I):
            continue
        if group=='io' and re.search(r'display|screen|diagonal',field,re.I):
            continue
        value=clean(fact['value'])
        identity=(field.lower(),value)
        if identity in seen or value in ('?','**?**',''):
            continue
        seen.add(identity)
        if group=='expression' and field=='External expression':
            if 'No built-in' in fact['context']:
                value='Built-in: no. External: '+value
            elif 'Built-in expression' in fact['context']:
                value='Built-in: yes. External: '+value
        selected.append('**'+clean(field).replace('**','')+':** '+value)
    return '<br>'.join(selected) if selected else '? — not established in retained model evidence'

def price_cells(record):
    used=[]
    other=[]
    for fact in record['facts']:
        label=fact['field']
        if label == 'IDR qualified observations':
            label = 'IDR observations and qualifications'
        value=clean(fact['value'])
        if not re.search(r'IDR|retail evidence|retail observation|^prices|^idr$',label,re.I):
            continue
        # Explicit IDR rows include condition/stock qualifications and amounts in
        # labels. Preserve them even when their value contains no currency token.
        if 'USD' in label or not value:
            continue
        if not re.search(r'\bIDR\b', label, re.I) and not ('Rp' in value or '?' in value):
            continue
        entry='**'+clean(label).replace('**','')+':** '+value
        # 'Second offer' is ordinal; require an affirmative second-hand label.
        # 'Like new' describes used condition and must not trigger the new-price guard.
        condition_label = re.sub(r'\blike[-\s]+new\b', '', label, flags=re.I)
        used_label = re.search(r'\b(?:used|preloved|bekas|second[-\s]+hand|second\s+like[-\s]+new)\b|\bexplicit(?:ly)?\s*(?:\*\*)?second\b', label, re.I)
        if used_label and not re.search(r'new|retail',condition_label,re.I):
            used.append(entry)
        else:
            other.append(entry)
            # Many canonical records preserve qualified used evidence in a retail/used
            # paragraph. Keep its wording rather than extracting an unqualified number.
            # Match affirmative condition labels, not "new/used unknown" caveats.
            condition = (r'(?<!\w)(?:\*\*)?(?:explicit(?:ly)?\s*used|usedlike-new|used\s+IDR|seller-labelled\s+used)(?=[^.)\]\n]{0,80}Rp)'
                         r'|(?:^|(?<=[.;])\s+|<br>|\n)(?:\*\*)?used'
                         r'(?=\s*(?:\*\*)?\s*(?::\s*)?(?:\*\*)?\s*Rp)')
            for hit in re.finditer(condition, value, re.I):
                if re.search(r'(?:not establish|not proof of|not verified as|\bno|\bnot|without)\s*$', value[:hit.start()], re.I):
                    continue
                tail = value[hit.end():]
                if re.match(r'[\s:*]*(?:\?|unknown\b|unverified\b|not\b)', tail, re.I):
                    continue
                # Preserve condition/stock caveats but stop before another offer.
                boundary = re.search(r'(?:[.;]\s+|\n|<br>)(?:\*\*)?(?:separate\b|historical\s*retail\b|retail\b|new\b)', tail, re.I)
                end = hit.end() + boundary.start() if boundary else len(value)
                excerpt = value[hit.start():end].strip()
                if 'Rp' in excerpt:
                    used.append(excerpt)
    return ('<br>'.join(dict.fromkeys(used)) or '? — no qualified used IDR amount established'), ('<br>'.join(dict.fromkeys(other)) or '? — no qualified retail/new IDR amount established; foreign prices are not converted')

def model_picture(state, key):
    view = state.get('model_images', {}).get('models', {}).get(key, {}).get('views', {}).get('top')
    if not view:
        return '<br>Top image pending'
    url = view['image_url']
    if not url.startswith('https://'):
        url = 'brand/' + url
    escaped = html.escape(url, quote=True)
    caption = html.escape(view['caption'], quote=True)
    return '<br><a href="' + escaped + '"><img src="' + escaped + '" alt="' + caption + '" title="' + caption + '" width="160" loading="lazy"></a>'


def table(records, ids, headers, groups, state=None):
    result=['| Model / complete evidence | '+' | '.join(headers)+' |','|'+'---|'*(len(headers)+1)]
    for key in ids:
        record=records[key]
        name=record['brand']+' '+record['model']
        cells=price_cells(record) if groups==['prices'] else [cell(record,g) for g in groups]
        picture = model_picture(state, key) if state is not None else ''
        result.append('| ['+name+']('+record['link']+')'+picture+' | '+' | '.join(cells)+' |')
    return '\n'.join(result)+'\n'

def render(records,state,write_preview=True):
    assert len(records)==state['active_model_count']
    guitar=[k for k in records if k not in BASS_FOCUSED+VOCAL_ONLY]
    bass=[k for k in records if k in BASS_FOCUSED or k in BASS_SHARED]
    vocal=[k for k in records if k in VOCAL_ONLY+VOCAL_SHARED]
    ids={'all-guitar.md':guitar,'all-bass.md':bass,'all-vocal.md':vocal}
    descriptions={
        'all-guitar.md':'All '+str(len(guitar))+' recorded guitar/acoustic **multi-effects**, including effects-only HX Effects and Cerberus. Amp modeling, an expression pedal and floor operation are not inclusion requirements. Dedicated single-function pedals are in [single-guitar.md](single-guitar.md), outside these tables and active counts.',
        'all-bass.md':str(len(bass))+' recorded bass-focused or explicitly documented bass-capable multi-effects: '+str(len(BASS_FOCUSED))+' bass-focused and '+str(len(BASS_SHARED))+' shared models. This compares actual model records, not only bass-branded units. Capability evidence is listed below; it does not establish equal low-end retention or every effect working equally well on bass.',
        'all-vocal.md':'All '+str(len(vocal))+' recorded vocal or live mic-path multi-effects: '+str(len(VOCAL_ONLY))+' vocal-only and '+str(len(VOCAL_SHARED))+' with independent acoustic/general-instrument processing. Guitar-thru/chord detection is not a processed guitar path. FV01 remains excluded in [single-vocal.md](single-vocal.md); a mic input does not imply harmony or pitch correction.',
    }
    outputs={}
    for filename,model_ids in ids.items():
        title={'all-guitar.md':'All guitar and acoustic-guitar multi-effects — comparison','all-bass.md':'All bass multi-effects — comparison','all-vocal.md':'All vocal and live mic-path multi-effects — comparison'}[filename]
        text='# '+title+'\n\n[Guitar](all-guitar.md) · [Bass](all-bass.md) · [Vocal](all-vocal.md) · [Category](MULTI-EFFECTS.md) · [Repository](README.md)\n\n'+descriptions[filename]+'\n\n'
        text+='These are **comparisons of the recorded catalogue**, not exhaustive market coverage or fresh stock certification. Organized 2026-10-16 from the linked source records; their original technical/price dates, firmware, revision and access limits still apply. Every model remains partial. **? means unverified, not No.** Read the complete linked record for sources and conflicting evidence; this view does not silently resolve those conflicts.\n\n'
        text+='K/F/B = independently adjustable rotary controls / footswitches / separate buttons; toe and power switches are additional unless explicitly stated. Body axes and mass qualifications are retained. Color does not prove touch; USB audio does not prove bus power; IRs, native NAM, converted NAM and proprietary captures differ.\n\n'
        text+='Model thumbnails appear below each name; click for the full image. The linked record preserves original source links and inspection notes. Stock, unlit and angled views retain their qualifications; a thumbnail is not proof of powered operation. [Small galleries by brand](PHOTOS.md) · [Verification gaps](RESEARCH-GAPS.md).\n\n'
        text+='## Hardware and expression\n\n'+table(records,model_ids,['Built-in / external / toe expression','Knobs / footswitches / buttons','Display diagonal / color / touch','Dimensions / mass / size'],['expression','controls','display','body'], state=state)
        text+='\n## Processing and memory\n\n'+table(records,model_ids,['Simultaneous blocks / category choices','Factory / user / total memory','Synth / acoustic or vocal functions','IR / NAM / proprietary captures'],['processing','memory','sound','loading'], state=state)
        text+='\n## Connections, power and practical use\n\n'+table(records,model_ids,['Audio / control I/O','Voltage / polarity / current / battery / USB power','Editors / recording / platform distinctions','Looper / drums / scenes / routing'],['io','power','editor','live'], state=state)
        text+='\n## Separate IDR asking-price evidence\n\nAll amounts are dated asking observations, **not a verified used-to-new range, completed sale or checkout stock**. Sold-out, voucher, region, bundle, condition and cached-access qualifications belong to the offer and remain visible. Missing IDR is not estimated from USD. A retail-labelled offer is not independently confirmed new condition.\n\n'+table(records,model_ids,['Used IDR evidence / limitations','Retail, new, conditional or historical IDR evidence / limitations'],['prices'], state=state)
        if filename=='all-bass.md':
            text+='\n## Why shared models are included\n\n| Shared model | Retained bass evidence |\n|---|---|\n'
            text+='\n'.join('| ['+records[k]['brand']+' '+records[k]['model']+']('+records[k]['link']+') | '+basis+' |' for k,basis in BASS_SHARED.items())+'\n'
            unresolved=[k for k in guitar if k not in BASS_SHARED]
            text+='\n## Bass classification still unresolved\n\nThese other guitar/acoustic records have **not been certified bass-capable or unsuitable** by this pass. They stay outside the positive bass comparison until model-specific evidence establishes the intended processing path; a BASS EQ knob or sibling product is insufficient.\n\n'
            text+='; '.join('['+records[k]['brand']+' '+records[k]['model']+']('+records[k]['link']+')' for k in unresolved)+'.\n'
        text+='\n## Scope and provenance\n\nInstrument views overlap and must not be summed. All '+str(state['active_model_count'])+' active models count once in `research-state.json`; the six explicitly excluded archives never enter these tables. Former/donated eligible devices remain without private receipt/order/payment details. Root brand records take precedence where consolidated; legacy sources remain for full evidence until a checked lossless merge. No GitHub workflow is used.\n'
        outputs[filename]=text
        if write_preview:
            Path('/tmp/instrumentfx-'+filename).write_text(text)
    return {'outputs':outputs,'view_membership':ids,'bass_membership_basis':BASS_SHARED}

def test_output_freshness():
    expected = {'all-guitar.md': 'new technical evidence',
                'all-bass.md': 'bass evidence', 'all-vocal.md': 'vocal evidence'}
    verify_output_freshness(expected, dict(expected))
    for filename in expected:
        stale = dict(expected)
        stale[filename] = 'old evidence with unchanged model membership'
        try:
            verify_output_freshness(expected, stale)
        except AssertionError as error:
            assert filename in str(error)
        else:
            raise AssertionError('Stale comparison accepted: ' + filename)
    print('PASS: stale technical content is rejected in each instrument view, even with unchanged membership.')

def test_comparison_selection():
    # Exact-model manufacturer guitar/bass support must reach every bass table.
    payload = make_plan(persist=False)
    key = 'NUX::MG-50Li'
    assert key in payload['view_membership']['all-bass.md'], 'MG-50Li omitted despite explicit manufacturer bass support'
    bass_sections = dict(sections(payload['outputs']['all-bass.md']))
    for heading in ('Hardware and expression', 'Processing and memory',
                    'Connections, power and practical use', 'Separate IDR asking-price evidence'):
        assert bass_sections[heading].count('| [NUX MG-50Li]') == 1, 'MG-50Li missing or duplicated in ' + heading
    assert 'https://nuxaudio.com/product/mg50li/' in payload['bass_membership_basis'][key]
    assert key not in BASS_FOCUSED, 'Shared MG-50Li classified as bass-only'
    test_output_freshness()
    current = '| Required field | Evidence |\n|---|---|\n| IR | 16 user slots |\n'
    fixture = 'Historical capacity unknown\n<!-- comparison evidence begins -->'+current+'<!-- comparison evidence ends -->Archive remains'
    assert comparison_body(fixture) == current
    assert comparison_body('Legacy without markers') == 'Legacy without markers'
    for invalid in ('<!-- comparison evidence begins -->', '<!-- comparison evidence ends -->', '<!-- comparison evidence ends --><!-- comparison evidence begins -->', fixture+fixture):
        try:
            comparison_body(invalid)
        except AssertionError:
            pass
        else:
            raise AssertionError('Malformed comparison range accepted')
    state = json.loads((ROOT/'research-state.json').read_text())
    membership = state['comparison_membership']
    expected_summary = f"Four-table comparisons: {len(membership['all-guitar.md'])} guitar, {len(membership['all-bass.md'])} documented bass-capable, {len(membership['all-vocal.md'])} vocal; technical and market verification remain incomplete."
    assert state['migration']['root_category_and_instrument_views'] == expected_summary, 'Live migration summary has stale instrument counts'
    expected_warning = f"{state['canonical_root_model_count']} root-canonical models;{state['legacy_only_model_count']} legacy-only. Specification and market research remain incomplete."
    assert state['migration']['warning'] == expected_warning, 'Live migration warning has stale inventory counts'
    readme = (ROOT/'README.md').read_text()
    stale = re.sub(r'(\| \[brand/JOYO.md\]\(brand/JOYO.md\) \|)[^\n]+', r'\g<1>GEM BOX original,II,III |', readme)
    projected = readme_counts(stale, state, state['comparison_membership'])
    joyo_row = next(line for line in projected.splitlines() if line.startswith('| [brand/JOYO.md]'))
    assert all(model in joyo_row for model in state['root_brand_content']['brand/JOYO.md']), 'README brand navigation dropped a recorded model'
    assert readme_counts(projected, state, state['comparison_membership']) == projected
    category_fixture = '14 selected model records from the 229 root-canonical profiles\n## Built-in expression\nHistorical 229 root-canonical profiles'
    projected_category = category_counts(category_fixture, {'canonical_root_model_count': 317})
    assert 'from the 317 root-canonical profiles' in projected_category
    assert projected_category.endswith('Historical 229 root-canonical profiles')
    assert category_counts(projected_category, {'canonical_root_model_count': 317}) == projected_category
    print('PASS: explicit comparison selection keeps current evidence, preserves legacy fallback and rejects malformed ranges.')


def test_field_projection():
    ordinal = {'facts': [{'field': 'IDR / second condition-unverified sold-out offer', 'value': 'Rp4.350.000; used/new condition unknown.', 'context': ''}]}
    used_cell, other_cell = price_cells(ordinal)
    assert used_cell.startswith('?'), 'Ordinal second was misread as second-hand condition'
    assert 'Rp4.350.000' in other_cell, 'Condition-unverified ordinal offer lost'
    secondhand = {'facts': [{'field': 'Second-hand IDR', 'value': 'Rp3.000.000; seller explicitly labels second-hand.', 'context': ''}]}
    assert 'Rp3.000.000' in price_cells(secondhand)[0], 'Explicit second-hand evidence lost'
    ordinal_cached = {'facts': [{'field': 'IDR Second condition-unverified cached ask', 'value': 'Rp28.980.000; condition unknown.', 'context': ''}]}
    assert price_cells(ordinal_cached)[0].startswith('?'), 'Ordinal cached ask became used evidence'
    for label in ('IDR Explicit **Second like new**, stock unconfirmed', 'IDR Explicit SECOND'):
        record = {'facts': [{'field': label, 'value': 'Rp2.400.000; seller condition label, not inspected.', 'context': ''}]}
        assert 'Rp2.400.000' in price_cells(record)[0], ('Explicit second-hand condition lost', label)
    # Condition words in caveats or retailer prose are not used-price evidence.
    for caveat in (
        'Rp18.910.000 sold out. Not an available new/used price. Late compensation Rp10.000.',
        'Rp4.200.000. Used/new condition unknown; compensation Rp10.000 is not deducted.',
        'Used **?**. Retail **Rp1.650.000**, stock unconfirmed.',
        'Retail Rp4.999.000. Used **?**. Separate retailer Rp4.773.000, sold out.',
        'Rp8.900.000 for [explicitly used unit](https://example.com); retail Rp11.229.000.',
    ):
        record = {'facts': [{'field': 'IDR observations and qualifications', 'value': caveat, 'context': ''}]}
        used_cell, other_cell = price_cells(record)
        assert used_cell.startswith('?'), ('Qualification promoted to used evidence', caveat, used_cell)
        assert caveat in other_cell, 'Complete qualification must remain in the other-price column'
    for statement in ('ExplicitusedRp320.000 SOLD OUT; not a current lower bound.',
                      'Usedlike-newRp320.000; older ask, stock unknown.',
                      'Used IDR:Rp2.125.000 SOLD OUT; seller title says Bekas.'):
        record = {'facts': [{'field': 'IDR observations and qualifications', 'value': statement, 'context': ''}]}
        assert 'Rp' in price_cells(record)[0], ('Explicit used evidence lost', statement)
    bold = {'facts': [{'field': 'IDR observations', 'value': '**ExplicitusedRp320.000 SOLD OUT**', 'context': ''}]}
    assert price_cells(bold)[0] == '**ExplicitusedRp320.000 SOLD OUT**', 'Used label formatting lost'
    mixed = {'facts': [{'field': 'IDR observations and qualifications',
                        'value': 'Used **Rp320.000**, sold out. Retail **Rp520.000**, stock unknown.', 'context': ''}]}
    used_cell, other_cell = price_cells(mixed)
    assert 'Rp320.000' in used_cell and 'Rp520.000' not in used_cell, 'Separate retail amount leaked into used excerpt'
    assert 'Rp520.000' in other_cell, 'Retail evidence was lost'
    negative = {'facts':[{'field':'IDR qualified observations','value':'Seller name does not establish used condition. Another offer Rp5.929.110 is sold out.','context':''}]}
    assert price_cells(negative)[0].startswith('?'), 'Negated condition leaked into used-price evidence'
    positive = {'facts':[{'field':'Used IDR','value':'Rp3.000.000 seller-labelled used; stock unconfirmed','context':''}]}
    assert 'Rp3.000.000' in price_cells(positive)[0]
    qualifiers = {'facts': [
        {'field': 'IDR qualifications', 'value': 'Seller condition, live stock, bundle and warranty remain unverified.', 'context': ''},
        {'field': 'IDR Condition unresolved: Rp1.460.000', 'value': 'Exact hardware listing; selected variant unverified.', 'context': ''},
        {'field': 'Used IDR', 'value': 'Unknown; no condition-verified used offer.', 'context': ''},
    ]}
    used_cell, offer_cell = price_cells(qualifiers)
    assert 'Seller condition, live stock, bundle and warranty remain unverified.' in offer_cell, 'Price-free qualifications were discarded'
    assert 'Rp1.460.000' in offer_cell and 'selected variant unverified' in offer_cell, 'Price in field label was discarded'
    assert 'no condition-verified used offer' in used_cell and 'Rp' not in used_cell, 'Unknown used evidence was lost or given an amount'
    foreign = {'facts': [{'field': 'Retail USD', 'value': '$99 foreign ask', 'context': ''}]}
    assert '$99' not in ''.join(price_cells(foreign)), 'Foreign ask leaked into IDR columns'
    cases = {
        'expression': ['Built-in / external EXP', 'Control / FS01 assignments'],
        'io': ['Instrument / input requirements', 'MIDI / backup', 'Audio/control', 'Audio input', 'Audio inputs', 'Audio output', 'Audio outputs', 'Level conflict', 'Built-in instrument wireless', 'Analog levels / conversion', 'Conversion / analog levels', 'MIDI / clock restrictions', 'MIDI / external-control interface', 'Control / USB', 'Audio levels / impedances', 'Audio / electrical specifications', 'Audio noise specifications'],
        'sound': ['Vocal', 'Instrument/function', 'Bass capability', 'Bass capability / license condition', 'Bass / instrument scope', 'Bass / vocal scope', 'Instrument scope'],
        'processing': ['Delay / source wording', 'Delay / time limits', 'Model-total disagreement', 'Firmware-qualified model changes', 'Historical count conflict', 'Delay claim conflict'],
        'editor': ['Audio interface', 'USB / monitoring', 'USB / Windows driver', 'USB / macOS driver', 'USB / monitoring and cable', 'USB / MIDI', 'USB / mode selection', 'USB / conversion', 'USB / reprocessing', 'USB functions'],
        'power': ['Supply'],
        'display': ['Evidence and remaining uncertainty'],
        'live': ['Backing-track automation', 'Save / tuner / gate', 'Tuner / bypass'],
    }
    cases['processing'] += ['Delay / voice adjustment', 'Delay / reverb limits', 'Delay / DynaDelay behavior', 'EQ / source conflict', 'CAB / guitar names', 'Cabinet / parameter limits', 'AMP / source conflict']
    cases['sound'] += ['Pitch / tracking distinctions', 'Bass drive / source qualifications', 'Vocal / bass scope']
    cases['live'] += ['Tuner', 'Tuner / reference and output modes', 'Bypass / tuner', 'Tuner / calibration']
    cases['memory'] = ['Factory / reset scope', 'Factory / user settings reset']
    cases['power'] += ['Manual / revision conflicts']
    cases['controls'] = ['LEVEL / source conflict']
    for group, labels in cases.items():
        for label in labels:
            record = {'facts': [{'field': label, 'value': 'Retained qualified evidence', 'context': ''}]}
            assert 'Retained qualified evidence' in cell(record, group), (group, label)
    for label in ('Conversion', 'Conversion / sample rate', 'Conversion / internal format', 'Conversion / response', 'USB / conversion', 'Processing / conversion', 'Analog levels / conversion', 'Conversion / analog levels'):
        record = {'facts': [{'field': label, 'value': '24-bit converters, analog level limits', 'context': ''}]}
        assert '24-bit converters' not in cell(record, 'loading'), 'Analog conversion leaked into IR/capture column'
        assert any('24-bit converters' in cell(record, group) for group in ('processing', 'io', 'editor')), 'Audio conversion lost from technical columns'
    for label in ('Editor / sleep and import boundaries', 'Editor / importing patches'):
        record = {'facts': [{'field': label, 'value': 'Patch import restriction', 'context': ''}]}
        assert 'Patch import restriction' in cell(record, 'editor')
        assert 'Patch import restriction' not in cell(record, 'loading'), 'Editor patch import leaked into IR/capture column'
    for label in ('Editor / IR import', 'Editor / NAM conversion', 'Software / capture loading', 'Editor / synth / imports'):
        record = {'facts': [{'field': label, 'value': 'Tone model loading', 'context': ''}]}
        assert 'Tone model loading' in cell(record, 'loading'), label
    for label in ('Editor / Suite feature scope', 'Software / feature availability'):
        record = {'facts': [{'field': label, 'value': 'Application feature', 'context': ''}]}
        assert 'Application feature' in cell(record, 'editor'), label
        assert 'Application feature' not in cell(record, 'live'), 'Generic software feature leaked into stage column'
    for label in ('Features', 'Extra features', 'Other relevant features', 'Other important features', 'Editor / live controls'):
        record = {'facts': [{'field': label, 'value': 'Stage feature', 'context': ''}]}
        assert 'Stage feature' in cell(record, 'live'), label
    assert 'Retained qualified evidence' not in cell({'facts': [{'field': 'Manufacturer identity', 'value': 'Retained qualified evidence', 'context': ''}]}, 'processing')
    verify_field_coverage({'Brand::Model': {'facts': [
        {'field': 'USB / mode selection', 'value': 'Documented routing'},
        {'field': 'Manufacturer identity', 'value': 'Documented provenance'},
        {'field': 'IDR used', 'value': 'Rp1000 historical ask'},
    ]}})
    try:
        verify_field_coverage({'Brand::Model': {'facts': [{'field': 'Unclassified technical constraint', 'value': 'Important restriction'}]}})
    except AssertionError as exc:
        assert 'Brand::Model' in str(exc) and 'Unclassified technical constraint' in str(exc)
    else:
        raise AssertionError('Unmapped technical evidence was silently accepted')
    print('PASS: technical field labels reach their intended columns; manufacturer identity stays in the full record.')


def test_field_extraction():
    fixture = '### Routing\nRetained route.\n### Power\n9V requirement.\n\n```text\n# Example, not a section\n\nretained code\n```\n### Final'
    assert list(prose_paragraphs(fixture)) == [
        '### Routing', 'Retained route.', '### Power', '9V requirement.',
        '```text\n# Example, not a section\n\nretained code\n```', '### Final',
    ], 'Adjacent headings or fenced text lost their boundaries'
    assert list(prose_paragraphs('Intro.\n  ### Next\nBody.\n> ### Quoted')) == [
        'Intro.', '### Next', 'Body.\n> ### Quoted',
    ]
    assert list(prose_paragraphs('~~~\n### Fenced\n~~~\n### Real\nTail.')) == [
        '~~~\n### Fenced\n~~~', '### Real', 'Tail.',
    ]
    # Integration regression: excluded seller prose must not be certified by its generated label.
    payload = make_plan(persist=False)
    fm3_prose = [f for f in payload['records']['Fractal Audio::FM3 MKII Turbo']['facts']
                 if f['context'] == 'canonical model-specific prose']
    assert not any('### FM3 — firmware13' in f['value'] for f in fm3_prose), 'Adjacent heading leaked into comparison value'
    assert any(f['field'] == 'FM3 — firmware13 named additions and bass tracking'
               and 'original FM3 release-history PDF' in f['value'] for f in fm3_prose), 'Firmware13 prose retained under wrong heading'
    mpx_prose = payload['records']['Lexicon::MPX100']['facts']
    assert any(f['field'] == 'MPX100 — bank and routing reconciliation'
               and 'Dualvariations1–6 arestereoparallel' in f['value'] for f in mpx_prose), 'Adjacent routing heading hid technical evidence'
    g5n = payload['records']['Zoom::G5n']
    excluded = [f for f in g5n['facts'] if f['context'] == 'model-specific price prose' and 'Excluded pending variation check:' in f['value']]
    assert excluded, 'Regression source no longer exercises excluded variation evidence'
    assert all('qualified' not in f['field'].lower() for f in excluded), 'Excluded leads labelled qualified'
    previous_records = json.loads(json.dumps(payload['records']))
    for record in previous_records.values():
        for fact in record['facts']:
            if fact['context'] == 'model-specific price prose':
                fact['field'] = 'IDR qualified observations'
    previous_outputs = render(previous_records, json.loads((ROOT/'research-state.json').read_text()), write_preview=False)['outputs']
    for name, before in previous_outputs.items():
        expected = before.replace('**IDR qualified observations:**', '**IDR observations and qualifications:**')
        actual = payload['outputs'][name]
        if expected != actual:
            offset = next(i for i, (left, right) in enumerate(zip(expected, actual)) if left != right)
            raise AssertionError((name, expected[offset-100:offset+200], actual[offset-100:offset+200]))
    used, other = price_cells(g5n)
    assert 'Excluded pending variation check:' in other, 'Exclusion qualification lost from price table'
    assert '54869023932' not in used, 'Excluded variation promoted to used-price evidence'
    # Canonical rows must never disappear because a source column was added.
    for malformed in (
        '| Field | Finding |\n|---|---|\n| Power | 9V | Manufacturer |',
        '| Field | Finding | Evidence |\n|---|---|---|\n| Power | 9V |',
    ):
        try:
            list(tables(malformed, strict=True, source='BRAND.md#model'))
        except AssertionError as error:
            assert 'BRAND.md#model' in str(error) and 'row 3' in str(error)
        else:
            raise AssertionError('Malformed canonical evidence row was silently discarded')
    # A blank line ends a Markdown table; later pipe rows must not vanish silently.
    for malformed in (
        '| Field | Finding |\n|---|---|\n| Power | 9V |\n\n| Expression | Global volume unknown |',
        '| Field | Finding |\n| Power | 9V |',
        '| Expression | Global volume unknown |',
    ):
        try:
            list(tables(malformed, strict=True, source='BRAND.md#model'))
        except AssertionError as error:
            assert 'BRAND.md#model' in str(error) and 'orphan table row' in str(error)
        else:
            raise AssertionError('Orphan canonical evidence row was silently discarded')
    valid = '| Field | Finding | Evidence |\n|---|---|---|\n| Power | 9V | Manufacturer |'
    assert list(tables(valid, strict=True))[0][1] == [['Power', '9V', 'Manufacturer']]
    # Legacy archive parsing retains its previous permissive behavior.
    assert list(tables('| Field | Finding | Evidence |\n|---|---|---|\n| Power | 9V |'))[0][1] == []
    assert list(tables(malformed)) == []
    separated = valid + '\n\n### Other evidence\n\n' + valid
    assert len(list(tables(separated, strict=True))) == 2
    print('PASS: malformed and orphan canonical rows fail explicitly; valid separate tables and legacy parsing retain their behavior.')
    test_evidence_owners()
    fixture = {'consolidation_and_price_findings': [
        {'verification_kind':'complete-source-body-v1', 'destination':'BRAND.md#model', 'source':'effects/findings/original.md'},
        {'verification_kind':'complete-source-body-v1', 'destination':'BRAND.md#sibling', 'source':'effects/findings/sibling.md'},
        {'verification_kind':'complete-source-body-v1', 'destination':'BRAND.md#model', 'source':'effects/findings/missing.md'}]}
    assert manifest_findings(fixture, {'effects/findings/original.md':'', 'effects/findings/sibling.md':''}, 'BRAND.md#model') == {'effects/findings/original.md'}
    headers = ['Field', 'Finding', 'Evidence']
    row = ['Expression', 'External only', '[Manufacturer][manual]']
    value = field_value(headers, row)
    assert value == 'External only — Evidence: [Manufacturer][manual]'
    linked = relink(value, 'brand/HEADRUSH.md', {'manual': 'https://example.com/original-manual.pdf'})
    assert '[Manufacturer](https://example.com/original-manual.pdf)' in linked
    refs = {'ad8-m': 'https://example.com/ad8.pdf'}
    assert relink('Evidence [AD8-M].', 'brand/BOSS.md', refs) == 'Evidence [AD8-M](https://example.com/ad8.pdf).'
    assert relink('[Manual][]', 'brand/BOSS.md', {'manual': 'https://example.com/manual.pdf'}) == '[Manual](https://example.com/manual.pdf)'
    assert relink('[unknown] and [inline](https://example.com/page)', 'brand/BOSS.md', refs) == '[unknown] and [inline](https://example.com/page)'
    assert relink('![AD8-M](photo.png)', 'brand/BOSS.md', refs) == '![AD8-M](photo.png)'
    assert field_value(['Field', 'Finding'], row[:2]) == 'External only'
    assert field_value(headers, row[:2]+['']) == 'External only'
    print('PASS: separate source-column evidence survives extraction and reference resolution; two-column values stay unchanged.')


def test_readme_brand_counts():
    retained = {'separate_specialist_archives': {'source_before_move_sha256': {'old-path': 'retained-pin'}}}
    before_archive_metadata = json.dumps(retained, sort_keys=True)
    ensure_specialist_archive_metadata(retained, {})
    assert json.dumps(retained, sort_keys=True) == before_archive_metadata, 'Existing archive provenance must not require deleted input files'
    state = json.loads((ROOT/'research-state.json').read_text())
    text = (ROOT/'README.md').read_text()
    for status in ('incomplete', 'verified'):
        status_text = re.sub(r'Organization migration is (?:incomplete|verified)', 'Organization migration is '+status, text)
        status_rendered = readme_counts(status_text, state, state['comparison_membership'])
        assert 'Organization migration is '+status+':**' in status_rendered, 'Count refresh changed migration status'
    fixture = json.loads(json.dumps(state))
    fixture['inventory_by_brand']['Regression Brand'] = ['One', 'Two']
    fixture['inventory_by_brand']['Empty Brand'] = []
    fixture['root_brand_content']['REGRESSION.md'] = ['One', 'Two']
    fixture['active_model_count'] += 2
    fixture['canonical_root_model_count'] += 2
    text += '\n| [REGRESSION.md](REGRESSION.md) | One, Two |\nHistorical note: 39 brands at an earlier checkpoint.\n'
    rendered = readme_counts(text, fixture, state['comparison_membership'])
    expected = sum(bool(models) for models in fixture['inventory_by_brand'].values())
    assert f"**{fixture['active_model_count']} active model records · {expected} brands ·" in rendered, 'New brand leaves README headline stale'
    assert 'Historical note: 39 brands at an earlier checkpoint.' in rendered, 'Historical count was rewritten'
    assert readme_counts(rendered, fixture, state['comparison_membership']) == rendered, 'Count refresh is not idempotent'
    fixture['inventory_by_brand'].pop('Regression Brand')
    fixture['root_brand_content'].pop('REGRESSION.md')
    fixture['active_model_count'] -= 2
    fixture['canonical_root_model_count'] -= 2
    reverted = readme_counts(rendered, fixture, state['comparison_membership'])
    expected -= 1
    assert f"**{fixture['active_model_count']} active model records · {expected} brands ·" in reverted, 'Removed brand leaves README headline stale'
    print('PASS: README tracks brand additions/removals, ignores empty brands, preserves history and is idempotent.')


def test_validation_counts():
    state = json.loads((ROOT/'research-state.json').read_text())
    membership = json.loads(json.dumps(state['comparison_membership']))
    counts = validation_counts(state, membership)
    focused = set(membership['all-bass.md']) & set(BASS_FOCUSED)
    shared = set(membership['all-bass.md']) & set(BASS_SHARED)
    assert counts['bass_focused_models'] == len(focused), 'Focused bass validation count stale'
    assert counts['bass_shared_models'] == len(shared)
    assert counts['bass_view_models'] == len(focused) + len(shared)
    removed = sorted(focused)[0]
    membership['all-bass.md'].remove(removed)
    changed = validation_counts(state, membership)
    assert changed['bass_focused_models'] == counts['bass_focused_models'] - 1
    assert changed['bass_shared_models'] == counts['bass_shared_models']
    assert changed['bass_view_models'] == counts['bass_view_models'] - 1
    assert changed['guitar_view_models'] == counts['guitar_view_models']
    assert changed['vocal_view_models'] == counts['vocal_view_models']
    assert state['comparison_membership']['all-bass.md'] != membership['all-bass.md'], 'Fixture mutated source state'
    print('PASS: validation counts follow actual instrument membership, including focused bass removals.')


# Heading coverage is a research navigation aid, never technical certification.
RESEARCH_FIELDS = {
    'expression': r'expression|external control',
    'physical_controls': r'knobs|rotar|buttons|k/f/b|physical controls|control count|^controls$|^k\s*/\s*f\s*/\s*b$',
    'display': r'display|screen',
    'dimensions_mass': r'dimension|weight|mass|body',
    'processing_choices': r'processing|categor|simultaneous|concurrent|blocks|architecture|^choices$',
    'memory': r'memory|memories|preset storage|presets and user|^presets?$',
    'synth_instrument': r'synth|acoustic|instrument sim',
    'ports': r'i/o|ports|connections|audio/control|connectors|^inputs? / outputs?$|^instrument / loop$|^outputs / aux$|^(?:control / data|data / control)$',
    'power': r'power|battery|voltage',
    'ir_capture': r'ir /|ir import|ir loading|ir support|capture|nam|^ir$',
    'software': r'editor|software|apps|platform|configuration|^editing(?: /|$)|^applications$',
    'used_idr': r'used.*idr|idr.*used|used offer|used price',
    'new_retail_idr': r'new.*idr|idr.*new|retail|new price',
    'practice_live': r'looper|drum|rhythm|scenes|live|practice',
}

def research_field_status(facts, pattern):
    selected = [f for f in facts if re.search(pattern, f['field'], re.I)]
    if not selected:
        return 'no_heading_match', []
    # URLs can contain '?'; do not mistake a link query for an unknown value.
    plain = ' '.join(re.sub(r'\[([^]]+)\]\([^)]*\)', r'\1', f['value']) for f in selected)
    unresolved = re.search(r'unverified|unknown|unresolved|pending|not established|(?:^|\s)\?(?:\s|$|[.;])', plain, re.I)
    return ('recorded_with_uncertainty' if unresolved else 'recorded_needs_source_review'), selected

def research_field_report(records):
    result = {}
    totals = {field: defaultdict(int) for field in RESEARCH_FIELDS}
    for key, record in sorted(records.items()):
        fields = {}
        for field, pattern in RESEARCH_FIELDS.items():
            status, evidence = research_field_status(record['facts'], pattern)
            totals[field][status] += 1
            fields[field] = {'status': status, 'matching_headings': sorted({f['field'] for f in evidence})}
        result[key] = {'canonical': record['link'], 'fields': fields}
    return {'scope': 'Canonical comparison evidence heading audit; not specifications, source validation, exhaustive semantic extraction or a fully-verified model count.',
            'statuses': {'no_heading_match': 'Inspect the full canonical body before concluding a field or capability is absent.',
                         'recorded_with_uncertainty': 'At least one matching field retains explicit unresolved language; other facts may still be established.',
                         'recorded_needs_source_review': 'Text exists; no technical verification is inferred, including for an explicit No.'},
            'model_count': len(records), 'field_counts': {k: dict(v) for k,v in totals.items()}, 'models': result}

def test_research_field_report():
    status = lambda value: research_field_status([{'field':'Expression','value':value}], RESEARCH_FIELDS['expression'])[0]
    assert status('No built-in treadle; external unknown') == 'recorded_with_uncertainty'
    assert status('No') == 'recorded_needs_source_review'
    assert status('Unverified') == 'recorded_with_uncertainty'
    assert status('[Manual](https://example.test/manual?revision=2)') == 'recorded_needs_source_review'
    assert status('?') == 'recorded_with_uncertainty'
    assert research_field_status([], RESEARCH_FIELDS['expression'])[0] == 'no_heading_match'
    report = research_field_report({'Brand::Exact': {'link':'brand/BRAND.md#exact','facts':[{'field':'Expression','value':'No'}]}})
    assert report['model_count'] == 1
    assert all(sum(counts.values()) == 1 for counts in report['field_counts'].values())
    assert report['models']['Brand::Exact']['fields']['power']['status'] == 'no_heading_match'
    aliases = {
        'processing_choices': ['Architecture', 'Choices', 'Sound architecture'],
        'ports': ['Inputs / outputs', 'Instrument / loop', 'Outputs / aux', 'Control / data', 'Data / control'],
        'memory': ['Presets'],
        'software': ['Editing', 'Editing / mobile-versus-desktop versions', 'Applications'],
        'ir_capture': ['IR'],
        'physical_controls': ['Controls', 'K / F / B'],
    }
    for field, headings in aliases.items():
        for heading in headings:
            for value, expected in [('Documented', 'recorded_needs_source_review'),
                                    ('Unknown', 'recorded_with_uncertainty')]:
                actual, matched = research_field_status([{'field': heading, 'value': value}], RESEARCH_FIELDS[field])
                assert actual == expected and matched, (field, heading, actual)
    for field in aliases:
        assert research_field_status([{'field': 'Unrelated', 'value': 'Architecture; Presets; Inputs / outputs; Editing; IR; Controls'}], RESEARCH_FIELDS[field])[0] == 'no_heading_match'
    print('PASS: research heading audit preserves Unknown versus No, excludes URL queries, and never certifies a specification.')

def audit_research_fields():
    test_research_field_report()
    report = research_field_report(make_plan(persist=False)['records'])
    path = Path('/tmp/instrumentfx-research-field-audit.json')
    path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'model_count':report['model_count'],'field_counts':report['field_counts'],'report':str(path)},indent=2))

if __name__=='__main__':
    if sys.argv[1]=='research-field-audit':
        audit_research_fields()
    elif sys.argv[1]=='research-field-audit-test':
        test_research_field_report()
    elif sys.argv[1]=='test-counts':
        test_readme_brand_counts()
        test_validation_counts()
    elif sys.argv[1]=='test-extraction':
        test_field_extraction()
        test_note_scopes()
    elif sys.argv[1]=='test-fields':
        test_field_projection()
    elif sys.argv[1]=='test-selection':
        test_comparison_selection()
    elif sys.argv[1]=='plan':
        make_plan()
    elif sys.argv[1]=='apply':
        apply_plan()
    elif sys.argv[1]=='verify':
        verify_views()
    else:
        raise SystemExit('Only reviewed preview mode is currently implemented')
