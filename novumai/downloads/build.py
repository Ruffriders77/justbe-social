import asyncio
from playwright.async_api import async_playwright
INK="#0B1226"; BLUE="#2F6BFF"; CY="#22D3EE"; VIO="#7C3AED"; PAPER="#F5F7FB"; TXT="#3A4560"
def cube(s=100,uid="c"):
    return f"""<svg width="{s}" height="{s}" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><defs>
<linearGradient id="{uid}t" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9BF3FF"/><stop offset="1" stop-color="{CY}"/></linearGradient>
<linearGradient id="{uid}l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4C8DFF"/><stop offset="1" stop-color="#1B3FCC"/></linearGradient>
<linearGradient id="{uid}r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8B5CF6"/><stop offset="1" stop-color="#4C1D95"/></linearGradient></defs>
<polygon points="50,6 90,28 50,50 10,28" fill="url(#{uid}t)"/><polygon points="10,28 50,50 50,95 10,72" fill="url(#{uid}l)"/><polygon points="90,28 50,50 50,95 90,72" fill="url(#{uid}r)"/>
<polygon points="50,6 90,28 50,50 10,28" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="1.2"/><polyline points="10,28 50,50 90,28" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="1.4"/><line x1="50" y1="50" x2="50" y2="95" stroke="#fff" stroke-opacity=".45" stroke-width="1.2"/>
<polygon points="50,14 74,27 50,40 26,27" fill="#fff" fill-opacity=".22"/></svg>"""
CSS=f"""
@page{{size:A4;margin:0}}*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:'Inter',sans-serif;color:{INK};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:{PAPER}}}
.dark{{background:radial-gradient(120% 80% at 85% 10%,#2a3fae 0%,rgba(42,63,174,0) 55%),radial-gradient(90% 70% at 0% 100%,#5b21b6 0%,rgba(91,33,182,0) 60%),linear-gradient(160deg,#0B1226 0%,#101a3d 60%,#0B1226 100%);color:#fff}}
.logo{{display:flex;align-items:center;gap:3mm;font-family:'Inter Display','Inter';font-weight:700;font-size:15pt;letter-spacing:-.2px}} .logo i{{font-style:normal;color:{CY}}}
.cover{{padding:20mm 20mm}} .cover .big{{position:absolute;right:-18mm;top:62mm;opacity:.98;filter:drop-shadow(0 18mm 20mm rgba(0,0,0,.45))}}
.kick{{font-size:10pt;letter-spacing:2.6px;text-transform:uppercase;color:{CY};font-weight:600;margin-top:58mm}}
.cover h1{{font-family:'Inter Display','Inter';font-size:50pt;line-height:1.0;font-weight:800;letter-spacing:-1.6px;margin-top:5mm;max-width:125mm}}
.cover h1 em{{font-style:normal;color:{CY}}}
.cover .sub{{font-size:14pt;line-height:1.4;margin-top:8mm;max-width:105mm;color:#cfd8f5}}
.stat{{position:absolute;left:20mm;right:20mm;bottom:30mm;display:flex;gap:6mm}}
.stat>div{{flex:1;border:1px solid rgba(255,255,255,.22);background:linear-gradient(180deg,rgba(255,255,255,.14),rgba(255,255,255,.04));border-radius:5mm;padding:6mm}}
.stat b{{font-family:'Inter Display','Inter';font-size:30pt;font-weight:800;letter-spacing:-1px;display:block;color:#fff}} .stat span{{font-size:9.8pt;line-height:1.35;color:#cfd8f5;display:block;margin-top:1.5mm}}
.src{{position:absolute;left:20mm;right:20mm;bottom:17mm;font-size:8pt;color:#9fb0e0;display:flex;justify-content:space-between}}
.top{{height:34mm;padding:0 18mm;display:flex;align-items:center;justify-content:space-between}} .top h2{{font-family:'Inter Display','Inter';font-size:20pt;font-weight:700;letter-spacing:-.5px}}
.top .logo{{font-size:12pt}}
.bd{{padding:9mm 18mm 0}}
.sec{{display:flex;align-items:center;gap:3mm;font-size:9.5pt;letter-spacing:2.2px;text-transform:uppercase;font-weight:700;color:{BLUE};margin:2mm 0 4mm}} .sec:after{{content:'';flex:1;height:1px;background:#cfd7ea}}
.card{{display:flex;gap:5mm;background:#fff;border-radius:4.5mm;padding:5mm 6mm;margin-bottom:3.6mm;box-shadow:0 1.2mm 4mm rgba(20,35,90,.09);border:1px solid #e3e8f4;align-items:flex-start}}
.num{{flex:0 0 10.5mm;height:10.5mm;border-radius:3mm;background:linear-gradient(135deg,{CY},{BLUE} 55%,{VIO});color:#fff;font-family:'Inter Display','Inter';font-weight:800;font-size:13pt;display:flex;align-items:center;justify-content:center}}
.card b{{font-size:12.6pt;font-weight:700;display:block;letter-spacing:-.2px}} .card span{{font-size:10.4pt;line-height:1.45;color:{TXT};display:block;margin-top:1mm}}
.tick{{flex:0 0 6mm;height:6mm;border:1.6px solid #9aa8c7;border-radius:1.6mm;margin-top:2.2mm;margin-left:auto}}
.card>div.t{{flex:1}}
.note{{border-radius:5mm;padding:6mm 7mm;margin-top:5mm;font-size:10.4pt;line-height:1.5;color:#dfe6fb}} .note b{{color:{CY}}}
.ft{{position:absolute;left:18mm;right:18mm;bottom:9mm;font-size:8.2pt;color:#6b7896;border-top:1px solid #d5dcec;padding-top:3mm;display:flex;justify-content:space-between}}
.f{{margin-top:4.6mm}} .f b{{font-size:11.4pt;font-weight:700;display:flex;align-items:center;gap:2.5mm;margin-bottom:1.3mm}} .f b i{{font-style:normal;flex:0 0 6.4mm;height:6.4mm;border-radius:2mm;background:linear-gradient(135deg,{CY},{BLUE} 55%,{VIO});color:#fff;font-size:9.5pt;display:flex;align-items:center;justify-content:center}}
.f p{{font-size:10.2pt;line-height:1.45;color:{TXT}}} .lab{{font-size:8.6pt!important;color:#6b7896!important;margin-top:1mm}}
.ln{{border-bottom:1.2px solid #aab5cf;height:8.2mm}} .two{{display:flex;gap:8mm}} .two>div{{flex:1}}
.pol{{background:#fff;margin:7mm 14mm 0;border-radius:5mm;padding:5mm 9mm 7mm;box-shadow:0 1.5mm 6mm rgba(20,35,90,.1);border:1px solid #e3e8f4}}
"""
LOGO=lambda s,u: f"<div class='logo'>{cube(s,u)}<span>Novum<i>AI</i></span></div>"
n=[0]
def card(t,d):
    n[0]+=1
    return f"<div class='card'><div class='num'>{n[0]}</div><div class='t'><b>{t}</b><span>{d}</span></div><div class='tick'></div></div>"
