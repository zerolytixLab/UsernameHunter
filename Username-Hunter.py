import os
import requests
import time
import sys
from datetime import datetime
from colorama import Fore, Style, init

init(autoreset=True)

# Hacking Colors
R, G, C, Y, M, W = Fore.RED+Style.BRIGHT, Fore.GREEN+Style.BRIGHT, Fore.CYAN+Style.BRIGHT, Fore.YELLOW+Style.BRIGHT, Fore.MAGENTA+Style.BRIGHT, Fore.WHITE+Style.BRIGHT

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

# ============== PLATFORMS CATEGORIES ==============

# COMMON PLATFORMS (Daily use - 25 platforms)
COMMON_PLATFORMS = [
    ("Instagram", "https://www.instagram.com/{}"),
    ("TikTok", "https://www.tiktok.com/@{}"),
    ("Twitter (X)", "https://twitter.com/{}"),
    ("GitHub", "https://github.com/{}"),
    ("YouTube", "https://www.youtube.com/@{}"),
    ("Reddit", "https://www.reddit.com/user/{}"),
    ("Facebook", "https://www.facebook.com/{}"),
    ("Telegram", "https://t.me/{}"),
    ("Snapchat", "https://www.snapchat.com/add/{}"),
    ("Twitch", "https://www.twitch.tv/{}"),
    ("Pinterest", "https://www.pinterest.com/{}"),
    ("Spotify", "https://open.spotify.com/user/{}"),
    ("Steam", "https://steamcommunity.com/id/{}"),
    ("Medium", "https://medium.com/@{}"),
    ("Discord", "https://discord.com/users/{}"),
    ("LinkedIn", "https://www.linkedin.com/in/{}"),
    ("Threads", "https://www.threads.net/@{}"),
    ("Bluesky", "https://bsky.app/profile/{}"),
    ("WhatsApp", "https://wa.me/{}"),
    ("Signal", "https://signal.me/#p/{}"),
    ("Quora", "https://www.quora.com/profile/{}"),
    ("Tumblr", "https://{}.tumblr.com"),
    ("WordPress", "https://{}.wordpress.com"),
    ("Linktree", "https://linktr.ee/{}"),
    ("Patreon", "https://www.patreon.com/{}"),
]

# UNCOMMON PLATFORMS (Niche/Coding/Gaming - 25 platforms)
UNCOMMON_PLATFORMS = [
    ("TryHackMe", "https://tryhackme.com/p/{}"),
    ("HackTheBox", "https://www.hackthebox.eu/profile/{}"),
    ("Chess.com", "https://www.chess.com/member/{}"),
    ("Lichess", "https://lichess.org/@/{}"),
    ("CodePen", "https://codepen.io/{}"),
    ("Replit", "https://replit.com/@{}"),
    ("GitLab", "https://gitlab.com/{}"),
    ("Bitbucket", "https://bitbucket.org/{}"),
    ("HackerOne", "https://hackerone.com/{}"),
    ("Bugcrowd", "https://bugcrowd.com/{}"),
    ("DeviantArt", "https://www.deviantart.com/{}"),
    ("Behance", "https://www.behance.net/{}"),
    ("Dribbble", "https://dribbble.com/{}"),
    ("SoundCloud", "https://soundcloud.com/{}"),
    ("Bandcamp", "https://bandcamp.com/{}"),
    ("Goodreads", "https://www.goodreads.com/{}"),
    ("Wattpad", "https://www.wattpad.com/user/{}"),
    ("OnlyFans", "https://onlyfans.com/{}"),
    ("Fiverr", "https://www.fiverr.com/{}"),
    ("CashApp", "https://cash.app/${}"),
    ("Venmo", "https://venmo.com/{}"),
    ("Keybase", "https://keybase.io/{}"),
    ("About.me", "https://about.me/{}"),
    ("Ko-fi", "https://ko-fi.com/{}"),
    ("BuyMeACoffee", "https://buymeacoffee.com/{}"),
]

