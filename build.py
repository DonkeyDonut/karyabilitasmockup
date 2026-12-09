WA = 'https://wa.me/6285161367779'
CAT = 'https://linkatalog.id/karyabilitassnack'
MAIL = 'mailto:infokaryabilitas@gmail.com'

def svg(path, size=22, color='currentColor', sw=2):
    return f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'
ARROW = svg('<path d="M5 12h14M13 6l6 6-6 6"/>', 18, sw=2.4)
EXT = svg('<path d="M7 17L17 7M9 7h8v8"/>', 16, sw=2.4)
BAG = '<path d="M5 8h14l-1.2 11a2 2 0 01-2 1.8H8.2a2 2 0 01-2-1.8z"/><path d="M9 8V6a3 3 0 016 0v2"/>'
CASE = '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 012-2h2a2 2 0 012 2v2M3 13h18"/>'
HANDS = '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.4"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M15 14.5c3 0 6 1.8 6 5.5"/>'
WAI = svg('<path d="M4 20l1.3-3.9A8 8 0 1112 20a8 8 0 01-3.9-1z"/>', 24)

NAV = [('Home', 'index.html'), ('About', 'index.html#about'), ('Create', 'create.html'), ('Work', 'work.html'), ('Collaborate', 'collaborate.html'), ('Contact', '#contact')]