FT="<div class='ft'><span>NovumAI. Practical AI safety for UK small businesses. Free to share.</span><span>novumai.to</span></div>"
BIZ=f"""<html><head><style>{CSS}</style></head><body>
<div class='pg dark cover'>{LOGO(38,'a')}<div class='big'>{cube(430,'b')}</div>
<div class='kick'>Free guide for owners and managers</div>
<h1>The Small Business <em>AI Safety</em> Checklist</h1>
<div class='sub'>Ten checks. About an hour. No technical knowledge needed.</div>
<div class='stat'><div><b>46%</b><span>of UK small businesses identified a cyber breach or attack in the last 12 months.</span></div><div><b>10</b><span>practical checks, written in plain English.</span></div><div><b>1 hour</b><span>is all it takes to work through them with your team.</span></div></div>
<div class='src'><span>Source for 46%: UK Government Cyber Security Breaches Survey 2025/2026.</span><span>novumai.to</span></div></div>
<div class='pg'><div class='top dark'><h2>Know what is used. Protect what matters.</h2>{LOGO(26,'c')}</div><div class='bd'>
<div class='sec'>Know what is being used</div>
{card("List every AI tool your staff use","Include the free ones on personal accounts and the AI features built into email, documents and phones. Ask, do not assume.")}
{card("Put one named person in charge","Someone who approves new tools and is the first call when something goes wrong.")}
{card("Use business accounts, not personal ones","Check each tool's settings for whether it uses what you type to train its models, and turn that off where you can.")}
<div class='sec' style='margin-top:6mm'>Protect your information</div>
{card("Agree what never goes into an AI tool","Customer personal details, staff and payroll records, passwords, contracts under confidentiality, and unpublished financial figures.")}
{card("Remember that data protection law still applies","If personal data goes into an AI tool, your business remains responsible for it under UK GDPR.")}
{card("Turn on two-step sign-in","For email, banking and every AI account. It stops most account takeovers.")}
</div>{FT}</div>
<div class='pg'><div class='top dark'><h2>People, payments and paperwork</h2>{LOGO(26,'d')}</div><div class='bd'>
<div class='sec'>Check the output</div>
{card("A person reads everything before it reaches a customer","AI can be wrong and still sound certain. Names, prices, dates and legal wording need checking every time.")}
<div class='sec' style='margin-top:6mm'>Stop the scams</div>
{card("New bank details or an urgent payment? Call back first","Use a number you already hold. Never the number, link or email in the message itself.")}
{card("Nobody is exempt, including the boss","AI can copy a voice and write a convincing email. Agree a phrase that staff can ask for when an urgent request claims to come from the top.")}
<div class='sec' style='margin-top:6mm'>Write it down</div>
{card("Put your rules on one page and review them every six months","Use the NovumAI one-page policy template. Share it with every member of staff and every new starter.")}
<div class='note dark'><b>This is general guidance, not legal advice.</b> It was checked in December 2026. Tools and rules change, so review it regularly and take professional advice on anything specific to your business.</div>
</div>{FT}</div></body></html>"""
def ln(k=1): return "<div class='ln'></div>"*k
def f(i,t,body): return f"<div class='f'><b><i>{i}</i>{t}</b>{body}</div>"
POL=f"""<html><head><style>{CSS}</style></head><body>
<div class='pg'><div class='dark' style='height:52mm;padding:11mm 18mm;position:relative;overflow:hidden'>{LOGO(28,'e')}<div style='position:absolute;right:6mm;top:-6mm;opacity:.95'>{cube(190,'g')}</div>
<div style='font-family:Inter Display,Inter;font-size:30pt;font-weight:800;letter-spacing:-1px;margin-top:6mm'>Our AI Policy</div><div style='font-size:11.5pt;color:#cfd8f5;margin-top:1.5mm'>One page. Fill in the blanks, sign it, share it with your team.</div></div>
<div class='pol'>
<div class='f' style='margin-top:2mm'><b>Business name</b>{ln()}</div>
{f(1,"Why we have this policy","<p>We use AI tools to save time. This policy keeps our customers' information, our money and our reputation safe while we do.</p>")}
{f(2,"The AI tools we have approved",ln(2)+"<p class='lab'>Anything not listed here needs approval from the person named in section 6 before it is used for work.</p>")}
{f(3,"What we never put into an AI tool","<p>Customer personal details. Staff, payroll or health records. Passwords and security codes. Confidential contracts. Financial figures that have not been published.</p>")}
{f(4,"How we use what AI produces","<p>A person checks everything before it goes to a customer or supplier. We are responsible for what we send, whoever or whatever wrote it.</p>")}
{f(5,"Payments and urgent requests","<p>Any new bank details or urgent payment request is confirmed by calling back on a number we already hold. This applies to everyone, including requests that appear to come from the owner.</p>")}
{f(6,"Who is responsible",ln()+"<p class='lab'>Name and role. This person approves new tools and is told straight away if something goes wrong.</p>")}
<div class='f two'><div><b>Signed</b>{ln()}</div><div><b>Date</b>{ln()}</div><div><b>Review by</b>{ln()}</div></div>
</div>
<p style='font-size:8.2pt;color:#6b7896;margin:4mm 18mm 0'>A general template, not legal advice. Adapt it to your business and take professional advice where needed. Review every six months.</p>
{FT}</div></body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        for name,html in (("NovumAI-Small-Business-AI-Safety-Checklist",BIZ),("NovumAI-One-Page-AI-Policy-Template",POL)):
            await pg.set_content(html); await pg.wait_for_timeout(400)
            await pg.pdf(path=f"{name}.pdf",format="A4",print_background=True)
        await b.close()
asyncio.run(main())
