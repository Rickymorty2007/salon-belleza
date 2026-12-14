# Genera higueral-completa.html: un solo archivo con las fotos dentro (cada una una sola vez).
import base64,re,os,sys,json
os.chdir(sys.argv[1])
s=open('index.html').read()
head,rest=s.split('</head>',1)
body,js=rest.rsplit('<script>',1)
usadas=set()
def uso(m): usadas.add(m.group(1)); return m.group(0)
re.sub(r'(?<!/)img/([\w-]+\.(?:jpg|png|webp))',uso,s)  # (?<!/) ignora las URL absolutas de SEO
def uri(n):
    mime={'jpg':'image/jpeg','png':'image/png','webp':'image/webp'}[n.rsplit('.',1)[1]]
    return f"data:{mime};base64,"+base64.b64encode(open('img/'+n,'rb').read()).decode()
head=re.sub(r'<link rel="preload"[^>]*>\n?','',head)
head=re.sub(r'href="img/([\w-]+\.png)"',lambda m:f'href="{uri(m.group(1))}"',head)
# CSS url(img/x) -> variable
head=re.sub(r'url\(img/([\w-]+)\.(jpg|png|webp)\)',lambda m:f'var(--img-{m.group(1)})',head)
body=re.sub(r'src="img/([\w-]+\.(?:jpg|png|webp))"',r'data-img="\1"',body)
js=re.sub(r'img/([\w-]+\.(?:jpg|png|webp))',lambda m:f"'+IMG[\"{m.group(1)}\"]+'",js)
mapa='const IMG='+json.dumps({n:uri(n) for n in sorted(usadas)})+';\n'
mapa+="document.querySelectorAll('[data-img]').forEach(e=>e.src=IMG[e.dataset.img]);\n"
mapa+="for(const n in IMG) document.documentElement.style.setProperty('--img-'+n.replace(/\\.\\w+$/,''),`url(${IMG[n]})`);\n"
out=head+'</head>'+body+'<script>\n'+mapa+js
open('higueral-completa.html','w').write(out)
print(len(usadas),'imágenes,',round(os.path.getsize('higueral-completa.html')/1e6,2),'MB')
