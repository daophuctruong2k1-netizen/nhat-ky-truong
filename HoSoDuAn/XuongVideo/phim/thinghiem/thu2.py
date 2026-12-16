# -*- coding: utf-8 -*-
import thuvien as T, io
h = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:BVP;src:url('../fonts/BeVietnamPro-Black.ttf')}}
html,body{{margin:0}} #san{{width:1600px;height:900px;position:relative;background:#cfe8f5}}
</style></head><body><div id="san"><svg viewBox="0 0 1600 900" width="1600" height="900">
<rect width="1600" height="900" fill="#cfe8f5"/>
<rect y="620" width="1600" height="280" fill="#8b6246"/>
<rect y="560" width="1600" height="64" fill="#7fae5c"/>
{T.nong_dan(300, 620, 1.3, '#6b4a32', True, 'thuong', 16, 16, '#d9a878', True)}
{T.nong_dan(620, 620, 1.3, '#4a6b7c', True, 'cuoi', 30, 22)}
{T.nong_dan(940, 620, 1.3, '#7a5c3a', True, 'la', 46, 46)}
{T.nong_dan(1240, 620, 1.3, '#8c6a4a', False, 'cuoi', 20, 34)}
</svg></div></body></html>'''
io.open('thu2.html','w',encoding='utf-8').write(h)
