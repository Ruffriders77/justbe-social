import asyncio
from playwright.async_api import async_playwright
NAVY="#14213D"; CORAL="#FF6B5B"; CREAM="#F7F3EC"
CSS=f"""
@page{{size:A4;margin:0}}*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:'DM Sans',sans-serif;color:{NAVY};background:{CREAM};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:{CREAM}}}
.hd{{background:{NAVY};color:{CREAM};padding:14mm 18mm 11mm}}
.brand{{font-weight:700;font-size:13pt;letter-spacing:.3px}} .brand b{{color:{CORAL}}}
h1{{font-size:30pt;line-height:1.05;font-weight:700;letter-spacing:-.6px;margin-top:5mm}} h1 em{{font-style:normal;color:{CORAL}}}
.sub{{font-size:12.5pt;margin-top:3mm;opacity:.9}}
.bd{{padding:8mm 18mm 0}}
h2{{font-size:11pt;color:{CORAL};letter-spacing:1.6px;text-transform:uppercase;font-weight:700;margin:8mm 0 4.5mm}}
.it{{display:flex;gap:4mm;margin-bottom:5.4mm;align-items:flex-start}}
.bx{{flex:0 0 5.2mm;height:5.2mm;border:1.6px solid {NAVY};border-radius:1.2mm;margin-top:.6mm;background:#fff}}
.it b{{font-size:13.5pt;display:block;margin-bottom:1mm}} .it span{{font-size:11.4pt;line-height:1.42;display:block;color:#33405a}}
.ft{{position:absolute;left:18mm;right:18mm;bottom:10mm;font-size:8.5pt;color:#5a6680;border-top:1px solid #d9d2c4;padding-top:3mm;display:flex;justify-content:space-between;gap:8mm}}
.rules{{border:1.6px solid {CORAL};border-radius:4mm;padding:5mm 6mm;margin:1mm 0 2mm 9.2mm;background:#fff}}
.rules p{{font-size:11.6pt;line-height:1.45;margin-bottom:1.6mm}} .rules p:last-child{{margin:0}} .rules i{{font-style:normal;font-weight:700;color:{CORAL};margin-right:2mm}}
.note{{background:{NAVY};color:{CREAM};border-radius:4mm;padding:6mm 7mm;margin-top:9mm;font-size:11.4pt;line-height:1.45}} .note b{{color:{CORAL}}}
.steps{{display:flex;gap:5mm;margin-top:2mm}} .st{{flex:1;background:#fff;border-radius:4mm;padding:5mm}} .st .n{{font-size:26pt;font-weight:700;color:{CORAL};line-height:1}} .st b{{display:block;font-size:11.5pt;margin:2mm 0 1mm}} .st span{{font-size:10.6pt;line-height:1.4;color:#33405a;display:block}}
.cut{{border:1.4px dashed #8a93a6;border-radius:5mm;margin-top:4mm;background:{NAVY};color:{CREAM};padding:5.5mm 8mm;position:relative}}
.cut .k{{font-size:9pt;letter-spacing:1.6px;text-transform:uppercase;color:{CORAL};font-weight:700}} .cut h3{{font-size:17pt;margin:1.5mm 0 3mm;line-height:1.1}}
.cut ol{{margin-left:5mm;font-size:12.5pt;line-height:1.5}} .cut .r{{margin-top:3mm;font-size:13pt;font-weight:700;color:{CORAL}}} .cut .b{{position:absolute;right:8mm;top:5.5mm;font-weight:700;font-size:11pt}} .cut .b b{{color:{CORAL}}}
.sc{{font-size:8.5pt;color:#5a6680;margin-top:2mm}}
"""
def it(t,d): return f"<div class='it'><div class='bx'></div><div><b>{t}</b><span>{d}</span></div></div>"
FT="<div class='ft'><span>AI Aware. Practical AI safety for UK families. Free to share.</span><span>instagram.com/aiaware.uk</span></div>"
CHECK=f"""<html><head><style>{CSS}</style></head><body>
<div class='pg'><div class='hd'><div class='brand'>AI<b>.</b> Aware</div><h1>The AI Safe Home <em>Checklist</em></h1><div class='sub'>Twelve small jobs. About half an hour. Tick them off this week.</div></div>
<div class='bd'>
<h2>The phone, 10 minutes</h2>
{it("Turn on parental controls","iPhone: Settings, then Screen Time. Android: the Family Link app. Set it up from your own phone and use a passcode only you know.")}
{it("Make new apps need your approval","iPhone: Ask to Buy, in Family Sharing. Android: purchase approvals, in Family Link.")}
{it("Phones sleep downstairs","One charging spot in the kitchen overnight. Including yours.")}
<h2>The AI apps, 10 minutes</h2>
{it("ChatGPT","A chatbot for questions, ideas and homework help. Parents can link their account with their teen's and turn on extra protections.")}
{it("Snapchat My AI","A chatbot pinned in the chat list, next to real friends. In Family Centre, parents can stop My AI replying to their teen.")}
{it("Meta AI","Built into Instagram, WhatsApp and Messenger. Use Instagram's Teen Account supervision to see more about how your teen uses AI.")}
{it("Gemini","Google's AI, built into many Android phones. Family Link lets you decide whether your child can use it.")}
{it("Character.AI","Chats with AI characters that can feel like real friends. It has ended open-ended chats for under-18s. If it is installed, talk about why.")}
</div>{FT}</div>
<div class='pg'><div class='hd' style='padding-bottom:8mm'><div class='brand'>AI<b>.</b> Aware</div><h1 style='font-size:22pt'>The part no setting can do</h1></div>
<div class='bd'>
<h2>The conversation, 5 minutes</h2>
{it("Ask them to show you","Which AI apps do they use, and what do they ask? Be curious, not cross. You will learn more from this than from any setting.")}
{it("Agree three family rules","Write them down together and put them on the fridge.")}
<div class='rules'><p><i>1</i>Never give a chatbot your full name, school, address or photos.</p><p><i>2</i>An AI is not a friend, a doctor or a counsellor. It can be wrong, and it can sound very sure.</p><p><i>3</i>If anything feels odd or upsetting, tell a grown-up. Nobody is in trouble.</p></div>
<h2>The scams, 5 minutes</h2>
{it("Choose a family safe word","AI can copy a voice from a short clip. Pick a random word that only your family knows. Never a pet's name, a birthday or anything posted online.")}
{it("Set the rule and tell the grandparents","If anyone asks for money in a hurry, ask for the word. No word, no money. Hang up and call back on the number you already have.")}
<div class='note'><b>Apps move their settings around.</b> This checklist was checked in December 2026. If a menu is not where we say, search the app's help page for the name of the feature, such as Family Centre or Screen Time.</div>
</div>{FT}</div></body></html>"""
def card(): return """<div class='cut'><div class='b'>AI<b>.</b> Aware</div><div class='k'>Our family rule</div><h3>Someone needs money in a hurry?</h3><ol><li>Ask for the family safe word.</li><li>No word? Hang up.</li><li>Call them back on the number you already have.</li></ol><div class='r'>No word, no money.</div></div>"""
WORD=f"""<html><head><style>{CSS}</style></head><body>
<div class='pg'><div class='hd'><div class='brand'>AI<b>.</b> Aware</div><h1>The Family <em>Safe Word</em> Card</h1><div class='sub'>AI can copy a voice from a short clip. This is the free fix.</div></div>
<div class='bd'>
<h2>Three steps, tonight</h2>
<div class='steps'>
<div class='st'><div class='n'>1</div><b>Choose a word</b><span>Random and easy to remember. Never a pet's name, a birthday or anything you have posted online.</span></div>
<div class='st'><div class='n'>2</div><b>Set the rule</b><span>If anyone asks for money in a hurry, even if it sounds exactly like family, ask for the word.</span></div>
<div class='st'><div class='n'>3</div><b>Tell everyone</b><span>Children, partner and above all the grandparents. Say the word out loud. Do not text it or write it down.</span></div>
</div>
<h2>Cut out and keep by the phone</h2>
{card()}{card()}
<div class='sc'>One for your fridge, one for the grandparents. The card shows the rule, not the word. Keep the word in your heads.</div>
</div>{FT}</div></body></html>"""

