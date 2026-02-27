import discord
import asyncio
import json
import os
import logging
import random
import sys
import aiohttp
from datetime import datetime, timedelta
from colorama import Fore, Style, init

# Optimization: Matikan log sampah
logging.getLogger('discord').setLevel(logging.CRITICAL)
init(autoreset=True)

CONFIG_FILE = 'config.json'
TOKEN_FILE = 'token.txt'
MSG_FILE = 'pesan.txt'
AUTHOR = "Arifin Code"

def load_config():
    if not os.path.exists(CONFIG_FILE):
        default = {
            "delay": 30, 
            "target_channels": [], 
            "multimedia": [], 
            "sleep_per_round": 3600,
            "use_webhook": False,
            "webhook_url": "",
            "use_autoclear": False
        }
        save_config(default)
        return default
    with open(CONFIG_FILE, 'r') as f: return json.load(f)

def save_config(config):
    with open(CONFIG_FILE, 'w') as f: json.dump(config, f, indent=4)

def load_tokens():
    if not os.path.exists(TOKEN_FILE): open(TOKEN_FILE, 'w').close(); return []
    with open(TOKEN_FILE, 'r') as f: return [line.strip() for line in f.readlines() if line.strip()]

def save_tokens(tokens):
    with open(TOKEN_FILE, 'w') as f: 
        for t in tokens: f.write(f"{t}\n")

async def send_to_webhook(url, title, description, color, thumbnail=None):
    if not url: return
    async with aiohttp.ClientSession() as session:
        embed = {
            "title": str(title),
            "description": str(description),
            "color": color,
            "timestamp": datetime.utcnow().isoformat(),
            "footer": {"text": f"GHOST PILOT V1 | Created by {AUTHOR}"},
            "thumbnail": {"url": thumbnail} if thumbnail else {}
        }
        payload = {"embeds": [embed]}
        try: 
            async with session.post(url, json=payload) as resp: pass
        except: pass

def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

