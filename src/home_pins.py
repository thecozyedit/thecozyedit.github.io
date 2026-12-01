import asyncio, pins2 as P
from playwright.async_api import async_playwright
HP = {
 'W001': (P.style_c, dict(bg="#F3E6D3", card="#A3262A", ink="#4A1B16", kick="#FFD98A", kicker="who are you shopping for?",
          h1="Christmas gift ideas <em>for everyone on your list</em>", size=92,
          icons=[("Her", "candle"), ("Him", "socks"), ("Mom", "frame"), ("Homebodies", "book"), ("Coffee lovers", "mug"), ("Always cold", "blanket")])),
 'W002': (P.style_b, dict(bg="#DCE6EE", band="#9DB5C8", ink="#22364A", acc="#B4483F", obj=P.obj_gift,
          h1="Christmas gift guide <em>2026</em>", hand="pick who you're shopping for",
          items=["Gifts for her", "Gifts for him", "Gifts for mom", "Gifts for homebodies", "Gifts for coffee lovers"])),
 'W003': (P.style_a, dict(bg="#5B3A55", ink="#F6EBE3", acc="#F2C27B", bar="#472C42", shade="#4E3149", scene=P.scene_nook,
          h1="Cozy gift ideas<br><em>for everyone</em>", size=136, sub="Gift guides for her, him, mom, homebodies and anyone who's always cold.", note="start here ↓", notetop=640)),
}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for pid,(fn,c) in HP.items():
            pg = await b.new_page(viewport={"width":1000,"height":1500})
            open(f"/home/claude/pd/{pid}.html","w").write(f"<html><head><style>{P.FONTS}</style></head><body>{fn(c)}</body></html>")
            await pg.goto(f"file:///home/claude/pd/{pid}.html"); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"/home/claude/pd/out/{pid}.png"); await pg.close()
        await b.close()
asyncio.run(main())
