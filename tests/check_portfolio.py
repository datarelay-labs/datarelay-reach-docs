from pathlib import Path
import json
from xml.etree import ElementTree as ET
root=Path(__file__).resolve().parents[1]
for lang,rel in [('en','index.mdx'),('ko','ko/index.mdx')]:
 s=(root/rel).read_text()
 for product in ('Link','Reach','Control','Grant'):
  assert 'DataRelay '+product in s,(rel,product)
  assert f'https://{product.lower()}.datarelay.run/' in s,(rel,product)
 path=root/f'images/portfolio/four-dimensions-{lang}.svg'
 ET.parse(path)
 assert all('DataRelay '+v in path.read_text() for v in ('Link','Reach','Control','Grant'))
 assert f'/images/portfolio/four-dimensions-{lang}.svg' in s
 assert all(action in s for action in ('Connect Systems','Access Applications','Direct Data','Authorize Actions'))
 assert ('Four Dimensions. One Vision.' if lang=='en' else '네 가지 차원, 하나의 비전.') in s
 assert ('Connect Across Boundaries. Keep Control.' if lang=='en' else '경계를 연결하고, 통제를 유지합니다.') in s
 assert 'Beyond Boundaries.' in s
 assert ('Development preview' if lang=='en' else '개발 프리뷰') in s
 assert ('Coming soon' if lang=='en' else '출시 준비 중') in s
 assert 'four-layers-' not in s
 svg=ET.parse(path).getroot()
 ns={'s':'http://www.w3.org/2000/svg'}
 assert svg.attrib['role']=='img' and svg.find('s:title',ns) is not None and svg.find('s:desc',ns) is not None
 assert all(label in path.read_text() for label in (('CONNECTIVITY','INTERACTION','INFORMATION','AUTHORITY') if lang=='en' else ('연결','상호작용','정보','의사결정')))
 assert s.count('<Card ')==s.count('</Card>')
 assert s.count('<CardGroup ')==s.count('</CardGroup>')
 assert 'prefers-reduced-motion' in path.read_text() and '<script' not in path.read_text()
for path in (root/'images/portfolio').glob('*.svg'): ET.parse(path)
cfg=json.loads((root/'docs.json').read_text())
assert [x.get('label') for x in cfg['navbar']['links'][:6]]==['DataRelay','Link','Reach','Control','Grant','Engineering']
print('PASS: bilingual four-dimension portfolio, product links, SVG and family navigation')
