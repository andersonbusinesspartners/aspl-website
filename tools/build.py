import os, html
import pathlib
OUT=str(pathlib.Path(__file__).resolve().parent.parent)
SITE="Arkansas Society of Professional Lobbyists"
EMAIL="hawkins@arkmed.org"
NAV=[("index.html","Home"),("guidelines.html","Guidelines"),("directory.html","Membership Directory"),("links.html","Useful Links"),("join.html","Join &amp; Pay Dues")]
BELIEF=("The Arkansas Society of Professional Lobbyists believes that effective government depends upon the greatest possible participation of those being governed. Such participation focuses on the legislative and executive branches where professional and citizen lobbyists drawn from every major discipline represent literally every segment of society and every sector of the economy.")

def page(fname,title,desc,body,extra_head="",extra_body=""):
    nav="".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==fname else ""}>{t}</a></li>' for h,t in NAV)
    fnav="".join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)
    full = SITE if fname=="index.html" else f"{title} | {SITE}"
    canon = "https://arklobbyists.org/" + ("" if fname=="index.html" else fname)
    canon_tags = "" if fname=="404.html" else f'<meta property="og:url" content="{canon}">\n<link rel="canonical" href="{canon}">\n'
    doc=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
{canon_tags}<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&amp;family=Source+Sans+3:wght@400;600&amp;display=swap">
<link rel="stylesheet" href="css/site.css">
{extra_head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="img/aspl-emblem.png" alt="" width="38" height="43"><span>Arkansas Society of<br>Professional Lobbyists</span></a>
    <nav aria-label="Main"><ul class="nav">{nav}</ul></nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-foot">
  <div class="wrap">
    <div>&copy; <span id="yr">2026</span> {SITE}<br>Questions? <a href="mailto:{EMAIL}">{EMAIL}</a></div>
    <nav aria-label="Footer"><ul class="fnav">{fnav}</ul></nav>
  </div>
</footer>
<script>document.getElementById('yr').textContent=new Date().getFullYear();</script>
{extra_body}</body>
</html>
'''
    with open(os.path.join(OUT,fname),"w") as f: f.write(doc)

def title_band(h1,sub=""):
    s=f'<p>{sub}</p>' if sub else ""
    return f'<section class="page-title"><div class="wrap"><h1>{h1}</h1>{s}</div></section>'

def roster(items):
    out=[]
    for role,name,org in items:
        r=f'<span class="role">{role}</span>' if role else ""
        out.append(f'<li>{r}<span class="name">{name}</span><span class="org">{org}</span></li>')
    return '<ul class="roster">'+"".join(out)+'</ul>'

OFFICERS=[("President","John P. Bethel","Entergy Arkansas, Inc."),
("Vice-President","Sheena Olson","Arkansas Children&rsquo;s"),
("Secretary/Treasurer","Robert Moery","Broadview Strategies"),
("Immediate Past President","Lindsey French","Association of Arkansas Counties")]
BOARD=[("","Ann Clemmer","Capitol Consulting Firm"),
("","Michelle Bufkin Horton","Arkansas Cattlemen&rsquo;s Association"),
("","Lisa Lake","AT&amp;T"),
("","Mark Lambert","Arkansas Farm Bureau"),
("","Kelley Linck","WSG Consulting"),
("","Cade Miller","The Perimeter Group")]

# HOME
page("index.html","Home","The Arkansas Society of Professional Lobbyists: officers, board, ethical guidelines, membership directory and dues.",f'''
<section class="masthead">
  <div class="wrap">
    <div>
      <h1>Arkansas Society of Professional Lobbyists</h1>
      <p class="lede">Effective government depends upon the greatest possible participation of those being governed.</p>
      <div class="btns"><a class="btn btn-light" href="join.html">Join or pay dues</a><a class="btn btn-ghost" href="directory.html">Membership directory</a></div>
    </div>
    <img class="emblem" src="img/aspl-emblem.png" alt="Society emblem: the State of Arkansas with the Capitol dome and a handshake" width="377" height="422">
  </div>
</section>
<section class="band">
  <div class="wrap section">
    <h2>Our beliefs</h2>
    <blockquote class="belief"><p>&ldquo;{BELIEF}&rdquo;</p></blockquote>
  </div>
</section>
<section class="band alt">
  <div class="wrap section">
    <h2>Officers</h2>
    {roster(OFFICERS)}
  </div>
</section>
<section class="band">
  <div class="wrap section">
    <h2>Board members</h2>
    {roster(BOARD)}
  </div>
</section>
''')

# GUIDELINES
G=["The professional lobbyist accepts the fact that it is the system of representative government we enjoy that makes possible the practice of lobbying and, while keeping the interest of employer or client in a position of primacy, will temper the advocacy role with proper consideration for the general public interest.",
"The professional lobbyist will protect confidences, not only those of the employer or client, but also those of elected and appointed officials of government and professional colleagues.",
"The professional lobbyist will always deal in accurate, current and factual information, whether it is being reported to the employer or client, government officials, the media or professional colleagues, and will not engage in misrepresentation of any nature.",
"The professional lobbyist will acquire enough knowledge of public policy issues to be able to fairly present all points of view.",
"The professional lobbyist will avoid conflicts of interest and where conflict is unavoidable, will communicate the facts fully and freely to those affected.",
"The professional lobbyist will comply with the laws and regulations governing lobbying in the state of Arkansas, as well as the standards of conduct applying to officials and staff of the U.S. Congress and Executive Branch of Federal Government and will strive to go one step further and function in a manner that goes beyond these official enactments and promulgations.",
"The personal conduct of the professional lobbyist should not bring discredit to the profession, government or individual colleagues.",
"The professional lobbyist will refrain from discrimination which is legally proscribed.",
"A priority goal of the professional lobbyist should be to increase public understanding of the process and this objective should be pursued in every possible way &ndash; public appearances, media contacts, articles in company and other publications and contacts in the normal course of everyday life.",
"The professional lobbyist should constantly strive to upgrade the necessary skills by every means available, continuing formal education, attendance at meetings and seminars, and participation in &ldquo;ad hoc&rdquo; groups with like-minded colleagues."]
page("guidelines.html","Guidelines","Ethical guidelines the Arkansas Society of Professional Lobbyists urges its members to observe.",
title_band("Guidelines","Standards of conduct the Society urges its members to observe.")+f'''
<section class="band">
  <div class="wrap section">
    <h2>Why we hold them</h2>
    <div class="prose">
      <p>{BELIEF}</p>
      <p>The society further believes that the heavy responsibility of the professional lobbyist, functioning in the eye of public opinion, requires standards of ethical behavior beyond those generally accepted by a free and moral society.</p>
      <p>The society therefore offers the following guidelines, which it urges be observed by its members and all those whose professional objectives are to influence public policy decisions:</p>
      <ol class="guides">{"".join(f"<li>{g}</li>" for g in G)}</ol>
    </div>
  </div>
</section>''')

# DIRECTORY
DIR_URL="https://simplebooklet.com/aspl2025membershipdirectory1"
page("directory.html","Membership Directory","The Arkansas Society of Professional Lobbyists 2025 Membership Directory.",
title_band("Membership Directory")+f'''
<section class="band">
  <div class="wrap feature">
    <a href="{DIR_URL}" target="_blank" rel="noopener"><img src="img/directory-2025.jpg" alt="Cover of the 2025 ASPL Membership Directory" width="240" height="450"></a>
    <div class="prose">
      <h2>2025 Membership Directory</h2>
      <p>The Arkansas Society of Professional Lobbyists 2025 Membership Directory has been published. It opens in an online flipbook in a new tab.</p>
      <p><a class="btn btn-light" style="background:var(--claret);color:#fff" href="{DIR_URL}" target="_blank" rel="noopener">Open the 2025 directory</a></p>
    </div>
  </div>
</section>''')

# LINKS
L=[("Arkansas General Assembly","https://www.arkleg.state.ar.us/","Legislative committees, calendars, bill status, and information on House and Senate members and their districts."),
("Arkansas Secretary of State","https://www.sos.arkansas.gov/","Candidates, election results, voter registration, initiatives and referenda, elected officials, registered lobbyists, political action committees and district maps."),
("Arkansas Ethics Commission","https://www.arkansasethics.com/","Compliance and enforcement under Arkansas standards of conduct and disclosure laws for candidates, officials, lobbyists and committees. Rules, reporting forms and opinions."),
("State of Arkansas","https://portal.arkansas.gov/","The state portal, with links to the executive, legislative and judicial branches, boards and commissions, and local government."),
("U.S. House of Representatives","https://www.house.gov/","Official website of the United States House of Representatives."),
("U.S. Senate","https://www.senate.gov/","Official website of the United States Senate."),
("Congress.gov","https://www.congress.gov/","Federal bills, laws and the Congressional Record from the Library of Congress. Congress.gov replaced the THOMAS system."),
("Arkansas Society of Association Executives","https://arksae.net/","Networking and education for association executives on meetings, communications, management and more.")]
page("links.html","Useful Links","Government and professional resources for Arkansas lobbyists.",
title_band("Useful Links","Government and professional resources for Arkansas lobbyists.")+'''
<section class="band"><div class="wrap"><ul class="links">'''+"".join(f'<li><a href="{u}" rel="noopener">{n}</a><p>{d}</p></li>' for n,u,d in L)+'''</ul></div></section>''')

# JOIN
PLANS=[("lunch","Monthly lunch","30.00","$30","One monthly membership lunch."),
("dues","Membership dues","130.00","$130","Annual membership dues, including processing fee."),
("both","Dues plus yearly lunches","408.00","$408","Annual dues plus the yearly lunch fee, including processing fee.")]
plans="".join(f'''<div class="plan"><h3>{t}</h3><div class="price">{p}</div><p class="note">{n}</p><div class="pay" id="pay-{k}" data-amount="{a}" data-desc="ASPL {t}"><p class="pay-fallback">The PayPal button is loading. If it doesn&rsquo;t appear, please email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></div>''' for k,t,a,p,n in PLANS)
page("join.html","Join & Pay Dues","Join the Arkansas Society of Professional Lobbyists, pay membership dues and lunch fees.",
title_band("Join &amp; Pay Dues","Become a member, renew your dues or pay for lunches.")+f'''
<section class="band">
  <div class="wrap section">
    <h2>Become a member</h2>
    <div class="prose">
      <ol class="steps">
        <li>Download the <a href="ASPLMemberApplication.pdf">membership application (PDF)</a>.</li>
        <li>Fill it out and return it to <a href="mailto:{EMAIL}">{EMAIL}</a>.</li>
        <li>Pay your dues below.</li>
      </ol>
    </div>
  </div>
</section>
<section class="band alt" id="pay">
  <div class="wrap section">
    <h2>Dues and lunches</h2>
    <div>
      <p class="prose" style="margin-top:0">Choose an option and pay securely with PayPal or a debit or credit card.</p>
      <div class="plans">{plans}</div>
      <div class="paid" id="paid" role="status" hidden></div>
    </div>
  </div>
</section>''',
extra_body='<script src="js/pay.js"></script>\n')

# 404
page("404.html","Page not found","Page not found.", title_band("Page not found","That page has moved or no longer exists.")+'''
<section class="band"><div class="wrap prose"><p>Try the <a href="index.html">home page</a> or use the menu above.</p></div></section>''')
print("built")