BIZFT="<div class='ft'><span>AI Aware for Business. Practical AI safety for UK small businesses. Free to share.</span><span>instagram.com/aiaware.uk</span></div>"
BIZ=f"""<html><head><style>{CSS}</style></head><body>
<div class='pg'><div class='hd'><div class='brand'>AI<b>.</b> Aware for Business</div><h1>The Small Business <em>AI Safety</em> Checklist</h1><div class='sub'>Ten checks. About an hour. No technical knowledge needed.</div></div>
<div class='bd'>
<h2>Know what is being used</h2>
{it("List every AI tool your staff use","Include the free ones on personal accounts and the AI features built into email, documents and phones. Ask, do not assume.")}
{it("Put one named person in charge","Someone who approves new tools and is the first call when something goes wrong.")}
{it("Use business accounts, not personal ones","Check each tool's settings for whether it uses what you type to train its models, and turn that off where you can.")}
<h2>Protect your information</h2>
{it("Agree what never goes into an AI tool","Customer personal details, staff and payroll records, passwords, contracts under confidentiality, and unpublished financial figures.")}
{it("Remember that data protection law still applies","If personal data goes into an AI tool, your business remains responsible for it under UK GDPR.")}
{it("Turn on two-step sign-in","For email, banking and every AI account. It stops most account takeovers.")}
</div>{BIZFT}</div>
<div class='pg'><div class='hd' style='padding-bottom:8mm'><div class='brand'>AI<b>.</b> Aware for Business</div><h1 style='font-size:22pt'>People, payments and paperwork</h1></div>
<div class='bd'>
<h2>Check the output</h2>
{it("A person reads everything before it reaches a customer","AI can be wrong and still sound certain. Names, prices, dates and legal wording need checking every time.")}
<h2>Stop the scams</h2>
{it("New bank details or an urgent payment? Call back first","Use a number you already hold. Never the number, link or email in the message itself.")}
{it("Nobody is exempt, including the boss","AI can copy a voice and write a convincing email. Agree a phrase that staff can ask for when an urgent request claims to come from the top.")}
<h2>Write it down</h2>
{it("Put your rules on one page and review them every six months","Use the AI Aware one-page policy template. Share it with every member of staff and every new starter.")}
<div class='note'><b>This is general guidance, not legal advice.</b> It was checked in December 2026. Tools and rules change, so review it regularly and take professional advice on anything specific to your business.</div>
</div>{BIZFT}</div></body></html>"""
def ln(n=1): return "".join("<div style='border-bottom:1.2px solid #b9b2a3;height:8.5mm'></div>" for _ in range(n))
POL=f"""<html><head><style>{CSS} .sec{{margin-top:5.2mm}} .sec b{{font-size:12pt;display:block;margin-bottom:1.2mm}} .sec p{{font-size:10.6pt;line-height:1.42;color:#33405a}} .two{{display:flex;gap:8mm}} .two>div{{flex:1}} .lab{{font-size:9pt;color:#5a6680;margin-top:1mm}}</style></head><body>
<div class='pg'><div class='hd' style='padding:11mm 18mm 8mm'><div class='brand'>AI<b>.</b> Aware for Business</div><h1 style='font-size:24pt'>Our AI Policy</h1><div class='sub'>One page. Fill in the blanks, sign it, share it with your team.</div></div>
<div class='bd' style='padding-top:3mm'>
<div class='sec'><b>Business name</b>{ln()}</div>
<div class='sec'><b>1. Why we have this policy</b><p>We use AI tools to save time. This policy keeps our customers' information, our money and our reputation safe while we do.</p></div>
<div class='sec'><b>2. The AI tools we have approved</b>{ln(2)}<p class='lab'>Anything not listed here needs approval from the person named in section 6 before it is used for work.</p></div>
<div class='sec'><b>3. What we never put into an AI tool</b><p>Customer personal details. Staff, payroll or health records. Passwords and security codes. Confidential contracts. Financial figures that have not been published.</p></div>
<div class='sec'><b>4. How we use what AI produces</b><p>A person checks everything before it goes to a customer or supplier. We are responsible for what we send, whoever or whatever wrote it.</p></div>
<div class='sec'><b>5. Payments and urgent requests</b><p>Any new bank details or urgent payment request is confirmed by calling back on a number we already hold. This applies to everyone, including requests that appear to come from the owner.</p></div>
<div class='sec'><b>6. Who is responsible</b>{ln()}<p class='lab'>Name and role. This person approves new tools and is told straight away if something goes wrong.</p></div>
<div class='sec two'><div><b>Signed</b>{ln()}</div><div><b>Date</b>{ln()}</div><div><b>Review by</b>{ln()}</div></div>
<p class='sc' style='margin-top:5mm'>A general template, not legal advice. Adapt it to your business and take professional advice where needed. Review every six months.</p>
</div>{BIZFT}</div></body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        for name,html in (("Small-Business-AI-Safety-Checklist",BIZ),("One-Page-AI-Policy-Template",POL)):
            await pg.set_content(html); await pg.wait_for_timeout(300)
            await pg.pdf(path=f"{name}.pdf",format="A4",print_background=True)
        await b.close()
asyncio.run(main())