def page(fname, title, desc, active, body):
    links = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if n == active else ""}>{n}</a>' for n, h in NAV)
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
<div class="wrap">
<a class="logo" href="index.html" aria-label="Karyabilitas home"><span class="mark">{svg('<circle cx="12" cy="5" r="2.2"/><path d="M5 10c3 1.6 11 1.6 14 0"/><path d="M12 11v4l-4 6"/><path d="M12 15l4 6"/>', 22, '#fff', 2.2)}<b></b></span>Karyabilitas</a>
<nav class="nav" id="site-nav" aria-label="Main">{links}</nav>
<a class="btn btn-blue btn-sm header-cta" href="work.html">Explore Opportunities</a>
<button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="site-nav">{svg('<path d="M4 7h16M4 12h16M4 17h10"/>', 22, '#fff', 2.2)}</button>
</div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer" id="contact">
<div class="wrap cols">
<div><a class="logo" href="index.html" style="color:#fff">Karyabilitas</a><p style="color:#D8DEF5;margin-top:12px;line-height:1.6">One Platform. Three Ways to Unlock Talent.</p>
<div class="socials">
<a href="#" aria-label="Karyabilitas on Instagram">{svg('<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/>', 20, '#fff')}</a>
<a href="#" aria-label="Karyabilitas on YouTube">{svg('<rect x="2" y="5" width="20" height="14" rx="4"/><path d="M10 9l5 3-5 3z" fill="#fff"/>', 20, '#fff')}</a>
<a href="#" aria-label="Karyabilitas on LinkedIn">{svg('<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 014 0v4M12 10v7"/>', 20, '#fff')}</a>
<a href="#" aria-label="Karyabilitas on TikTok">{svg('<path d="M14 3v11.5a3.5 3.5 0 11-3.5-3.5"/><path d="M14 3c.5 2.8 2.4 4.5 5 4.8"/>', 20, '#fff')}</a>
</div></div>
<div><h4>Create</h4><a href="create.html">Snack Loverz</a><a href="create.html">Kriya Loverz</a></div>
<div><h4>Work &amp; Collaborate</h4><a href="work.html">Job opportunities</a><a href="collaborate.html">Business solutions</a></div>
<div><h4>Contact</h4><a href="{MAIL}">infokaryabilitas@gmail.com</a><a href="{WA}">WhatsApp: 0851-6136-7779</a></div>
</div>
<div class="wrap copy">Karyabilitas@2026</div>
</footer>
<a class="wa-float" href="{WA}" aria-label="Chat with Karyabilitas on WhatsApp">{WAI}<span>Chat with us</span></a>
<script src="script.js"></script>
</body>
</html>
'''
    open(fname, 'w').write(html)

def prod(img, alt, brand, bclass, name, desc, href=None):
    btn = f'<a class="btn btn-blue btn-sm" href="{href}" target="_blank" rel="noopener">Explore Catalogue {EXT}</a>' if href else f'<span class="soon">Catalogue coming soon</span><a class="btn btn-soft btn-sm" href="{WA}">Ask on WhatsApp</a>'
    return f'''<article class="card prod" style="position:relative"><img src="assets/{img}.jpg" alt="{alt}" loading="lazy"><span class="chip {bclass} tag">{brand}</span><div class="card-body"><h3>{name}</h3><p class="desc grow">{desc}</p>{btn}</div></article>'''

# ---------------- HOME ----------------
def plink(cls, n, k, t, icon, href, ic_color):
    return f'<a class="path-link {cls}" href="{href}"><span class="ic">{svg(icon, 24, ic_color)}</span><span><small>{n} · {k}</small><strong>{t}</strong></span><span class="arr">{ARROW}</span></a>'
def pcard(n, k, kc, title, line, img, alt, bbg, bfg, cta, href, btn):
    return f'''<article class="card pcard"><img src="assets/{img}.jpg" alt="{alt}" loading="lazy"><span class="num-badge" style="background:{bbg};color:{bfg}">{n}</span><div class="card-body"><span class="k" style="color:{kc}">{k}</span><h3 style="font-size:26px;font-weight:800">{title}</h3><p class="lead grow" style="font-size:16px">{line}</p><a class="btn {btn} btn-sm" style="align-self:flex-start" href="{href}">{cta} {ARROW}</a></div></article>'''
def lane(n, k, bg, fg, icon, who, items, cta, href, btn):
    lis = ''.join(f'<li>{i}</li>' for i in items)
    return f'''<article class="card"><div class="lane-head" style="background:{bg};color:{fg}"><span class="ic">{svg(icon, 26, fg)}</span><span><small>PATHWAY {n}</small><strong>{k}</strong></span></div><div class="card-body"><span class="lbl">WHO IT'S FOR</span><p style="font-size:18px;font-weight:700">{who}</p><span class="lbl" style="margin-top:6px">WHAT YOU'LL FIND</span><ul class="ticks grow">{lis}</ul><a class="btn {btn}" href="{href}" style="margin-top:8px">{cta} {ARROW}</a></div></article>'''
def ctac(img, alt, who, h, line, cta, href, bg, fg, sub, btn):
    return f'''<article class="cta-card" style="background:{bg};color:{fg}"><img src="assets/{img}.jpg" alt="{alt}" loading="lazy"><div class="card-body"><span class="k" style="opacity:.85">{who}</span><h3>{h}</h3><p class="grow" style="color:{sub};font-size:16px;line-height:1.5">{line}</p><a class="btn {btn}" href="{href}">{cta} {ARROW}</a></div></article>'''

home = f'''
<section class="hero" aria-labelledby="hero-title">
<img src="assets/work_meeting.jpg" alt="">
<div class="tint"></div>
<div class="wrap">
<div class="hero-text">
<span class="pill">One Platform. Three Ways to Unlock Talent.</span>
<h1 id="hero-title">Different Talents.<br><span>Limitless</span> Opportunities.</h1>
<p>Discover products, explore careers, and connect with talented individuals through Karyabilitas.</p>
<div class="btn-row"><a class="btn btn-gold" href="work.html">Explore Opportunities {ARROW}</a><a class="btn btn-ghost" href="create.html">Discover Our Products</a></div>
</div>
<div class="collage">
<img src="assets/baking.jpg" alt="Participants shaping bread dough at the Karyabilitas baking class at Raffles Hotel">
<img src="assets/partnership.jpg" alt="Karyabilitas team members at a partnership event">
<img src="assets/work_office.jpg" alt="Professionals with disabilities working together at office desks">
</div>
</div>
</section>
<section class="paths-strip" aria-label="Choose your pathway"><div class="wrap"><div class="box">
{plink('p1','01','CREATE','Shop products',BAG,'create.html','#111733')}
{plink('p2','02','WORK','Find jobs &amp; projects',CASE,'work.html','#fff')}
{plink('p3','03','COLLABORATE','Hire &amp; partner',HANDS,'collaborate.html','#fff')}
</div></div></section>