# ALL PLATFORMS COMBINED
ALL_PLATFORMS = COMMON_PLATFORMS + UNCOMMON_PLATFORMS

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def banner():
    print(R + r"""
▒███████▒▓█████  ██▀███   ▒█████   ██▓   ▓██   ██▓▄▄▄█████▓ ██▓▒██   ██▒
▒ ▒ ▒ ▄▀░▓█   ▀ ▓██ ▒ ██▒▒██▒  ██▒▓██▒   ▒██  ██▒▓  ██▒ ▓▒▓██▒▒▒ █ █ ▒░
░ ▒ ▄▀▒░ ▒███   ▓██ ░▄█ ▒▒██░  ██▒▒██░     ▒██ ██░▒ ▓██░ ▒░▒██▒░░  █    ░
  ▄▀▒   ░▒▓█  ▄ ▒██▀▀█▄  ▒██   ██░▒██░     ░ ▐██▓░░ ▓██▓ ░ ░██░ ░ █ █ ▒ 
▒███████▒░▒████▒░██▓ ▒██▒░ ████▓▒░░██████▒ ░ ██▒▓░  ▒██▒ ░ ░██░▒██▒ ▒██▒
░▒▒ ▓░▒░▒░░ ▒░ ░░ ▒▓ ░▒▓░░ ▒░▒░▒░ ░ ▒░▓  ░  ██▒▒▒   ▒ ░░   ░▓  ▒▒ ░ ░▓ ░
░░▒ ▒ ░ ▒ ░ ░  ░  ░▒ ░ ▒░  ░ ▒ ▒░ ░ ░ ▒  ░▓██ ░▒░     ░      ▒ ░░░   ░▒ ░
░ ░ ░ ░ ░   ░      ░░   ░ ░ ░ ░ ▒    ░ ░   ▒ ▒ ░░    ░        ▒ ░ ░   ░  
  ░ ░        ░  ░   ░          ░ ░      ░  ░░ ░                ░   ░   ░  
░                                          ░ ░                          
    """)
    print(C + "        𝖸𝗈𝗎𝖳𝗎𝖻𝖾 | 𝖨𝗇𝗌𝗍𝖺𝗀𝗋𝖺𝗆 | 𝖳𝗂𝗄𝖳𝗈𝗄 | 𝖦𝗂𝗍𝖧𝗎𝖻 | 𝖳𝗐𝗂𝗍𝗍𝖾𝗋 𝖷 :@zerolytix")
    print(M + "="*80)
    print(Y + "    🔥 BUG-FREE ULTIMATE EDITION v4.0 | NO CHROME ERRORS 🔥")
    print(M + "="*80 + "\n")

# ============== SUGGEST ALTERNATIVE USERNAMES ==============
def suggest_alternative_usernames(taken_username):
    print(f"\n{Y}[💡] Username '{taken_username}' is TAKEN!")
    print(f"{W}Here are some alternative suggestions:")
    
    suggestions = []
    
    # Add numbers
    for num in ['123', '007', '01', '99', '2024', '69']:
        suggestions.append(taken_username + num)
    
    # Add underscores
    suggestions.append(taken_username + "_")
    suggestions.append("_" + taken_username)
    suggestions.append(taken_username + "_official")
    suggestions.append("real_" + taken_username)
    
    # Add dots
    suggestions.append(taken_username + ".")
    suggestions.append(taken_username.replace("", ".")[1:-1])
    
    # Case variations
    suggestions.append(taken_username.capitalize())
    suggestions.append(taken_username.upper())
    
    # Add common suffixes
    suffixes = ['yt', 'tv', 'live', 'hub', 'world', 'zone']
    for suffix in suffixes:
        suggestions.append(taken_username + suffix)
    
    # Remove duplicates
    suggestions = list(dict.fromkeys(suggestions))[:15]
    
    for i, name in enumerate(suggestions, 1):
        print(f"    {W}{i}. {G}{name}")
    
    return suggestions

