"""Ghép src/ và assets/ thành một file index.html tự chứa. Chạy: python3 build.py"""
import base64,json,re,pathlib
R=pathlib.Path(__file__).parent;s=lambda n:(R/'src'/n).read_text()
def uri(f):
    p=R/'assets'/f;m={'webp':'image/webp','svg':'image/svg+xml','woff2':'font/woff2','jpg':'image/jpeg'}[p.suffix[1:]]
    return f'data:{m};base64,'+base64.b64encode(p.read_bytes()).decode()
fonts=''.join(f"@font-face{{font-family:'Be Vietnam Pro';font-weight:{w};font-display:swap;src:url({uri(f'bvp-{x}-{w}.woff2')}) format('woff2');unicode-range:{r}}}" for w in(400,500,600,700) for x,r in(('vietnamese','U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB'),('latin','U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD')))
tok=s('tokens.css');L,D=[dict(re.findall(r'(--[\w-]+): ([^;]+);',b)) for b in tok.split('.dark{')]
def lum(h):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)];c=[x/12.92 if x<=.03928 else((x+.055)/1.055)**2.4 for x in c];return .2126*c[0]+.7152*c[1]+.0722*c[2]
cr=1.05/(lum(L['--brand-primary'])+.05)
use=[('bg/page-solid','Nền trang dự phòng'),('surface/header','Header, footer'),('surface/hero-1','Hero trang chủ'),('surface/hero-2','Khối nhà trường'),('surface/card','Thẻ nội dung'),('surface/nested','Khối lồng, dòng lộ trình'),('surface/raised','Popup, toast'),('surface/hover','Trạng thái hover'),('surface/selected','Dòng lộ trình khi hover'),('surface/input','Ô tìm kiếm, chọn'),('border/input','Viền ô nhập'),('tab/active-bg','Tab đang chọn'),('text/heading','Tiêu đề'),('text/body','Nội dung'),('text/muted','Thông tin phụ'),('text/eyebrow-gold','Dòng trên tiêu đề hero'),('brand/primary','Nút chính'),('brand/blue-light','Dòng nhấn trong hero'),('chip/bg','Chip danh mục'),('progress/fill','Tiến độ')]
rows=''.join(f'<tr><td><code>{n}</code></td><td><code>--{n.replace("/","-")}</code></td>'+''.join(f'<td style="white-space:nowrap"><span class="sw" style="background:{m["--"+n.replace("/","-")]}"></span>{m["--"+n.replace("/","-")]}</td>' for m in(L,D))+f'<td>{u}</td></tr>' for n,u in use)
ck='<svg class="i s" style="color:var(--icon-muted);margin-top:4px" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 18L15 12L9 6"/></svg>'
resp=(R/'src/resp.txt').read_text().strip() if (R/'src/resp.txt').exists() else 'Chưa kiểm'
img=lambda f:uri(f) if (R/'assets'/f).exists() else ''
dos=s('dossier.html').replace('/*TOKROWS*/',rows).replace('/*IC*/',ck).replace('/*CR*/',f'{cr:.2f}'.replace('.',',')).replace('/*RESP*/',resp).replace('/*LOGO_L*/',img('logo-nls-light.svg')).replace('/*LOGO_D*/',img('logo-nls-dark.svg')).replace('/*ASIS_HOME*/',img('as-is-home.jpg')).replace('/*TOBE_HOME*/',img('to-be-home.jpg'))
A={k:uri(f) for k,f in dict(n4='n4.webp',n5='n5.webp',n7='n7.webp',n9='n9.webp',cf='cf.webp',logo='logo-nls-light.svg',logod='logo-nls-dark.svg',cert='cert.webp',certn5='cert-n5.webp',certn7='cert-n7.webp',certn9='cert-n9.webp',herod='hero-d.webp',herom='hero-m.webp',vi='vi.svg',ail='ai-l.svg',aid='ai-d.svg').items()}
js=lambda o:json.dumps(o,ensure_ascii=False).replace('</','<\\/')
h=s('index.src.html')
for k,v in {'/*ICON*/':uri('logo-nls-light.svg'),'/*FONTS*/':fonts,'/*TOKENS*/':tok,'/*CSS*/':s('app.css'),'/*DOSSIER*/':dos,'/*COURSES*/':js(json.loads(s('courses.json'))),'/*ASSETS*/':js(A),'/*IG*/':(R/'assets/instagram.path').read_text().strip(),'/*JS*/':s('app.js').replace('/*SHOP*/',s('shop.js')).replace('/*ADMIN*/',s('admin.js'))}.items():h=h.replace(k,v)
(R/'noi-bo.html').write_text(h)  # bản đầy đủ, có hồ sơ thiết kế
# index.html là bản công khai: bỏ hồ sơ thiết kế
pub,a=re.subn(r'<template id="dossier">.*?</template>\n?','',h,flags=re.S);pub,b=re.subn(r'<option value="dossier">[^<]*</option>','',pub);pub,c=re.subn(r'<optgroup label="[^"]*"></optgroup>','',pub);pub,d=re.subn(r'<a href="#dossier">[^<]*</a>','',pub);assert a==b==d==1
(R/'index.html').write_text(pub);print(len(h)//1024,'KB, tương phản nút',round(cr,2))
