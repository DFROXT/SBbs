# main.py → Render.com pe 100% deploy hoga (no Flask)
import re
import asyncio
from telethon import TelegramClient
from http.server import HTTPServer, BaseHTTPRequestHandler
import os
from datetime import datetime

BOT_TOKEN = "8547089575:AAHDuePuITvn3VyTro7NakLwwWYm8J2RbCA"
GROUP_ID = -1002297972850
client = TelegramClient('web', 2040, '1b844a1cdc9ac2d2831853fc4a5d0b15')

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/' or self.path == '/index.html':
            total_msg, total_cc, app_count, ch_count = asyncio.run(scrape())
            now = datetime.now().strftime("%d %b %Y %I:%M %p")
            html = f"""
            <center>
            <h1 style="color:#00ff00">CC SCRAPER LIVE BY WHITE</h1>
            <h2 style="color:#ff00ff">━━━━━━━━━━━━━━━━━━━━━━━━━━━━</h2>
            <p><b>Last Update:</b> {now}</p>
            <p>Total Messages: <b>{total_msg:,}</b></p>
            <p>Total CC Found: <b>{total_cc}</b></p>
            <p>APPROVED: <b>{app_count}</b></p>
            <p>CHARGED: <b>{ch_count}</b></p>
            <br>
            <a href="/approved"><button style="padding:15px;background:#00ff00;color:black;font-size:18px">Download APPROVED.txt</button></a>
            <br><br>
            <a href="/charged"><button style="padding:15px;background:#ff00ff;color:black;font-size:18px">Download CHARGED.txt</button></a>
            <h3>SCRAPPED BY (_-:WHITE :-_)</h3>
            </center>
            """
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(html.encode())

        elif self.path == '/approved':
            self.send_response(200)
            self.send_header('Content-type', 'text/plain')
            self.send_header('Content-Disposition', 'attachment; filename="APPROVED.txt"')
            self.end_headers()
            with open("APPROVED.txt", "rb") as f:
                self.wfile.write(f.read())

        elif self.path == '/charged':
            self.send_response(200)
            self.send_header('Content-type', 'text/plain')
            self.send_header('Content-Disposition', 'attachment; filename="CHARGED.txt"')
            self.end_headers()
            with open("CHARGED.txt", "rb") as f:
                self.wfile.write(f.read())

async def scrape():
    await client.start(bot_token=BOT_TOKEN)
    total_msg = approved = charged = 0
    app_list = []
    ch_list = []

    async for msg in client.iter_messages(GROUP_ID, limit=None):
        total_msg += 1
        if msg.message:
            text = msg.message.lower()
            cards = re.findall(r'(\d{15,16})\|(\d{1,2})\|(\d{2,4})\|(\d{3,4})', msg.message)
            for c in cards:
                cc = "|".join(c)
                line = cc + "  SCRAPPED BY (_-:WHITE :-_)"
                if line.split()[0] not in [x.split()[0] for x in app_list+ch_list]:
                    if any(k in text for k in ["approved","live","auth","cvv","success"]):
                        app_list.append(line); approved += 1
                    elif "charged" in text:
                        ch_list.append(line); charged += 1

    open("APPROVED.txt","w").write("\n".join(app_list))
    open("CHARGED.txt","w").write("\n".join(ch_list))
    return total_msg, approved+charged, approved, charged

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    print(f"Server live on port {port}")
    HTTPServer(("", port), Handler).serve_forever()
