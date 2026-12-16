import json, pathlib, re, xml.etree.ElementTree as ET
root=pathlib.Path(__file__).resolve().parents[1]
cfg=json.loads((root/'docs.json').read_text())
langs=cfg['navigation']['languages']
assert [x['language'] for x in langs]==['en','ko']
pages=[[p for g in l['groups'] for p in g['pages']] for l in langs]
assert pages[1]==['ko/'+p for p in pages[0]]
assert len(pages[0])==9
expected=set(sum(pages,[]))
assert len(expected)==18
for p in expected:
    s=(root/(p+'.mdx')).read_text()
    assert s.startswith('---\n') and '\ntitle:' in s and '\ndescription:' in s, p
    assert s.count('---\n')>=2, p
    for link in re.findall(r'href="(/[^"]+)"|\]\((/[^)]+)\)',s):
        assert next(x for x in link if x).lstrip('/') in expected, (p,link)
    assert s.count('```')%2==0,p
    assert s.count('<Card ')==s.count('</Card>'),p
    assert s.count('<CardGroup ')==s.count('</CardGroup>'),p
    assert s.count('<Warning>')==s.count('</Warning>'),p
    assert s.count('DataRelay Source Available License 2.0')==1,p
    assert ('아직 효력 없음' if p.startswith('ko/') else 'not yet effective') in s,p
    assert ('/ko/reference/license)' if p.startswith('ko/') else '/reference/license)') in s,p
assert {str(p.relative_to(root))[:-4] for p in root.rglob('*.mdx')}==expected
for p in [cfg['logo']['light'],cfg['logo']['dark'],cfg['favicon']]:
    ET.parse(root/p.lstrip('/'))
assert cfg['name']=='DataRelay Reach'
assert cfg['seo']['metatags']['canonical']=='https://reach.datarelay.run'
print('PASS: 18 bilingual pages, navigation parity, local links, MDX structure and SVG assets')