# ============== SCAN FUNCTION ==============
def scan_username(username, platforms, scan_name):
    print(f"\n{Y}[!] SCANNING: {scan_name}")
    print(M + "-"*60)
    
    results = []
    taken_platforms = []
    avail_platforms = []
    error_platforms = []
    
    total = len(platforms)
    current = 0
    
    for plat, link in platforms:
        current += 1
        url = link.format(username)
        
        # Progress indicator
        progress = int((current/total)*50)
        bar = "█" * progress + "░" * (50-progress)
        print(f"\r{Y}[{bar}] {current}/{total} - Checking {plat}...", end="", flush=True)
        
        try:
            r = requests.get(url, headers=HEADERS, timeout=5, allow_redirects=True)
            
            if r.status_code == 200:
                status = "TAKEN"
                taken_platforms.append((plat, url))
                color = R
            elif r.status_code == 404:
                status = "AVAILABLE"
                avail_platforms.append((plat, url))
                color = G
            else:
                status = f"CODE {r.status_code}"
                color = Y
            
            log = f"{color}[{status}] {plat}: {url}"
            results.append(log)
            
        except requests.exceptions.Timeout:
            log = f"{Y}[TIMEOUT] {plat}: {url}"
            results.append(log)
            error_platforms.append(plat)
            
        except requests.exceptions.ConnectionError:
            log = f"{Y}[CONN ERR] {plat}: {url}"
            results.append(log)
            error_platforms.append(plat)
            
        except Exception as e:
            log = f"{Y}[ERROR] {plat}: {url}"
            results.append(log)
            error_platforms.append(plat)
    
    print()  # New line after progress bar
    print(M + "-"*60)
    
    # Summary
    print(f"\n{G}[✓] SCAN COMPLETE!")
    print(f"    {R}TAKEN: {len(taken_platforms)}")
    print(f"    {G}AVAILABLE: {len(avail_platforms)}")
    print(f"    {Y}ERRORS: {len(error_platforms)}")
    
    return results, taken_platforms, avail_platforms

# ============== DISPLAY RESULTS NICELY ==============
def display_results(results, taken_platforms, avail_platforms):
    print(f"\n{M}{'='*60}")
    print(f"{Y}📋 DETAILED RESULTS")
    print(f"{M}{'='*60}")
    
    if taken_platforms:
        print(f"\n{R}🔴 TAKEN PLATFORMS ({len(taken_platforms)}):")
        for plat, url in taken_platforms[:20]:
            print(f"    {R}• {plat}: {C}{url}")
        if len(taken_platforms) > 20:
            print(f"    {Y}... and {len(taken_platforms)-20} more")
    
    if avail_platforms:
        print(f"\n{G}🟢 AVAILABLE PLATFORMS ({len(avail_platforms)}):")
        for plat, url in avail_platforms[:10]:
            print(f"    {G}• {plat}: {C}{url}")
    
    return taken_platforms, avail_platforms

# ============== SAVE RESULTS ==============
def save_results(username, results, taken_platforms, avail_platforms):
    filename = f"ZeroHunter_{username}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("="*60 + "\n")
        f.write(f"ZERO HUNTER X REPORT\n")
        f.write(f"Target: {username}\n")
        f.write(f"Date: {datetime.now()}\n")
        f.write("="*60 + "\n\n")
        
        f.write(f"TAKEN PLATFORMS ({len(taken_platforms)}):\n")
        for plat, url in taken_platforms:
            f.write(f"  [TAKEN] {plat}: {url}\n")
        
        f.write(f"\nAVAILABLE PLATFORMS ({len(avail_platforms)}):\n")
        for plat, url in avail_platforms:
            f.write(f"  [AVAIL] {plat}: {url}\n")
        
        f.write("\n" + "="*60 + "\n")
        f.write("YouTube: @zerolytix\n")
    
    print(f"\n{G}[✓] Results saved to: {filename}")
    return filename

