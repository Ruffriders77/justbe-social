import json, asyncio
from playwright.async_api import async_playwright

NAVY = "#14213D"; CORAL = "#FF6B5B"; CREAM = "#F7F3EC"; INK = "#14213D"

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;font-family:'DM Sans',sans-serif;overflow:hidden}}
.s{{width:1080px;height:1350px;padding:110px 96px;display:flex;flex-direction:column;position:relative}}
.dark{{background:{NAVY};color:{CREAM}}}
.light{{background:{CREAM};color:{INK}}}
.brand{{position:absolute;left:96px;bottom:70px;font-weight:700;font-size:34px;letter-spacing:.5px}}
.brand b{{color:{CORAL}}}
.pg{{position:absolute;right:96px;bottom:70px;font-size:30px;opacity:.6}}
.kicker{{font-size:34px;font-weight:700;color:{CORAL};letter-spacing:3px;text-transform:uppercase;margin-bottom:40px}}
h1{{font-size:118px;line-height:1.02;font-weight:700;letter-spacing:-2px}}
h1 em{{font-style:normal;color:{CORAL}}}
h2{{font-size:82px;line-height:1.06;font-weight:700;letter-spacing:-1px;margin-bottom:48px}}
.num{{font-size:230px;font-weight:700;color:{CORAL};line-height:.9;margin-bottom:30px}}
p{{font-size:46px;line-height:1.35;margin-bottom:30px}}
.sub{{font-size:52px;line-height:1.3;margin-top:56px;opacity:.9}}
.box{{border:4px solid {CORAL};border-radius:28px;padding:44px 48px;margin-top:20px}}
.box .lbl{{font-size:30px;font-weight:700;color:{CORAL};letter-spacing:2px;text-transform:uppercase;margin-bottom:16px}}
.box p{{margin:0;font-size:42px}}
.src{{font-size:28px;opacity:.6;margin-top:auto;margin-bottom:60px}}
.mid{{margin-top:auto;margin-bottom:auto}}
.cta{{font-size:120px;font-weight:700;color:{CORAL};letter-spacing:4px;margin:20px 0}}
.dot{{display:inline-block;width:34px;height:34px;border-radius:50%;background:{CORAL};margin-left:8px}}
"""

def page(inner, theme, i, n):
    pg = f'<div class="pg">{i}/{n}</div>' if i else ''
    return f"<html><head><style>{CSS}</style></head><body><div class='s {theme}'>{inner}<div class='brand'>AI<b>.</b> Aware</div>{pg}</div></body></html>"

def step(n, title, body, lbl=None, tip=None):
    box = f"<div class='box'><div class='lbl'>{lbl}</div><p>{tip}</p></div>" if tip else ""
    return f"<div class='mid'><div class='num'>{n}</div><h2>{title}</h2><p>{body}</p>{box}</div>"

C = {}
C["aa_c1_new_phone"] = [
 ("dark", "<div class='mid'><div class='kicker'>Christmas checklist</div><h1>New phone<br>under the <em>tree?</em></h1><div class='sub'>Do these 5 things tonight, before it's set up and the settings are forgotten.</div></div>"),
 ("light", step(1, "Turn on parental controls", "Screen Time on iPhone. Family Link on Android. Set it up from your own phone so only you can change it.")),
 ("light", step(2, "Make downloads need your OK", "New apps should need your approval first.", "Where", "iPhone: Ask to Buy in Family Sharing. Android: approvals in Family Link.")),
 ("light", step(3, "Check the AI chatbots", "AI is now built into apps your child already uses: Snapchat, Instagram and WhatsApp.", "Do this", "Open each app with them and look at what the AI does and what they ask it.")),
 ("light", step(4, "Agree a family safe word", "AI can copy a voice. If anyone asks for money in a hurry, ask for the word.", "The rule", "No word, no money.")),
 ("light", step(5, "Phones sleep downstairs", "One charging spot in the kitchen. Including yours.")),
 ("dark", "<div class='mid'><h2>Want the exact settings?</h2><p>Comment</p><div class='cta'>SAFE</div><p>and we'll send you the free AI Safe Home Checklist.</p><div class='sub'>Save this. Send it to a parent who needs it.</div></div>"),
]
C["aa_c3_safe_word"] = [
 ("dark", "<div class='mid'><div class='kicker'>Voice cloning scams</div><h1>Scammers need <em>3 seconds</em> of your voice.</h1></div>"),
 ("light", "<div class='mid'><h2>AI can now copy a voice from a short clip.</h2><p>A few seconds from a video on social media can be enough to make a convincing copy.</p></div><div class='src'>Source: McAfee, The Artificial Imposter, 2023</div>"),
 ("light", "<div class='mid'><div class='kicker'>How the scam works</div><h2>“Mum, it's me. I've lost my phone. I need money now.”</h2><p>A call or voice note that sounds exactly like someone you love. Urgent. Upset. Asking you not to tell anyone.</p></div>"),
 ("dark", "<div class='mid'><h1>The fix costs <em>nothing.</em></h1><div class='sub'>A family safe word.</div></div>"),
 ("light", step(1, "Choose one tonight", "Something random and easy to remember. Never a pet's name, a birthday or anything you've posted online.")),
 ("light", step(2, "Set the rule", "If anyone asks for money in a hurry, ask for the word.", "No word?", "Hang up. Call them back on the number you already have.")),
 ("dark", "<div class='mid'><h2>Tell the grandparents.</h2><p>They're the most targeted. Then comment</p><div class='cta'>WORD</div><p>for the free Family Safe Word Card.</p></div>"),
]
C["aa_c2_ai_apps"] = [
 ("dark", "<div class='mid'><div class='kicker'>For parents</div><h1><em>5 AI apps</em> your child is probably using</h1><div class='sub'>What each one is, and the setting that matters.</div></div>"),
 ("light", step(1, "ChatGPT", "A chatbot for questions, ideas and homework help.", "The setting", "Parents can link accounts with their teen and turn on extra protections.")),
 ("light", step(2, "Snapchat My AI", "A chatbot pinned in the chat list, right next to real friends.", "The setting", "In Family Center, parents can stop My AI replying to their teen.")),
 ("light", step(3, "Meta AI", "Built into Instagram, WhatsApp and Messenger.", "The setting", "Use Instagram's Teen Account supervision to see more about how your teen uses AI.")),
 ("light", step(4, "Gemini", "Google's AI, built into many Android phones.", "The setting", "Family Link lets you decide whether your child can use it.")),
 ("light", step(5, "Character.AI", "Chats with AI characters that can feel like real friends.", "Know this", "It has ended open-ended chats for under-18s. If it's installed, talk about why.")),
 ("dark", "<div class='mid'><h1>The best setting of all?</h1><div class='sub'>A conversation. Ask them to show you which apps they use and what they ask.</div></div>"),
 ("dark", "<div class='mid'><h2>Want the full checklist?</h2><p>Comment</p><div class='cta'>SAFE</div><p>for the free AI Safe Home Checklist.</p><div class='sub'>Save this for later.</div></div>"),
]

LOGO = f"<html><head><style>*{{margin:0}}body{{width:1080px;height:1080px;background:{NAVY};display:flex;align-items:center;justify-content:center;font-family:'DM Sans'}}div{{color:{CREAM};font-size:460px;font-weight:700;letter-spacing:-12px}}b{{color:{CORAL}}}</style></head><body><div>AI<b>.</b></div></body></html>"
COVER = f"<html><head><style>*{{margin:0}}body{{width:1640px;height:624px;background:{NAVY};color:{CREAM};font-family:'DM Sans';display:flex;flex-direction:column;justify-content:center;padding-left:520px}}h1{{font-size:110px;font-weight:700}}b{{color:{CORAL}}}p{{font-size:46px;opacity:.85;margin-top:16px}}</style></head><body><h1>AI<b>.</b> Aware</h1><p>Practical AI safety for UK families</p></body></html>"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1080,"height":1350})
        for name, slides in C.items():
            n = len(slides)
            for i,(theme,inner) in enumerate(slides,1):
                await pg.set_content(page(inner, theme, i if i>1 else None, n))
                await pg.wait_for_timeout(150)
                await pg.screenshot(path=f"out/{name}_{i:02d}.png")
        await pg.set_viewport_size({"width":1080,"height":1080}); await pg.set_content(LOGO); await pg.screenshot(path="out/logo_aiaware.png")
        await pg.set_viewport_size({"width":1640,"height":624}); await pg.set_content(COVER); await pg.screenshot(path="out/facebook_cover_aiaware.png")
        await b.close()
asyncio.run(main())