class WebhookTester(discord.Client):
    def __init__(self, config, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.config = config

    async def on_ready(self):
        clear_screen()
        print(f"{Fore.BLUE}GHOST PILOT: Mengirim Test Webhook...{Style.RESET_ALL}")
        avatar = str(self.user.avatar.url) if self.user.avatar else None
        channels_str = "\n".join([f"• {c}" for c in self.config['target_channels']]) or "Kosong"
        
        info = (
            f"**Pilot Account:** {self.user}\n"
            f"**Developer:** {AUTHOR}\n"
            f"**Target Channels:**\n{channels_str}\n\n"
            f"**⚙️ Settings:**\n"
            f"• Delay: {self.config['delay']} detik\n"
            f"• Repeat: {self.config['sleep_per_round'] // 60} menit\n"
            f"• Auto-Clear: {'ON' if self.config['use_autoclear'] else 'OFF'}"
        )
        
        await send_to_webhook(self.config['webhook_url'], "🧪 TEST CONNECTION: GHOST PILOT", info, 15844367, avatar)
        print(f"{Fore.GREEN}Test Terkirim! Cek Discord.{Style.RESET_ALL}")
        await self.close()

class GhostPilot(discord.Client):
    def __init__(self, config, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.config = config

    async def on_ready(self):
        clear_screen()
        print(f"{Fore.RED}=== GHOST PILOT DISCORD V1 ACTIVE ==={Style.RESET_ALL}")
        print(f"Commander : {Fore.YELLOW}{self.user}{Style.RESET_ALL}")
        print(f"Creator   : {Fore.CYAN}{AUTHOR}{Style.RESET_ALL}\n")
        
        avatar = str(self.user.avatar.url) if self.user.avatar else None
        if self.config['use_webhook']:
            await send_to_webhook(self.config['webhook_url'], "🚀 GHOST PILOT DEPLOYED", f"Commander **{self.user}** is online.\nCreated by: **{AUTHOR}**", 3447003, avatar)

        while True:
            if not os.path.exists(MSG_FILE): break
            with open(MSG_FILE, 'r', encoding='utf-8') as f: pesan = f.read()
            for i, ch_id in enumerate(self.config['target_channels']):
                try:
                    channel = self.get_channel(int(ch_id))
                    if channel:
                        if self.config['use_autoclear']:
                            async for m in channel.history(limit=5):
                                if m.author == self.user: await m.delete(); break
                        
                        final_content = pesan + (" " * random.randint(1, 10))
                        await channel.send(content=final_content)
                        
                        if self.config['use_webhook']:
                            await send_to_webhook(self.config['webhook_url'], "✅ TARGET REACHED", f"**Account:** {self.user}\n**Channel:** #{channel.name}\n**Server:** {channel.guild.name}", 65280, avatar)
                        print(f"  {Fore.GREEN}[SUCCESS]{Style.RESET_ALL} Sent to #{channel.name}")
                    else: raise Exception("ID Invalid")
                except Exception as e:
                    if self.config['use_webhook']:
                        await send_to_webhook(self.config['webhook_url'], "❌ MISSION FAILED", f"**ID:** {ch_id}\n**Error:** {str(e)}", 16711680, avatar)
                    print(f"  {Fore.RED}[FAILED]{Style.RESET_ALL} ID {ch_id}")
                await asyncio.sleep(self.config['delay'])
            
            wait = self.config['sleep_per_round'] + random.randint(-60, 60)
            print(f"{Fore.YELLOW}Ghost mode: Waiting {wait//60}m for next round...{Style.RESET_ALL}")
            await asyncio.sleep(wait)

def dashboard():
    while True:
        config = load_config(); tokens = load_tokens(); clear_screen()
        print(f"{Fore.RED}██████╗ ██╗██╗     ██████╗ ████████╗")
        print(f"██╔══██╗██║██║    ██╔═══██╗╚══██╔══╝")
        print(f"██████╔╝██║██║    ██║   ██║   ██║   ")
        print(f"██╔═══╝ ██║██║    ██║   ██║   ██║   ")
        print(f"██║     ██║███████╗╚██████╔╝   ██║   ")
        print(f"╚═╝     ╚═╝╚══════╝ ╚═════╝    ╚═╝   {Style.RESET_ALL}")
        print(f"{Fore.CYAN}=== GHOST PILOT V1 | BY {AUTHOR} ==={Style.RESET_ALL}")
        print(f"1. Manage Tokens | 2. Manage Targets | 3. Multimedia")
        print(f"4. Edit Message  | 5. Timer Settings")
        print(f"6. {Fore.MAGENTA}PREMIUM FEATURES (WEBHOOK/GHOST MODE){Style.RESET_ALL}")
        print(f"------------------------------------------")
        print(f"7. {Fore.GREEN}LAUNCH PILOT (START){Style.RESET_ALL} | 8. AUDIT | 0. EXIT")
        
        p = input("\nSelect: ")
        if p == '6':
            while True:
                clear_screen(); config = load_config()
                print("--- PREMIUM FEATURES ---")
                print(f"1. Webhook Logs   : {'[ON]' if config['use_webhook'] else '[OFF]'}")
                print(f"2. Ghost Mode (Auto-Clear): {'[ON]' if config['use_autoclear'] else '[OFF]'}")
                print(f"3. Update Webhook URL")
                print(f"4. {Fore.YELLOW}🧪 TEST WEBHOOK{Style.RESET_ALL}")
                print("0. Back")
                sub = input("> ")
                if sub == '1': config['use_webhook'] = not config['use_webhook']
                elif sub == '2': config['use_autoclear'] = not config['use_autoclear']
                elif sub == '3': config['webhook_url'] = input("URL: ")
                elif sub == '4':
                    if config['webhook_url'] and tokens:
                        tester = WebhookTester(config=config)
                        tester.run(tokens[0])
                        input("\nDone. Press Enter...")
                    else: print("Error!"); input()
                elif sub == '0': save_config(config); break
                save_config(config)
        elif p == '7':
            if tokens and config['target_channels']: return config, tokens
            else: input("Incomplete data! Enter..."); continue
        elif p == '1':
            while True:
                clear_screen(); tokens = load_tokens()
                print("--- MANAGE TOKENS ---")
                for i, t in enumerate(tokens, 1): print(f"{i}. {t[:35]}...")
                s = input("\n1. Add | 2. Remove One | 0. Back: ")
                if s == '1':
                    t = input("Token: ").strip().replace('"','').replace("'","")
                    if t and t not in tokens: tokens.append(t); save_tokens(tokens)
                elif s == '2':
                    idx = int(input("Index: ")) - 1
                    if 0 <= idx < len(tokens): tokens.pop(idx); save_tokens(tokens)
                elif s == '0': break
        elif p == '2':
            while True:
                clear_screen(); config = load_config()
                print("--- TARGET CHANNELS ---")
                for i, c in enumerate(config['target_channels'], 1): print(f"{i}. {c}")
                s = input("\n1. Add | 2. Remove One | 0. Back: ")
                if s == '1':
                    cid = input("ID: ").strip()
                    if cid.isdigit() and cid not in config['target_channels']: config['target_channels'].append(cid); save_config(config)
                elif s == '2':
                    idx = int(input("Index: ")) - 1
                    if 0 <= idx < len(config['target_channels']): config['target_channels'].pop(idx); save_config(config)
                elif s == '0': break
        elif p == '4':
            m = input("Message: "); 
            with open(MSG_FILE, 'w', encoding='utf-8') as f: f.write(m)
        elif p == '5':
            config['delay'] = int(input("Delay (sec): "))
            config['sleep_per_round'] = int(input("Repeat (min): ")) * 60
            save_config(config)
        elif p == '8':
            clear_screen(); tokens = load_tokens()
            for i, tk in enumerate(tokens, 1):
                try: 
                    class Aud(discord.Client):
                        async def on_ready(self): self.st = f"ALIVE (@{self.user})"; await self.close()
                    a = Aud(); a.run(tk); print(f"Token {i}: {a.st}")
                except: print(f"Token {i}: DEAD")
            input("\nEnter...")
        elif p == '0': sys.exit()

if __name__ == "__main__":
    while True:
        try:
            conf, tks = dashboard()
            client = GhostPilot(config=conf)
            client.run(tks[0])
        except Exception as e: print(f"Session Closed: {e}"); input()