<section class="section" aria-labelledby="paths-title"><div class="wrap">
<div class="head-row"><div class="stack"><span class="eyebrow">Three ways to join in</span><h2 class="h2" id="paths-title">One Platform. Three Ways to Unlock Talent.</h2><p class="lead">Start anywhere — each path stands on its own.</p></div></div>
<div class="grid3 paths-line">
{pcard('01','CREATE','#7A4F00','Products with purpose','Snacks and handmade crafts by talented makers.','snack_banner','Snack Loverz range of snacks','#F4B740','#111733','Shop products','create.html','btn-gold')}
{pcard('02','WORK','#2443C4','Jobs &amp; projects','Full-time roles and project-based work for talents with disabilities.','work_office','People with disabilities working at office desks','#2443C4','#fff','Find work','work.html','btn-blue')}
{pcard('03','COLLABORATE','#4B536E','Inclusive teams','Recruitment, outsourcing and internships for companies.','pairup','Pair Up at Work program at Raffles Hotel','#14236E','#fff','Partner with us','collaborate.html','btn-navy')}
</div></div></section>

<section class="section" style="padding-top:0" aria-labelledby="feat-title"><div class="wrap">
<div class="head-row"><div class="stack"><span class="eyebrow">Featured from Create</span><h2 class="h2" id="feat-title">Made by our talents</h2></div><a class="btn btn-line btn-sm" href="create.html">See all products {ARROW}</a></div>
<div class="prod-grid four">
{prod('p_stikbawang','Snack Loverz Stik Bawang pack','Snack Loverz','c-gold','Stik Bawang','Crispy onion sticks.',CAT)}
{prod('p_cookies','Jar of golden cookies','Snack Loverz','c-gold','Cookie Jars','Sweet bites to share.',CAT)}
{prod('p_batik','Batik fabrics on display stands','Kriya Loverz','c-purple','Batik Fabric','Bold batik patterns.')}
{prod('p_amigurumi','Crochet Santa, heart flower and cupcakes','Kriya Loverz','c-purple','Amigurumi','Handmade crochet figures.')}
</div></div></section>

<section class="section" id="about" style="background:#fff" aria-labelledby="about-title"><div class="wrap">
<div class="head-row center" style="justify-content:center;text-align:center"><div class="stack center"><span class="eyebrow">How Karyabilitas works</span><h2 class="h2" id="about-title">Three independent paths, one purpose</h2><p class="lead">A place for special talents to create, work and be recognized. Start with whichever path fits you.</p></div></div>
<div class="grid3">
{lane('01','Create','#F4B740','#111733',BAG,'Shoppers &amp; gift buyers',['Snack Loverz food &amp; snacks','Kriya Loverz batik, bags &amp; crafts','Order via catalogue or WhatsApp'],'Discover Products','create.html','btn-gold')}
{lane('02','Work','#2443C4','#FFFFFF',CASE,'Job seekers with disabilities',['Full-time job vacancies','Project-based work','Disability internships'],'Explore Opportunities','work.html','btn-blue')}
{lane('03','Collaborate','#14236E','#FFFFFF',HANDS,'Companies, HR &amp; organizations',['Disability recruitment','Disability outsourcing','Internship &amp; partnership programs'],'Build an Inclusive Workforce','collaborate.html','btn-navy')}
</div>
<div class="foundation"><span>All powered by talented people with disabilities</span><span class="values"><span>Valuable</span><span>Professionalism</span><span>Synergy</span></span></div>
</div></section>

