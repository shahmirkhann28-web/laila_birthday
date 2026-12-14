# -*- coding: utf-8 -*-
"""
LAILA SAMI (LAILOGAI) - Sweet 16 Birthday Surprise Website
Run this file with: python laila_birthday.py

Requirements:
- Python 3 (no pip packages needed)
- A web browser
- Internet connection only for the decorative Google Fonts
"""

from http.server import BaseHTTPRequestHandler, HTTPServer
import threading
import webbrowser
from pathlib import Path
import mimetypes
import re
from urllib.parse import unquote, urlparse

# Images folder: first try the folder visible in your VS Code screenshot,
# then try an "images" folder beside this Python file.
IMAGE_DIR_CANDIDATES = [
    Path.home() / "Desktop" / "python practice" / "laila-birthday" / "images",
    Path(__file__).resolve().parent / "images",
]
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp"}

HTML = "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"UTF-8\">\n<meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\n<title>Midnight Maroon Birthday Celebration</title>\n<style>\n@import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Playfair+Display:wght@500;600;700&family=Poppins:wght@300;400;500;600;700&display=swap');\n:root{--wine:#260914;--wine2:#3b1020;--gold:#e8c18a;--gold2:#bd8a4a;--cream:#fff0dc}\n*{box-sizing:border-box}\nbody{margin:0;background:#10060b;color:var(--cream);font-family:Poppins,sans-serif;overflow-x:hidden}\nbody:before{content:\"\";position:fixed;inset:0;z-index:-3;background:radial-gradient(ellipse at 50% 25%,#4a1728 0%,#260914 42%,#10060b 100%)}\nbody:after{content:\"\";position:fixed;inset:0;z-index:-2;opacity:.18;pointer-events:none;background-image:radial-gradient(#f4d5a4 1px,transparent 1px);background-size:38px 38px}\n#sparkles{position:fixed;inset:0;pointer-events:none;z-index:8;overflow:hidden}\n.spark{position:absolute;width:3px;height:3px;border-radius:50%;background:#f8d99f;box-shadow:0 0 10px 3px #dca45b;animation:twinkle 2.6s infinite ease-in-out}\n@keyframes twinkle{0%,100%{opacity:.15;transform:scale(.5)}50%{opacity:1;transform:scale(1.5)}}\n.page{display:none;min-height:100vh;padding:30px 18px 50px;position:relative;overflow:hidden}\n.page.active{display:flex;align-items:center;justify-content:center;animation:pageIn .75s ease both}\n@keyframes pageIn{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}\n.panel{width:min(850px,100%);position:relative;text-align:center;padding:48px 28px;border:1px solid rgba(225,181,119,.42);border-radius:28px;background:linear-gradient(145deg,rgba(64,17,34,.86),rgba(20,7,13,.93));box-shadow:0 25px 90px #0009,inset 0 0 45px #9b5b3314;backdrop-filter:blur(8px)}\n.panel:before{content:\"\";position:absolute;inset:10px;border:1px solid rgba(225,181,119,.17);border-radius:20px;pointer-events:none}\n.kicker{letter-spacing:5px;text-transform:uppercase;color:#dcb77f;font-size:11px;font-weight:600}\nh1{font:clamp(55px,10vw,100px)/1.04 \"Great Vibes\",cursive;color:#f6d9aa;text-shadow:0 0 14px #e8b66c66,0 5px 22px #000; margin:18px 0 4px}\n.name{font:clamp(27px,5vw,42px) \"Playfair Display\",serif;color:#f0c98d;letter-spacing:2px;text-shadow:0 0 20px #d99c4d55;margin:12px 0}\n.lead{max-width:560px;margin:16px auto 25px;color:#f3dfd0;font-size:14px;line-height:1.9;font-weight:300}\n.goldline{width:110px;height:1px;margin:20px auto;background:linear-gradient(90deg,transparent,#e8c18a,transparent)}\nbutton{font-family:Poppins,sans-serif;cursor:pointer;border:1px solid #d7ad70;color:#fbe8ca;background:linear-gradient(120deg,#6a2639,#32101e);padding:13px 25px;border-radius:999px;letter-spacing:1px;font-size:12px;font-weight:600;box-shadow:0 8px 24px #0007,0 0 18px #c28b4a22;transition:.25s;margin:6px}\nbutton:hover{transform:translateY(-3px);box-shadow:0 12px 30px #0009,0 0 25px #e2b46b66;background:linear-gradient(120deg,#8a354a,#421426)}\nbutton.secondary{background:transparent;border-color:#9e744b;color:#e5c59a}\n.music{position:fixed;right:16px;top:16px;z-index:20;border-radius:50%;width:48px;height:48px;padding:0;font-size:18px}\n.teddy{font-size:76px;filter:drop-shadow(0 12px 12px #0008);animation:teddyBounce 2.8s ease-in-out infinite;display:inline-block}\n@keyframes teddyBounce{0%,100%{transform:translateY(0) rotate(-3deg)}50%{transform:translateY(-12px) rotate(3deg)}}\n.float-balloon{position:fixed;bottom:-130px;width:48px;height:62px;border-radius:50% 50% 46% 46%;z-index:2;opacity:.88;animation:floatUp linear forwards;cursor:pointer;box-shadow:inset -8px -8px 15px #0004,inset 7px 5px 12px #fff3}\n.float-balloon:after{content:\"\";position:absolute;width:1px;height:55px;background:#d6b58a;top:60px;left:50%}\n@keyframes floatUp{to{transform:translateY(-125vh) rotate(14deg);opacity:.1}}\n.pop{animation:pop .22s ease forwards!important}\n@keyframes pop{to{transform:scale(1.8);opacity:0;filter:blur(5px)}}\n.confetti{position:fixed;top:-15px;width:8px;height:13px;z-index:30;pointer-events:none;animation:fall 3.6s linear forwards}\n@keyframes fall{to{transform:translateY(110vh) rotate(780deg);opacity:.1}}\n.gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(125px,1fr));gap:14px;margin:24px auto;max-width:650px}\n.photo{height:155px;border:1px solid #b88955;border-radius:16px;background:linear-gradient(145deg,#5a2637,#1c0a12);display:flex;align-items:center;justify-content:center;color:#e9c18b;font-size:12px;overflow:hidden;box-shadow:0 12px 25px #0006}\n.photo img{width:100%;height:100%;object-fit:cover}\n.game-area{max-width:570px;margin:20px auto;padding:18px;border:1px solid #9b7049;border-radius:20px;background:#170810;position:relative;overflow:hidden;min-height:230px}\n.game-balloon{position:absolute;bottom:-85px;width:48px;height:62px;border-radius:50%;cursor:pointer;box-shadow:inset -8px -8px 15px #0004,inset 7px 5px 12px #fff4;animation:gameRise 5s linear forwards}\n@keyframes gameRise{to{transform:translateY(-330px);opacity:.3}}\n.game-balloon:after{content:\"\";position:absolute;left:50%;top:60px;width:1px;height:30px;background:#d9b98d}\n.score{color:#f3cd91;font-weight:600}\n.cake{font-size:110px;filter:drop-shadow(0 12px 15px #0009);display:inline-block;position:relative}\n.knife{font-size:60px;position:absolute;left:-110px;top:30px;opacity:0;transform:rotate(-35deg)}\n.cake.cut .knife{animation:knifeCut 1.4s ease forwards}\n@keyframes knifeCut{0%{left:-100px;opacity:0}25%{opacity:1}75%{left:52%;top:90px;transform:rotate(20deg)}100%{left:52%;top:90px;opacity:0}}\n.slice{display:inline-block;opacity:0;transform:translateX(0)}\n.cake.cut .slice{animation:sliceOut 1.2s 1s ease forwards}\n@keyframes sliceOut{to{opacity:1;transform:translateX(45px) rotate(12deg)}}\n.gift{font-size:105px;display:inline-block;cursor:pointer;filter:drop-shadow(0 14px 18px #0008);transition:.3s}\n.gift.open{animation:giftOpen .7s forwards}\n@keyframes giftOpen{50%{transform:rotate(-12deg) scale(1.15)}100%{transform:rotate(12deg) scale(.7);opacity:.2}}\n.message-pop{display:none;margin:16px auto;padding:16px;max-width:420px;border:1px solid #bd925b;border-radius:16px;background:#3b1423;color:#f9dfb5;line-height:1.8}\n.message-pop.show{display:block;animation:pageIn .5s ease}\n.firework{position:fixed;z-index:35;pointer-events:none;width:6px;height:6px;border-radius:50%;animation:burst 1.1s ease-out forwards}\n@keyframes burst{from{box-shadow:0 0 0 0 currentColor;opacity:1}to{box-shadow:0 -65px 0 2px currentColor,55px -35px 0 1px currentColor,60px 25px 0 2px currentColor,0 65px 0 1px currentColor,-55px 35px 0 2px currentColor,-60px -25px 0 1px currentColor;opacity:0;transform:scale(.4)}}\n.footer-note{font-size:10px;color:#b99583;margin-top:25px;letter-spacing:1px}\n@media(max-width:520px){.panel{padding:42px 18px}.lead{font-size:13px}.page{padding:18px 12px 35px}.teddy{font-size:62px}}\n</style>\n</head>\n<body>\n<div id=\"sparkles\"></div>\n<button class=\"music\" id=\"musicBtn\" title=\"Play birthday tune\">♫</button>\n<audio id=\"song\" loop></audio>\n<section class=\"page active\" id=\"p1\"><div class=\"panel\">\n<div class=\"kicker\">A SPECIAL DAY • A BEAUTIFUL SOUL • ENDLESS SMILES</div>\n<div class=\"teddy\">🧸</div>\n<h1>Happy 16th Birthday</h1><div class=\"name\">LAILA SAMI</div><div style=\"color:#e8c18a;font:italic 19px 'Playfair Display',serif;margin-top:4px\">Our Lailogai • Sweet 16</div>\n<div class=\"goldline\"></div>\n<p class=\"lead\">Today is all about you, Lailogai! May your 16th birthday sparkle with laughter, sweet surprises, beautiful memories and all the happiness your heart can hold.</p>\n<button onclick=\"go(2)\">LET THE MAGIC BEGIN ✨</button>\n<div class=\"footer-note\">MADE WITH LOVE FOR LAILA SAMI</div>\n</div></section>\n<section class=\"page\" id=\"p2\"><div class=\"panel\">\n<div class=\"kicker\">A little note from the heart</div><h1>For Our Birthday Star</h1>\n<div class=\"name\">Keep Shining, Lailogai</div>\n<p class=\"lead\">Dear Laila, you are one of a kind. May every new day bring you reasons to smile, dreams to chase and lovely memories to treasure. Keep being your kind, bright and wonderful self. You deserve so much happiness. Happy 16th birthday! 💗</p>\n<div class=\"teddy\">🧸🌹</div><div class=\"goldline\"></div>\n<button class=\"secondary\" onclick=\"go(1)\">BACK</button><button onclick=\"go(3)\">NEXT: MEMORIES →</button>\n</div></section>\n<section class=\"page\" id=\"p3\"><div class=\"panel\">\n<div class=\"kicker\">Little moments • forever memories</div><h1>Memory Lane</h1><p class=\"lead\">A few lovely moments waiting to be filled with your favourite pictures.</p>\n<div class=\"gallery\">\n<div class=\"photo\">Add laila_photo1.jpg</div><div class=\"photo\">Add laila_photo2.jpg</div><div class=\"photo\">Add laila_photo3.jpg</div><div class=\"photo\">Add laila_photo4.jpg</div><div class=\"photo\">Add laila_photo5.jpg</div><div class=\"photo\">Add laila_photo6.jpg</div>\n</div>\n<button class=\"secondary\" onclick=\"go(2)\">BACK</button><button onclick=\"go(4)\">NEXT: PLAY A GAME →</button>\n</div></section>\n<section class=\"page\" id=\"p4\"><div class=\"panel\">\n<div class=\"kicker\">A tiny birthday challenge</div><h1>Pop the Party!</h1><p class=\"lead\">Tap as many balloons as you can before the time runs out. Ready, birthday star?</p>\n<div class=\"score\">Score: <span id=\"score\">0</span> &nbsp; • &nbsp; Time: <span id=\"time\">20</span>s</div>\n<div class=\"game-area\" id=\"gameArea\"><div style=\"color:#c9a27b;font-size:12px;padding-top:75px\" id=\"gameHint\">Press “Start Game” and pop the balloons!</div></div>\n<button onclick=\"startGame()\">START GAME 🎈</button><br>\n<button class=\"secondary\" onclick=\"go(3)\">BACK</button><button onclick=\"go(5)\">NEXT: CAKE TIME →</button>\n</div></section>\n<section class=\"page\" id=\"p5\"><div class=\"panel\">\n<div class=\"kicker\">Make a wish • cut the cake</div><h1>Cake Time!</h1><p class=\"lead\">One big wish, one beautiful cake, and a whole lot of celebration.</p>\n<div class=\"cake\" id=\"cake\"><span class=\"knife\">🔪</span>🎂<span class=\"slice\">🍰</span></div>\n<div><button onclick=\"cutCake()\">CUT THE CAKE ✨</button></div>\n<div id=\"cakeText\" class=\"message-pop\">The sweetest wishes for the sweetest soul! 💖</div>\n<button class=\"secondary\" onclick=\"go(4)\">BACK</button><button onclick=\"go(6)\">NEXT: A LITTLE GIFT →</button>\n</div></section>\n<section class=\"page\" id=\"p6\"><div class=\"panel\">\n<div class=\"kicker\">A little box of happiness</div><h1>Something For You</h1>\n<p class=\"lead\">Every birthday deserves a little magic. Tap your gift, Lailogai, and open a little bundle of wishes made just for you!</p>\n<div class=\"gift\" id=\"gift\" onclick=\"openGift()\">🎁</div>\n<div id=\"giftMsg\" class=\"message-pop\">A little gift for a truly special birthday star! May your life always be wrapped in happiness, kindness, laughter and beautiful surprises. Keep this smile shining, Lailogai! 💝</div>\n<br><button class=\"secondary\" onclick=\"go(5)\">BACK</button><button onclick=\"go(7)\">FINAL SURPRISE →</button>\n</div></section>\n<section class=\"page\" id=\"p7\"><div class=\"panel\">\n<div class=\"kicker\">The celebration is all yours</div><div class=\"teddy\">🧸🎈</div>\n<h1>Happy Birthday!</h1><div class=\"name\">LAILA SAMI • 16</div>\n<div class=\"goldline\"></div><p class=\"lead\">Happy 16th Birthday, Lailogai! May Allah bless you with good health, a peaceful heart, endless happiness and success in everything you do. May He protect your smile, guide your steps and make your beautiful dreams come true. Keep shining, keep smiling and always believe in yourself. Lots of love and duas! ✨</p>\n<button onclick=\"celebrate()\">LET'S CELEBRATE 🎉</button><br><button class=\"secondary\" onclick=\"go(1)\">START AGAIN ↺</button>\n</div></section>\n<script>\nconst pages=[...document.querySelectorAll('.page')];let gameTimer=null,spawnTimer=null,score=0,timeLeft=20;\nfunction go(n){pages.forEach(p=>p.classList.remove('active'));document.getElementById('p'+n).classList.add('active');window.scrollTo({top:0,behavior:'smooth'});if(n===7)celebrate(false);if(n!==4)stopGame();}\nfunction burstConfetti(count=90){const colors=['#e8c18a','#f5dfb8','#9f405a','#d58a66','#fff0dc'];for(let i=0;i<count;i++){let e=document.createElement('i');e.className='confetti';e.style.left=Math.random()*100+'vw';e.style.background=colors[i%colors.length];e.style.animationDuration=(2.2+Math.random()*2.2)+'s';e.style.animationDelay=(Math.random()*.7)+'s';document.body.appendChild(e);setTimeout(()=>e.remove(),5200)}}\nfunction balloons(count=12){const colors=['#8c2947','#b34d61','#d3a05f','#6b243b','#e4b77c'];for(let i=0;i<count;i++){let b=document.createElement('div');b.className='float-balloon';b.style.left=Math.random()*95+'vw';b.style.background=colors[i%colors.length];b.style.animationDuration=(7+Math.random()*7)+'s';b.style.animationDelay=(Math.random()*2)+'s';b.onclick=()=>{b.classList.add('pop');burstConfetti(8);setTimeout(()=>b.remove(),250)};document.body.appendChild(b);setTimeout(()=>b.remove(),16000)}}\nfunction celebrate(full=true){if(full){burstConfetti(160);for(let i=0;i<7;i++)setTimeout(()=>firework(),i*250)}balloons(full?20:7)}\nfunction firework(){let f=document.createElement('div');f.className='firework';f.style.left=(15+Math.random()*70)+'vw';f.style.top=(15+Math.random()*55)+'vh';f.style.color=['#f1c27d','#df7890','#fff0cf'][Math.floor(Math.random()*3)];document.body.appendChild(f);setTimeout(()=>f.remove(),1300)}\nfunction cutCake(){let c=document.getElementById('cake');c.classList.remove('cut');void c.offsetWidth;c.classList.add('cut');document.getElementById('cakeText').classList.add('show');burstConfetti(70);balloons(8)}\nfunction openGift(){let g=document.getElementById('gift');g.classList.add('open');document.getElementById('giftMsg').classList.add('show');burstConfetti(55)}\nfunction startGame(){stopGame();score=0;timeLeft=20;document.getElementById('score').textContent=score;document.getElementById('time').textContent=timeLeft;document.getElementById('gameHint').style.display='none';const area=document.getElementById('gameArea');area.querySelectorAll('.game-balloon').forEach(x=>x.remove());spawnTimer=setInterval(()=>{let b=document.createElement('div');b.className='game-balloon';b.style.left=(Math.random()*88)+'%';b.style.background=['#8c2947','#b34d61','#d3a05f','#e4b77c'][Math.floor(Math.random()*4)];area.appendChild(b);b.onclick=()=>{score++;document.getElementById('score').textContent=score;b.classList.add('pop');setTimeout(()=>b.remove(),200)};setTimeout(()=>b.remove(),5100)},600);gameTimer=setInterval(()=>{timeLeft--;document.getElementById('time').textContent=timeLeft;if(timeLeft<=0){stopGame();document.getElementById('gameHint').style.display='block';document.getElementById('gameHint').textContent='Time is up! You popped '+score+' balloons. Amazing! 🎉';burstConfetti(45)}},1000)}\nfunction stopGame(){clearInterval(gameTimer);clearInterval(spawnTimer);gameTimer=spawnTimer=null}\nconst audio=document.getElementById('song');let audioCtx=null,playing=false,melodyTimer=null;const notes=[523,659,784,659,698,784,880,784,659,784,880,988,880,784,698,659,587,659,698,784,880,784,698,659,784,880,988,1046,988,880,784,698];let noteIndex=0;\nfunction playNote(freq,duration=.34){if(!audioCtx)audioCtx=new (window.AudioContext||window.webkitAudioContext)();let osc=audioCtx.createOscillator(),gain=audioCtx.createGain();osc.type='triangle';osc.frequency.value=freq;gain.gain.setValueAtTime(.0001,audioCtx.currentTime);gain.gain.exponentialRampToValueAtTime(.085,audioCtx.currentTime+.025);gain.gain.exponentialRampToValueAtTime(.0001,audioCtx.currentTime+duration);osc.connect(gain);gain.connect(audioCtx.destination);osc.start();osc.stop(audioCtx.currentTime+duration+.03)}\nfunction toggleMusic(){const btn=document.getElementById('musicBtn');if(!playing){audioCtx=audioCtx||new (window.AudioContext||window.webkitAudioContext)();audioCtx.resume();playing=true;btn.textContent='Ⅱ';playNote(notes[noteIndex++%notes.length]);melodyTimer=setInterval(()=>{playNote(notes[noteIndex++%notes.length],.28);if(noteIndex%4===0)playNote(notes[(noteIndex+4)%notes.length]/2,.42)},245)}else{playing=false;btn.textContent='♫';clearInterval(melodyTimer)}}\ndocument.getElementById('musicBtn').addEventListener('click',toggleMusic);\nfor(let i=0;i<38;i++){let s=document.createElement('i');s.className='spark';s.style.left=Math.random()*100+'%';s.style.top=Math.random()*100+'%';s.style.animationDelay=Math.random()*3+'s';document.getElementById('sparkles').appendChild(s)}\nsetInterval(()=>{if(Math.random()>.35)balloons(1)},2600);\n</script>\n</body></html>"