# ============== MAIN MENU ==============
def main():
    while True:
        clear()
        banner()
        
        print(f"{Y}┌──[ ZERO HUNTER X - BUG FREE EDITION ]")
        print(f"{Y}├──[ SCANNING MODES ]")
        print(f"{Y}├──{C}1. {W}Scan on COMMON platforms only (Fast - 25 sites)")
        print(f"{Y}├──{C}2. {W}Scan on UNCOMMON platforms only (25 sites)")
        print(f"{Y}├──{C}3. {W}Scan on ALL platforms (Complete - 50 sites)")
        print(f"{Y}├──{C}4. {W}Username Suggestion Mode (If username taken)")
        print(f"{Y}├──{C}5. {W}Batch Scan (Multiple usernames from file)")
        print(f"{Y}├──{C}6. {W}Exit")
        print(f"{M}{'='*60}")
        
        choice = input(f"\n{W}Select option ➤ {G}").strip()
        
        # OPTION 1: Common Platforms
        if choice == '1':
            user = input(f"\n{W}Enter username to scan ➤ {G}").strip()
            if not user:
                print(f"{R}Username cannot be empty!")
                time.sleep(1)
                continue
            
            results, taken, avail = scan_username(user, COMMON_PLATFORMS, "COMMON PLATFORMS SCAN")
            display_results(results, taken, avail)
            
            # Show suggestions if username taken on many platforms
            if len(taken) > 5:
                print(f"\n{Y}[!] Username is taken on {len(taken)} common platforms!")
                suggest = input(f"{W}Want alternative username suggestions? (y/n): {C}").lower()
                if suggest == 'y':
                    suggest_alternative_usernames(user)
            
            save = input(f"\n{W}Save results to file? (y/n): {C}").lower()
            if save == 'y':
                save_results(user, results, taken, avail)
        
        # OPTION 2: Uncommon Platforms
        elif choice == '2':
            user = input(f"\n{W}Enter username to scan ➤ {G}").strip()
            if not user:
                print(f"{R}Username cannot be empty!")
                time.sleep(1)
                continue
            
            results, taken, avail = scan_username(user, UNCOMMON_PLATFORMS, "UNCOMMON PLATFORMS SCAN")
            display_results(results, taken, avail)
            
            save = input(f"\n{W}Save results to file? (y/n): {C}").lower()
            if save == 'y':
                save_results(user, results, taken, avail)
        
        # OPTION 3: All Platforms
        elif choice == '3':
            user = input(f"\n{W}Enter username to scan ➤ {G}").strip()
            if not user:
                print(f"{R}Username cannot be empty!")
                time.sleep(1)
                continue
            
            print(f"\n{Y}[!] This will scan ALL {len(ALL_PLATFORMS)} platforms")
            confirm = input(f"{W}Continue? (y/n): {C}").lower()
            if confirm != 'y':
                continue
            
            results, taken, avail = scan_username(user, ALL_PLATFORMS, "FULL PLATFORM SCAN")
            display_results(results, taken, avail)
            
            # Suggest alternatives if username is taken
            if len(taken) > 0:
                print(f"\n{Y}[!] Username found on {len(taken)} platforms!")
                suggest = input(f"{W}Want alternative username suggestions? (y/n): {C}").lower()
                if suggest == 'y':
                    suggest_alternative_usernames(user)
            
            save = input(f"\n{W}Save results to file? (y/n): {C}").lower()
            if save == 'y':
                save_results(user, results, taken, avail)
        
        # OPTION 4: Username Suggestion Mode
        elif choice == '4':
            print(f"\n{Y}[💡] USERNAME SUGGESTION MODE")
            print(f"{W}Enter a username that is TAKEN, and I'll suggest alternatives")
            taken_user = input(f"\n{W}Enter taken username ➤ {G}").strip()
            if taken_user:
                suggest_alternative_usernames(taken_user)
            else:
                print(f"{R}Please enter a username!")
        
        # OPTION 5: Batch Scan
        elif choice == '5':
            print(f"\n{Y}[📁] BATCH SCAN MODE")
            print(f"{W}Create a file named 'usernames.txt' with one username per line")
            input(f"{C}Press Enter to continue...")
            
            try:
                with open('usernames.txt', 'r') as f:
                    usernames = [line.strip() for line in f if line.strip()]
                
                print(f"{G}[✓] Found {len(usernames)} usernames to scan")
                
                for username in usernames:
                    print(f"\n{M}{'='*50}")
                    print(f"{Y}Scanning: {C}{username}")
                    print(f"{M}{'='*50}")
                    
                    results, taken, avail = scan_username(username, COMMON_PLATFORMS, f"Batch scan for {username}")
                    save_results(username, results, taken, avail)
                    
                    time.sleep(1)
                
                print(f"\n{G}[✓] Batch scan complete! All results saved.")
                
            except FileNotFoundError:
                print(f"{R}[!] usernames.txt file not found!")
                print(f"{W}Create the file first with usernames (one per line)")
        
        # OPTION 6: Exit
        elif choice == '6':
            print(f"\n{R}[!] Thanks for using ZERO HUNTER X!")
            print(f"{G}YouTube: @zerolytix")
            print(f"{C}Happy Hunting! 🔥")
            sys.exit()
        
        else:
            print(f"{R}Invalid option! Choose 1-6")
        
        input(f"\n{C}Press Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(R + "\n\n[!] Force Closed - Happy Hunting!")
        sys.exit()