<section class="section" aria-labelledby="start-title"><div class="wrap">
<div class="head-row" style="justify-content:center;text-align:center"><div class="stack center"><span class="eyebrow">Your next step</span><h2 class="h2" id="start-title">Where would you like to start?</h2></div></div>
<div class="grid3">
{ctac('kriya_banner2','Kriya Loverz handmade products','FOR SHOPPERS','Discover Products.','Snacks and crafts made with talent.','Discover Products','create.html','#FFF1D6','#111733','#5C4A20','btn-gold')}
{ctac('work_office','People with disabilities working at office desks','FOR JOB SEEKERS','Explore Opportunities.','Jobs and projects that fit your talent.','Explore Opportunities','work.html','#2443C4','#FFFFFF','#E3E8FA','btn-white')}
{ctac('pairup','Pair Up at Work program','FOR BUSINESSES','Build an Inclusive Workforce.','Recruit, outsource or host interns.','Build an Inclusive Workforce','collaborate.html','#14236E','#FFFFFF','#D8DEF5','btn-gold')}
</div>
<div class="band" style="margin-top:56px"><div><h2 class="h2" style="color:#fff">Be Part of an Inclusive Future.</h2><p>Shop, work or partner — every path starts here.</p></div><a class="btn btn-gold" href="#about">Explore Karyabilitas {ARROW}</a></div>
</div></section>
'''
page('index.html', 'Karyabilitas — Different Talents. Limitless Opportunities.', 'Karyabilitas connects products, careers and inclusive hiring for people with disabilities.', 'Home', home)

# ---------------- CREATE ----------------
create = f'''
<section class="page-head"><div class="wrap">
<div style="display:flex;flex-direction:column;gap:10px"><p class="crumb"><a href="index.html">Home</a> / <b>Create</b></p><h1>Discover Products <span style="color:var(--blue)">with Purpose.</span></h1><p class="lead">Snacks and handmade crafts by talented people with disabilities.</p></div>
<div class="tabs" role="group" aria-label="Filter by category" data-filter-group><button type="button" data-filter="all" aria-pressed="true">All</button><button type="button" data-filter="snack" aria-pressed="false">Food &amp; Snacks</button><button type="button" data-filter="craft" aria-pressed="false">Handmade &amp; Crafts</button></div>
</div></section>
<section class="section" style="padding-top:36px"><div class="wrap">
<div class="brand-row" data-cat="snack">
<article class="card brand-tile"><img src="assets/snack_banner.jpg" alt="Snack Loverz range"><div class="card-body"><h2>Snack Loverz</h2><p class="desc grow" style="color:var(--muted)">Savoury and sweet snacks.</p><a class="btn btn-blue btn-sm" href="snack-loverz.html">View brand {ARROW}</a></div></article>
<div class="prod-grid">
{prod('p_stikbawang','Snack Loverz Stik Bawang pack','Food &amp; Snacks','c-gold','Stik Bawang','Crispy onion sticks.',CAT)}
{prod('p_stringcheese','Snack Loverz String Cheese pack','Food &amp; Snacks','c-gold','String Cheese','Crunchy cheese sticks.',CAT)}
{prod('p_cookies','Jar of golden cookies','Food &amp; Snacks','c-gold','Cookie Jars','Sweet bites in a jar.',CAT)}
{prod('p_brownies','Chocolate brownie slices','Food &amp; Snacks','c-gold','Brownies','Rich chocolate brownies.',CAT)}
</div></div>
<div class="brand-row" data-cat="craft">
<article class="card brand-tile"><img src="assets/kriya_banner.jpg" alt="Kriya Loverz handmade products"><div class="card-body"><h2>Kriya Loverz</h2><p class="desc grow" style="color:var(--muted)">Batik, bags and crochet.</p><span class="soon">Catalogue link coming soon</span></div></article>
<div class="prod-grid">
{prod('p_batik','Batik fabrics on display stands','Handmade','c-purple','Batik Fabric','Bold batik patterns.')}
{prod('p_amigurumi','Crochet Santa, heart flower and cupcakes','Handmade','c-purple','Amigurumi','Crochet figures.')}
{prod('p_coasters','Colourful round crochet coasters','Handmade','c-purple','Crochet Coasters','Colourful, made by hand.')}
{prod('p_baskets','Brown crochet rope baskets','Handmade','c-purple','Crochet Baskets','For gifts and storage.')}
{prod('p_pouches','Printed pouches','Handmade','c-purple','Pouches','Printed everyday pouches.')}
{prod('p_clutch','Clutches with flower and leaf designs','Handmade','c-purple','Clutches','Unique handmade details.')}
</div></div>
<div class="band" style="margin-top:32px"><div><h2 class="h2" style="color:#fff">Every purchase opens a door.</h2><p>Each product is made by talented friends with disabilities.</p></div><a class="btn btn-gold" href="{WA}">Order on WhatsApp</a></div>
</div></section>
'''
page('create.html', 'Create — Karyabilitas Products', 'Snack Loverz and Kriya Loverz products made by talented people with disabilities.', 'Create', create)

# ---------------- SNACK LOVERZ ----------------
thumbs = [('snack_banner', 'Snack Loverz range: onion sticks, string cheese, cookie jars and brownies'), ('p_jars', 'Jars of cookies and snacks'), ('retail', 'Karyabilitas snacks on a retail store shelf'), ('diversity', 'Snack Loverz jars on a table at a diversity program')]
tb = ''.join(f'<button type="button" data-src="assets/{f}.jpg" data-alt="{a}" aria-label="Show photo: {a}" aria-pressed="{"true" if i == 0 else "false"}"><img src="assets/{f}.jpg" alt=""></button>' for i, (f, a) in enumerate(thumbs))
detail = f'''
<section class="section" style="padding-top:28px"><div class="wrap">
<p class="crumb" style="margin-bottom:20px"><a href="index.html">Home</a> / <a href="create.html">Create</a> / Food &amp; Snacks / <b>Snack Loverz</b></p>
<div class="detail">
<div><img class="gallery-main" src="assets/snack_banner.jpg" alt="{thumbs[0][1]}"><div class="thumbs" role="group" aria-label="Product photos">{tb}</div>
<div class="trust"><span>In retail souvenir stores</span><span>Seen at bazaars &amp; events</span><span>Made by talents with disabilities</span></div></div>
<div style="display:flex;flex-direction:column;gap:18px">
<div style="display:flex;gap:8px"><span class="chip c-solid">Food &amp; Snacks</span><span class="chip c-blue">by Karyabilitas</span></div>
<h1 style="font-size:clamp(38px,5vw,56px);font-weight:800;line-height:1">Snack Loverz</h1>
<p class="lead">Crunchy savoury sticks and sweet treats, packed in jars and pouches.</p>
<div><p class="lbl" style="margin-bottom:10px">IN THE RANGE</p><div class="range"><span>Stik Bawang</span><span>String Cheese</span><span>Cookies</span><span>Brownies</span><span>Peyek Kacang</span></div></div>
<div class="story"><img src="assets/baking.jpg" alt="Baking class participants preparing dough"><div><small>BRAND STORY</small><p>Part of Karyabilitas' food line. Every order helps our talents grow their skills and reach more people.</p></div></div>
<a class="btn btn-blue" style="min-height:58px;font-size:17px" href="{CAT}" target="_blank" rel="noopener">Explore Catalogue {EXT}</a>
<a class="btn btn-wa" style="min-height:54px" href="{WA}">Order on WhatsApp</a>
<p style="font-size:14px;color:var(--muted);text-align:center">Full range, sizes and prices in the catalogue.</p>
</div></div></div></section>
<section class="section" style="padding-top:0"><div class="wrap">
<h2 class="h2" style="margin-bottom:24px">Spotted in real life</h2>
<div class="figs">
<figure><img src="assets/retail.jpg" alt="Karyabilitas snacks on a retail store shelf" loading="lazy"><figcaption>On retail store shelves</figcaption></figure>
<figure><img src="assets/diversity.jpg" alt="Snack Loverz products on a table at a diversity program" loading="lazy"><figcaption>At a Diversity Program</figcaption></figure>
<figure><img src="assets/weekend.jpg" alt="Karyabilitas cart at a weekend market" loading="lazy"><figcaption>At the Weekend Market</figcaption></figure>
</div></div></section>
'''
page('snack-loverz.html', 'Snack Loverz — Karyabilitas', 'Snack Loverz snacks by Karyabilitas: explore the catalogue or order on WhatsApp.', 'Create', detail)

# ---------------- WORK ----------------
def job(company, loc, locv, dis, disv, duties, subject):
    lis = ''.join(f'<li>{d}</li>' for d in duties)
    m = f'{MAIL}?subject=' + subject.replace(' ', '%20').replace('(', '%28').replace(')', '%29').replace(',', '%2C')
    return f'''<article class="job" data-loc="{locv}" data-dis="{disv}"><div><div style="display:flex;flex-wrap:wrap;gap:8px"><span class="chip c-gold">Disability Internship</span><span class="chip c-blue">{company}</span></div>