class BirthdayHandler(BaseHTTPRequestHandler):
    def get_image_dir(self):
        for folder in IMAGE_DIR_CANDIDATES:
            if folder.is_dir():
                return folder
        return IMAGE_DIR_CANDIDATES[0]

    def do_GET(self):
        parsed_path = urlparse(self.path)
        if parsed_path.path.startswith("/images/"):
            filename = unquote(parsed_path.path[len("/images/"):])
            # Only serve a file directly inside the selected images folder.
            if not filename or Path(filename).name != filename:
                self.send_error(404)
                return
            image_path = self.get_image_dir() / filename
            if not image_path.is_file() or image_path.suffix.lower() not in IMAGE_EXTENSIONS:
                self.send_error(404)
                return
            content_type = mimetypes.guess_type(str(image_path))[0] or "application/octet-stream"
            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            with image_path.open("rb") as image_file:
                self.wfile.write(image_file.read())
            return

        image_dir = self.get_image_dir()
        image_files = sorted(
            [p for p in image_dir.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS],
            key=lambda p: p.name.lower()
        ) if image_dir.is_dir() else []

        if image_files:
            photo_cards = []
            for image_file in image_files:
                safe_name = image_file.name.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")
                from urllib.parse import quote
                image_url = "/images/" + quote(image_file.name)
                photo_cards.append(
                    f'<div class="photo"><img src="{image_url}" alt="{safe_name}" '
                    f'onclick="window.open(this.src, \'_blank\')" style="cursor:zoom-in"></div>'
                )
            gallery_html = "\\n".join(photo_cards)
        else:
            gallery_html = (
                '<div class="photo">Images not found</div>'
                '<div class="photo">Add pictures to images folder</div>'
            )

        page_html = HTML
        gallery_pattern = re.compile(
            r'<div class="gallery">.*?</div>\n<button class="secondary" onclick="go\(2\)">',
            re.DOTALL
        )
        replacement = '<div class="gallery">\n' + gallery_html + '\n</div>\n<button class="secondary" onclick="go(2)">'
        page_html, count = gallery_pattern.subn(lambda _m: replacement, page_html, count=1)

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(page_html.encode("utf-8"))

    def log_message(self, format, *args):
        pass

def main():
    host = "127.0.0.1"
    port = 8000
    server = HTTPServer((host, port), BirthdayHandler)
    url = f"http://{host}:{port}"
    print("\\nLaila's Sweet 16 Birthday Website is running!")
    print("If the browser does not open automatically, visit:", url)
    print("Press Ctrl+C in this window to stop the website.\\n")
    threading.Timer(1.0, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\\nWebsite stopped.")
    finally:
        server.server_close()

if __name__ == "__main__":
    main()