<h3>Admin Customer Relation (ACR)</h3>
<div class="meta"><span><b>Location:</b> {loc}</span><span><b>Education:</b> Min. vocational (SMK) or high school</span><span><b>Open to:</b> {dis}</span></div>
<ul>{lis}</ul></div>
<div class="act"><a class="btn btn-blue" href="{m}">Send CV</a><span>CV only — no certificates needed.</span><a class="btn btn-line btn-sm" href="https://wa.me/?text=Job%20for%20talents%20with%20disabilities%20via%20Karyabilitas">Share with a friend</a></div></article>'''
work = f'''
<section class="dark-hero"><img src="assets/team_cheer.jpg" alt=""><div class="tint"></div><div class="wrap" style="padding-bottom:110px"><div class="txt">
<span class="eyebrow" style="color:var(--gold)">Pathway 02 · Work</span>
<h1>Find Work That Fits Your Talent.</h1>
<p>Full-time roles, project-based work and internships for talents with disabilities. No account needed — just send your CV.</p></div></div></section>
<section><div class="wrap">
<div class="filters" aria-label="Filter jobs">
<label>Location<select id="f-loc"><option value="all">All locations</option><option value="Jakarta">Jakarta</option><option value="South Jakarta">South Jakarta</option></select></label>
<label>Disability type<select id="f-dis"><option value="all">All types</option><option value="physical">Physical disability</option><option value="lowvision">Low vision</option></select></label>
<p id="job-count" aria-live="polite" style="flex:1 1 160px;align-self:center;color:var(--muted)">2 open roles</p>
</div></div></section>
<section class="section" style="padding-top:40px"><div class="wrap">
<h2 class="h2" style="margin-bottom:20px">Open roles</h2>
{job('Outsourcing company', 'Jakarta', 'Jakarta', 'Physical disability; low vision (can see objects at a distance)', 'physical lowvision', ['Answer customer questions in a friendly way', 'Explain products to customers'], 'CV - ACR Internship (Outsourcing, Jakarta)')}
{job('Financial services company', 'South Jakarta', 'South Jakarta', 'Physical disability', 'physical', ['Answer customer questions in a friendly way', 'Check social media and reply to customers', 'Comfortable using Excel'], 'CV - ACR Internship (Financial services, South Jakarta)')}
<p id="no-jobs" hidden style="padding:28px;border-radius:22px;background:#fff;border:1px dashed #B9C2DC;text-align:center;color:var(--muted)">No roles match these filters yet. Try another filter, or send your CV anyway.</p>
<div class="band" style="margin-top:40px;background:var(--navy)"><div><h2 class="h2" style="color:#fff">Hiring?</h2><p>List your role and meet talented candidates.</p></div><a class="btn btn-gold" href="collaborate.html">For companies {ARROW}</a></div>
</div></section>
'''
page('work.html', 'Work — Karyabilitas Job Opportunities', 'Job vacancies and internships for talents with disabilities.', 'Work', work)

# ---------------- COLLABORATE ----------------
def svc(img, alt, title, line, items):
    lis = ''.join(f'<li>{i}</li>' for i in items)
    return f'<article class="card svc"><img src="assets/{img}.jpg" alt="{alt}" loading="lazy"><div class="card-body"><h3>{title}</h3><p class="lead" style="font-size:16px">{line}</p><ul class="ticks">{lis}</ul></div></article>'
collab = f'''
<section class="dark-hero"><img src="assets/work_wheelchair.jpg" alt=""><div class="tint" style="background:rgba(20,35,110,.93)"></div><div class="wrap"><div class="txt">
<span class="eyebrow" style="color:var(--gold)">Pathway 03 · Collaborate</span>
<h1>Build an Inclusive Workforce.</h1>
<p>We help you find, place and support talented people with disabilities — matched to what your team needs.</p>
<div class="btn-row"><a class="btn btn-gold" href="{MAIL}?subject=Partnership%20inquiry">Discuss a Partnership</a><a class="btn btn-ghost" href="#services">See our services</a></div></div>
<aside class="law" aria-label="Regulation"><b style="font-size:14px;color:var(--blue);letter-spacing:.1em">LAW NO. 8 OF 2016</b><div class="nums"><div style="background:var(--light)"><b style="color:var(--blue)">1%</b><span style="font-size:14px;color:var(--muted)">of employees at private companies</span></div><div style="background:#FFF1D6"><b style="color:#7A4F00">2%</b><span style="font-size:14px;color:var(--muted)">of employees at state-owned companies (BUMN)</span></div></div><p style="font-size:15px;color:var(--muted);line-height:1.55">The law asks companies to employ people with disabilities. We bridge that rule and right-fit hiring.</p></aside>
</div></section>
<section class="section" id="services"><div class="wrap">
<div class="head-row"><div class="stack"><span class="eyebrow">Our services</span><h2 class="h2">Three ways to work with us</h2></div></div>
<div class="grid3">
{svc('interview','A candidate in a job interview','Disability Recruitment','We search, screen and recommend candidates until you find the right fit.',['Candidates matched to your needs','A more inclusive workplace','Real action on diversity &amp; inclusion'])}
{svc('work_retail','Workers with disabilities in office, retail and cleaning roles','Disability Outsourcing','We place the right candidates and support them on the job.',['Supports your ESG &amp; sustainability goals','Ongoing mentoring for strong performance','Less HR admin work for you'])}
{svc('work_office','Young professionals with disabilities at computers','Disability Internship','Give talents with disabilities real experience in the working world.',['Hands-on experience at a real workplace','Builds the skills employers need'])}
</div>
<div class="foundation"><span>Our values</span><span class="values"><span>Valuable</span><span>Professionalism</span><span>Synergy</span></span></div>
</div></section>
<section class="section" style="padding-top:0"><div class="wrap">
<h2 class="h2" style="margin-bottom:24px">Programs we've run with partners</h2>
<div class="figs">
<figure><img src="assets/pairup.jpg" alt="Pair Up at Work program at Raffles Hotel" loading="lazy"><figcaption>Pair Up at Work</figcaption></figure>
<figure><img src="assets/unika.jpg" alt="Internship participants from the Unika Atma Jaya program" loading="lazy"><figcaption>Unika Atma Jaya Internship</figcaption></figure>
<figure><img src="assets/jobfair.jpg" alt="Karyabilitas job vacancy service booth" loading="lazy"><figcaption>Job Vacancy Service</figcaption></figure>
<figure><img src="assets/donation.jpg" alt="Poster for a free prosthetic limb donation program" loading="lazy"><figcaption>Assistive Device Donation</figcaption></figure>
</div>
<div class="band" style="margin-top:48px"><div><h2 class="h2" style="color:#fff">Build an Inclusive Workforce.</h2><p>Tell us about your team. We'll find the talent that fits.</p></div><a class="btn btn-gold" href="{MAIL}?subject=Partnership%20inquiry">Discuss a Partnership</a></div>
</div></section>
'''
page('collaborate.html', 'Collaborate — Karyabilitas Business Solutions', 'Disability recruitment, outsourcing and internship programs for companies.', 'Collaborate', collab)
open('.nojekyll','w').write('')
print('built')
