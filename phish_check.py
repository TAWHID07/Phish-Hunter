#Developer: MD TAWHIDUL ISLAM TAMIM

import base64
import ipaddress
import json
import math
import os
import random
import re
import shutil
import signal
import socket
import ssl
import subprocess
import sys
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.parse import unquote, urljoin, urlsplit

MULTI_PART_TLDS = {
    "co.uk", "org.uk", "ac.uk", "gov.uk", "com.au", "net.au", "co.jp",
    "co.in", "net.in", "com.bd", "org.bd", "net.bd", "edu.bd", "gov.bd",
    "com.br", "co.za", "co.nz", "com.sg", "com.hk", "com.my",
}

TRUSTED_DOMAINS = {
    "google.com", "youtube.com", "youtu.be", "facebook.com", "fb.com", "fb.watch",
    "instagram.com", "whatsapp.com", "tiktok.com", "twitter.com", "x.com",
    "linkedin.com", "github.com", "microsoft.com", "apple.com", "amazon.com",
    "paypal.com", "netflix.com", "telegram.org", "t.me", "discord.com",
    "binance.com", "coinbase.com", "bkash.com", "nagad.com.bd", "rocket.com.bd",
    "upaybd.com", "dutchbanglabank.com", "bracbank.com", "snapsave.io",
}

CDN_PROVIDERS = (
    "akamai", "cloudflare", "fastly", "cloudfront", "edgekey",
    "edgesuite", "googleusercontent", "azureedge", "incapdns", "sucuri",
)

SHORTENERS = {
    "bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly", "is.gd", "buff.ly",
    "cutt.ly", "rb.gy", "shorturl.at", "lnkd.in", "rebrand.ly", "v.gd", "bl.ink",
}

DDNS_PROVIDERS = {
    "duckdns.org", "no-ip.com", "no-ip.org", "ddns.net", "hopto.org",
    "zapto.org", "dynu.net", "freedns.afraid.org", "servehttp.com",
}

FREE_HOSTING = {
    "vercel.app", "netlify.app", "pages.dev", "herokuapp.com", "firebaseapp.com",
    "web.app", "github.io", "gitlab.io", "glitch.me", "replit.app", "onrender.com",
    "workers.dev", "000webhostapp.com", "blogspot.com", "wordpress.com", "wixsite.com",
}

TUNNEL_DOMAINS = {
    "ngrok.io", "ngrok-free.app", "ngrok.app", "trycloudflare.com",
    "loca.lt", "serveo.net", "localhost.run", "bore.pub",
}

CLOUD_BUCKETS = {
    "s3.amazonaws.com", "storage.googleapis.com", "blob.core.windows.net",
    "r2.dev", "digitaloceanspaces.com", "backblazeb2.com",
}

WILDCARD_DNS = {"nip.io", "sslip.io", "xip.io", "traefik.me"}

SAFE_CDNS = (
    "googleapis.com", "gstatic.com", "cloudflare.com", "jsdelivr.net",
    "unpkg.com", "fontawesome.com", "bootstrapcdn.com", "github.githubassets.com",
    "fbcdn.net", "tiktokcdn.com", "akamaihd.net", "akamaized.net",
)

BRANDS = {
    "paypal", "google", "facebook", "apple", "microsoft", "amazon", "netflix",
    "instagram", "whatsapp", "telegram", "binance", "coinbase", "bkash",
    "nagad", "rocket", "upay", "dutchbangla", "bracbank", "islami", "citybank",
    "dropbox", "linkedin", "twitter", "tiktok", "snapchat", "steam", "discord",
}

FREE_ABUSED_TLDS = {
    "xyz", "top", "work", "click", "gq", "tk", "ml", "cf", "ga",
    "loan", "buzz", "surf", "rest", "icu", "cam", "cfd", "sbs", "quest",
}

SPOOF_CCTLDS = {"cc", "ws", "su", "pw", "to", "ly", "tk", "ml", "ga", "cf", "gq"}
FILE_EXT_TLDS = {"zip", "mov"}

ABUSED_REGISTRARS = {
    "namecheap", "porkbun", "dynadot", "nicenic", "eranet", "west263", "sav.com", "namesilo", "freenom",
}

FREE_CAS = {"let's encrypt", "zerossl", "buypass", "google trust services"}

AUTH_WORDS = {"login", "signin", "logon", "auth", "sso", "oauth", "session", "credential"}
VERIFY_WORDS = {"verify", "verification", "validate", "confirm", "recover", "restore", "reactivate"}
URGENCY_WORDS = {"suspend", "suspended", "locked", "unlock", "restricted", "expire", "expired", "urgent", "alert", "warning"}
FINANCE_WORDS = {"billing", "invoice", "payment", "refund", "wallet", "bank", "card", "kyc", "tax", "payout"}
OTP_WORDS = {"otp", "pin", "cvv", "passcode", "mfa", "2fa", "sms", "code"}
LURE_WORDS = {"bonus", "reward", "gift", "free", "winner", "claim", "promo", "offer", "giveaway", "cashback"}
SUPPORT_WORDS = {"security", "support", "helpdesk", "admin", "service", "official", "center", "portal"}
WEBMAIL_WORDS = {"webmail", "roundcube", "cpanel", "docusign", "sharepoint", "onedrive", "office365", "outlook"}
GEO_WORDS = {"bd", "bangladesh", "dhaka", "uk", "usa", "us", "in", "india", "pk", "global", "asia"}
ACTION_WORDS = {"login", "signin", "verify", "update", "unlock", "recover", "secure", "support", "help", "pay"}
BADGE_PREFIXES = ("ssl-", "https-", "safe-", "verified-", "trust-", "secure-", "official-")

DANGEROUS_EXTS = (".exe", ".apk", ".bat", ".cmd", ".scr", ".ps1", ".vbs", ".jar", ".msi", ".com", ".pif")
SMUGGLE_EXTS = (".iso", ".img", ".dmg", ".cab", ".hta", ".lnk", ".vhd", ".vhdx", ".wsf", ".js")
PHISH_GATES = ("gate.php", "post.php", "send.php", "submit.php", "next.php", "login.php", "verify.php", "action.php")

CYRILLIC_CONFUSABLES = {c for c in "аеіјорсухАЕІЈОРСУХ" if ord(c) > 127}
GREEK_CONFUSABLES = {c for c in "αβεζηικμνορτυχωΑΒΕΖΗΙΚΜΝΟΡΤΥΧ" if ord(c) > 127}
INVISIBLE_CHARS = {"\u200b", "\u200c", "\u200d", "\ufeff", "\u2060"}

QWERTY_ADJ = {
    "a": "qwsz", "b": "vghn", "c": "xdfv", "d": "serfcx", "e": "wsdr", "f": "drtgvc",
    "g": "ftyhbv", "h": "gyujnb", "i": "ujko", "j": "huikmn", "k": "jiolm", "l": "kop",
    "m": "njk", "n": "bhjm", "o": "iklp", "p": "ol", "q": "wa", "r": "edft",
    "s": "awedxz", "t": "rfgy", "u": "yhji", "v": "cfgb", "w": "qase", "x": "zsdc",
    "y": "tghu", "z": "asx",
}

TOKEN_RE = re.compile(r"[a-z0-9]+")
EXTRACT_URL_RE = re.compile(r"https?://[^\s<>\"']+", re.I)
HEX_IP_RE = re.compile(r"^(?:0x[0-9a-f]+|0x[0-9a-f]{1,2}(?:\.0x[0-9a-f]{1,2}){3})$")
OCTAL_IP_RE = re.compile(r"^0[0-7]+(?:\.0[0-7]+){3}$")
INT_IP_RE = re.compile(r"^\d{8,10}$")
SHORTHAND_IP_RE = re.compile(r"^\d{1,3}(?:\.\d{1,5}){1,2}$")
REDIRECT_RE = re.compile(r"(?:^|&)(?:redirect|url|next|dest|destination|return|redir|target|goto|continue)=https?://", re.I)
UUID_RE = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", re.I)
BASE64_RE = re.compile(r"(?:[A-Za-z0-9+/]{16,}={1,2})")
EMAIL_RE = re.compile(r"[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}", re.I)
HEX_STR_RE = re.compile(r"\b[0-9a-f]{10,}\b")
CONSONANT_CLUSTER_RE = re.compile(r"[bcdfghjklmnpqrstvwxyz]{5,}")
REPEAT_CHAR_RE = re.compile(r"(.)\1{2,}")
CRYPTO_ADDR_RE = re.compile(r"\b(?:bc1[a-z0-9]{25,39}|[13][a-km-zA-HJ-NP-Z1-9]{25,34}|0x[a-fA-F0-9]{40}|T[A-Za-z1-9]{33})\b")


def split_domain(host: str) -> tuple[str, str, str, str]:
    parts = [p for p in host.split(".") if p]
    if len(parts) <= 1:
        return "", host, host, ""
    last_two = ".".join(parts[-2:])
    if len(parts) >= 3 and last_two in MULTI_PART_TLDS:
        return ".".join(parts[:-3]), ".".join(parts[-3:]), parts[-3], last_two
    return ".".join(parts[:-2]), last_two, parts[-2], parts[-1]


def levenshtein(a: str, b: str) -> int:
    if len(a) < len(b):
        return levenshtein(b, a)
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a):
        curr = [i + 1]
        for j, cb in enumerate(b):
            curr.append(min(prev[j + 1] + 1, curr[j] + 1, prev[j] + (ca != cb)))
        prev = curr
    return prev[-1]


def is_transposition(a: str, b: str) -> bool:
    if len(a) != len(b) or a == b:
        return False
    diffs = [i for i in range(len(a)) if a[i] != b[i]]
    return len(diffs) == 2 and diffs[1] == diffs[0] + 1 and a[diffs[0]] == b[diffs[1]] and a[diffs[1]] == b[diffs[0]]


def is_qwerty_typo(word: str, brand: str) -> bool:
    if len(word) != len(brand) or word == brand:
        return False
    diffs = [(i, word[i], brand[i]) for i in range(len(word)) if word[i] != brand[i]]
    if len(diffs) == 1:
        _, cw, cb = diffs[0]
        return cw in QWERTY_ADJ.get(cb, "")
    return False


def is_bitsquat(word: str, brand: str) -> bool:
    if len(word) != len(brand) or word == brand:
        return False
    diffs = [(ord(word[i]), ord(brand[i])) for i in range(len(word)) if word[i] != brand[i]]
    if len(diffs) == 1:
        return (diffs[0][0] ^ diffs[0][1]) in {1, 2, 4, 8, 16, 32, 64}
    return False


def normalize_leet(text: str) -> str:
    return text.translate(str.maketrans({"0": "o", "1": "i", "3": "e", "4": "a", "5": "s", "7": "t", "@": "a", "$": "s"}))


def shannon_entropy(text: str) -> float:
    if not text:
        return 0.0
    n = len(text)
    return -sum((c / n) * math.log2(c / n) for c in Counter(text).values())


def doh_query(name: str, qtype: str) -> dict:
    url = f"https://dns.google/resolve?name={urllib.parse.quote(name)}&type={qtype}"
    req = urllib.request.Request(url, headers={"Accept": "application/dns-json", "User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            return json.loads(resp.read().decode("utf-8", errors="ignore"))
    except Exception:
        return {}


def rdap_query(domain: str) -> dict:
    url = f"https://rdap.org/domain/{urllib.parse.quote(domain)}"
    req = urllib.request.Request(url, headers={"Accept": "application/rdap+json", "User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=6) as resp:
            return json.loads(resp.read().decode("utf-8", errors="ignore"))
    except Exception:
        return {}


def parse_iso_date(val: str) -> datetime | None:
    try:
        dt = datetime.fromisoformat(val.replace("Z", "+00:00"))
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except Exception:
        return None


class PageInspector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.in_title = False
        self.in_script = False
        self.in_style = False
        self.scripts: list[str] = []
        self.external_scripts: list[str] = []
        self.forms: list[dict] = []
        self.current_form: dict | None = None
        self.all_inputs: list[dict] = []
        self.iframes: list[dict] = []
        self.links: list[str] = []
        self.images: list[str] = []
        self.stylesheets: list[str] = []
        self.favicons: list[str] = []
        self.meta_refresh = ""
        self.base_href = ""
        self.visible_text: list[str] = []
        self.raw_attrs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]):
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        for k, v in attr_map.items():
            self.raw_attrs.append(f"{k}={v}")

        if t == "title":
            self.in_title = True
        elif t == "script":
            self.in_script = True
            if attr_map.get("src"):
                self.external_scripts.append(attr_map["src"])
        elif t == "style":
            self.in_style = True
        elif t == "form":
            self.current_form = {"action": attr_map.get("action", ""), "method": attr_map.get("method", "get").lower(), "inputs": []}
            self.forms.append(self.current_form)
        elif t == "input":
            inp = {
                "type": attr_map.get("type", "text").lower(),
                "name": attr_map.get("name", "").lower(),
                "id": attr_map.get("id", "").lower(),
                "placeholder": attr_map.get("placeholder", "").lower(),
                "value": attr_map.get("value", ""),
                "autocomplete": attr_map.get("autocomplete", "").lower(),
            }
            self.all_inputs.append(inp)
            if self.current_form is not None:
                self.current_form["inputs"].append(inp)
        elif t == "iframe":
            self.iframes.append(attr_map)
        elif t == "a" and "href" in attr_map:
            self.links.append(attr_map["href"])
        elif t == "img" and attr_map.get("src"):
            self.images.append(attr_map["src"])
        elif t == "link":
            rel = attr_map.get("rel", "").lower()
            href = attr_map.get("href", "")
            if "icon" in rel and href:
                self.favicons.append(href)
            if "stylesheet" in rel and href:
                self.stylesheets.append(href)
        elif t == "meta":
            if attr_map.get("http-equiv", "").lower() == "refresh":
                self.meta_refresh = attr_map.get("content", "")
        elif t == "base" and attr_map.get("href"):
            self.base_href = attr_map["href"]

    def handle_endtag(self, tag: str):
        t = tag.lower()
        if t == "title":
            self.in_title = False
        elif t == "script":
            self.in_script = False
        elif t == "style":
            self.in_style = False
        elif t == "form":
            self.current_form = None

    def handle_data(self, data: str):
        if self.in_title:
            self.title += data
        elif self.in_script:
            self.scripts.append(data)
        elif not self.in_style:
            stripped = data.strip()
            if stripped:
                self.visible_text.append(stripped)


class NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def analyze_url(raw_url: str) -> dict:
    reasons: list[tuple[int, str]] = []
    add = lambda pts, msg: reasons.append((pts, msg))

    # ========================================================================
    # 1. URL EXTRACTION, STRUCTURE, PROTOCOL, PORT & IP CHECKS [001 - 035]
    # ========================================================================
    cleaned_input = raw_url.strip()
    if not cleaned_input:
        raise ValueError("Empty URL")

    url_match = EXTRACT_URL_RE.search(cleaned_input)
    if url_match:
        url = url_match.group(0).rstrip(".,);]")
    else:
        url = cleaned_input.lstrip("^ \t\r\n")

    if any(ch in url for ch in ("\t", "\r", "\n")):
        add(10, "[001] Control characters in URL")

    lower_raw = url.lower()
    if lower_raw.startswith(("javascript:", "data:", "vbscript:", "file:", "blob:")):
        add(40, f"[002] Dangerous non-HTTP scheme ({lower_raw.split(':', 1)[0]}:)")

    if lower_raw.startswith("data:text/html"):
        add(35, "[003] Data URI HTML payload embedded in URL")
        if "base64," in lower_raw:
            try:
                b64_part = url.split("base64,", 1)[1]
                decoded_html = base64.b64decode(b64_part + "===").decode("utf-8", errors="ignore").lower()
                if "password" in decoded_html or "<form" in decoded_html:
                    add(30, "[004] Decoded Data URI contains hidden login form")
            except Exception:
                pass

    has_scheme = "://" in url
    if has_scheme:
        raw_scheme = url.split("://", 1)[0]
        if raw_scheme != raw_scheme.lower() and raw_scheme != raw_scheme.upper():
            add(10, f"[005] Mixed-case scheme obfuscation ({raw_scheme}://)")

    if re.match(r"^https?:/(?!/)", lower_raw) or re.match(r"^https?:///", lower_raw):
        add(15, "[006] Malformed slashes after protocol scheme")

    target = url if has_scheme else f"https://{url}"
    p = urlsplit(target)
    scheme = p.scheme.lower()

    if has_scheme and scheme == "http":
        add(10, "[007] Unencrypted HTTP connection (no HTTPS)")

    try:
        port = p.port
    except ValueError:
        port = None
        add(20, "[008] Invalid or malformed port number")

    if port and port not in {80, 443}:
        add(15, f"[009] Non-standard port used (:{port})")

    if port in {8080, 8443, 8000, 8888, 3128, 5000, 3000}:
        add(10, f"[010] Development/proxy port exposed (:{port})")

    if port and port > 10000:
        add(15, f"[011] High ephemeral port used (:{port})")

    if port in {1337, 2024, 2025, 2026, 3333, 4444, 5555, 6666, 7777, 9001, 9999}:
        add(20, f"[012] Suspicious/backdoor port number (:{port})")

    if (scheme == "http" and port == 443) or (scheme == "https" and port == 80):
        add(15, f"[013] Scheme and port mismatch ({scheme} on :{port})")

    if "http://" in p.path.lower() or "https://" in p.path.lower() or "http" in p.fragment.lower():
        add(15, "[014] Embedded URL scheme inside path or fragment")

    raw_host = p.hostname or ""
    host = raw_host.rstrip(".").lower()
    if not host and not lower_raw.startswith("data:"):
        raise ValueError("Invalid URL")

    if raw_host.endswith("."):
        add(10, "[015] Trailing dot FQDN notation used")

    if raw_host and raw_host != raw_host.lower() and raw_host != raw_host.upper():
        add(10, "[016] Mixed-case hostname obfuscation")

    if "@" in p.netloc:
        add(30, "[017] '@' symbol in authority hides true destination")

    if p.netloc.count("@") > 1:
        add(15, "[018] Multiple '@' symbols in authority")

    if p.username or p.password:
        add(20, "[019] Embedded credentials in URL authority")

    if "\\" in url:
        add(20, "[020] Backslash '\\' found in URL")

    is_ip = False
    if host:
        try:
            ip_obj = ipaddress.ip_address(host)
            is_ip = True
            if ip_obj.version == 4:
                add(25, "[021] Raw IPv4 address used instead of domain")
            else:
                add(25, "[022] Raw IPv6 address used instead of domain")
            if "::ffff:" in host:
                add(20, "[023] IPv4-mapped IPv6 address used")
            if ip_obj.is_private or ip_obj.is_loopback or ip_obj.is_link_local or ip_obj.is_reserved:
                add(20, "[024] Private, loopback, or reserved IP address")
        except ValueError:
            pass

    if not is_ip and HEX_IP_RE.match(host):
        is_ip = True
        add(30, "[025] Hexadecimal IP address obfuscation")

    if not is_ip and OCTAL_IP_RE.match(host):
        is_ip = True
        add(30, "[026] Octal IP address obfuscation")

    if not is_ip and INT_IP_RE.match(host):
        is_ip = True
        add(30, "[027] Integer/DWORD IP address obfuscation")

    if not is_ip and SHORTHAND_IP_RE.match(host):
        is_ip = True
        add(30, "[028] Shorthand/incomplete IPv4 address notation")

    if len(target) > 95:
        add(10, f"[029] Long URL ({len(target)} chars)")

    if len(target) > 180:
        add(15, "[030] Extremely long URL (> 180 chars) used for screen evasion")

    if len(host) > 45:
        add(10, f"[031] Unusually long hostname ({len(host)} chars)")

    if len(p.path) > 75:
        add(10, "[032] Unusually long URL path")

    if len(p.query) > 80:
        add(10, "[033] Unusually long query string")

    if ".." in host or ".." in p.path:
        add(15, "[034] Consecutive dots '..' in hostname or path")

    if url.count("%20") >= 3 or url.count(" ") >= 2:
        add(15, "[035] Space padding (%20) used to hide real host")

    # ========================================================================
    # 2. DOMAIN, HOSTING, IDN & BRAND SPOOFING CHECKS [036 - 095]
    # ========================================================================
    subs, main_dom, brand_lbl, tld = split_domain(host) if (host and not is_ip) else ("", host, "", "")
    sub_list = [s for s in subs.split(".") if s]
    non_www_subs = [s for s in sub_list if s != "www"]
    path_parts = [seg for seg in p.path.split("/") if seg]
    query_pairs = urllib.parse.parse_qsl(p.query, keep_blank_values=True)
    decoded_url = unquote(url)
    is_shared_platform = main_dom in FREE_HOSTING
    is_trusted_site = main_dom in TRUSTED_DOMAINS and "@" not in p.netloc

    if host and not is_ip:
        labels = [lbl for lbl in host.split(".") if lbl]

        if any(len(lbl) > 25 for lbl in labels):
            add(10, "[036] Overly long individual domain label (> 25 chars)")

        if len(subs) > 35:
            add(15, f"[037] Excessively long subdomain chain ({len(subs)} chars)")

        if len(non_www_subs) == 2 and not is_trusted_site:
            add(10, f"[038] Multiple subdomains ({subs})")

        if len(non_www_subs) >= 3 and not is_trusted_site:
            add(20, f"[039] Deep subdomain nesting ({len(non_www_subs)} levels)")

        if sum(1 for s in non_www_subs if len(s) == 1) >= 2:
            add(15, "[040] Multiple single-character subdomains")

        if any(s.isdigit() and len(s) >= 3 for s in non_www_subs):
            add(15, "[041] Numeric-only subdomain used for campaign tracking")

        if host.count("-") >= 3:
            add(10, f"[042] Excessive hyphens in hostname ({host.count('-')})")

        if any("--" in lbl and not lbl.startswith("xn--") for lbl in labels):
            add(15, "[043] Consecutive hyphens '--' in non-Punycode label")

        if any(lbl.startswith("-") or lbl.endswith("-") for lbl in labels):
            add(15, "[044] Leading or trailing hyphen in domain label")

        if "_" in host:
            add(15, "[045] Underscore '_' in hostname (non-standard DNS)")

        if any(lbl.startswith(("www-", "ww1", "ww2", "www1", "www2")) for lbl in labels):
            add(20, "[046] Deceptive 'www' variant in domain label")

        if any(s in {"http", "https", "com", "org", "net", "gov", "edu"} for s in non_www_subs):
            add(20, "[047] Protocol or TLD keyword disguised as subdomain")

        if subs and any(f"{b}.com" in subs or f"{b}.net" in subs or f"{b}.org" in subs for b in BRANDS):
            add(30, "[048] Full brand domain embedded inside subdomain")

        if tld in FREE_ABUSED_TLDS:
            add(15, f"[049] High-abuse TLD (.{tld})")

        if tld in FILE_EXT_TLDS:
            add(20, f"[050] File-extension-mimicking TLD (.{tld})")

        if tld in SPOOF_CCTLDS and not is_trusted_site:
            add(10, f"[051] Frequently abused country-code TLD (.{tld})")

        if main_dom in DDNS_PROVIDERS:
            add(20, f"[052] Dynamic DNS provider domain ({main_dom})")

        if main_dom in FREE_HOSTING:
            add(5, f"[053] Free static/app hosting platform ({main_dom})")

        if main_dom in TUNNEL_DOMAINS:
            add(25, f"[054] Temporary tunneling domain ({main_dom})")

        if any(host.endswith(b) for b in CLOUD_BUCKETS):
            add(20, "[055] Public cloud storage bucket hosting URL")

        if main_dom in SHORTENERS or host in SHORTENERS:
            add(15, f"[056] URL shortener service ({main_dom})")

        if (main_dom in SHORTENERS or host in SHORTENERS) and any(s in f"{p.path}{p.query}".lower() for s in SHORTENERS):
            add(20, "[057] Chained URL shorteners detected")

        if main_dom in WILDCARD_DNS:
            add(25, f"[058] Wildcard IP-to-DNS service ({main_dom})")

        # IDN & Homograph [059 - 068]
        if "xn--" in host:
            add(30, "[059] Punycode IDN label (xn--) detected")

        if host.count("xn--") >= 2:
            add(15, "[060] Multiple Punycode labels in hostname")

        scripts = {unicodedata.name(c, "").split()[0] for c in host if c.isalpha() and unicodedata.name(c, "")}
        if "LATIN" in scripts and len(scripts) > 1:
            add(30, "[061] Mixed scripts (e.g., Latin + Cyrillic) in hostname")

        if any(ord(c) > 127 for c in host):
            add(25, "[062] Non-ASCII Unicode characters in hostname")

        if any(c in CYRILLIC_CONFUSABLES for c in host):
            add(25, "[063] Cyrillic homoglyph characters in hostname")

        if any(c in GREEK_CONFUSABLES for c in host):
            add(25, "[064] Greek homoglyph characters in hostname")

        if any(c in url for c in ("．", "／", "：", "＠", "‐", "‑", "‒", "–", "—")):
            add(25, "[065] Unicode look-alike punctuation in URL")

        if any(c in url for c in INVISIBLE_CHARS):
            add(30, "[066] Invisible zero-width Unicode characters in URL")

        if "\u202e" in url or "\u202d" in url:
            add(35, "[067] Unicode Right-to-Left text direction override")

        if any(ord(c) > 127 for c in f"{p.path}{p.query}"):
            add(10, "[068] Non-ASCII Unicode characters in path or query")

        # Brand Impersonation & Typosquatting [069 - 085]
        if not is_trusted_site:
            sub_tokens = set(TOKEN_RE.findall(subs))
            host_tokens = set(TOKEN_RE.findall(brand_lbl))

            for b in BRANDS:
                if b != brand_lbl and b in sub_tokens:
                    add(30, f"[069] Brand '{b}' spoofed in subdomain")
                    break

            for b in BRANDS:
                if b != brand_lbl and "-" in brand_lbl and b in host_tokens:
                    add(25, f"[070] Brand '{b}' combined with hyphen in main domain")
                    break

            for b in BRANDS:
                if b != brand_lbl and len(b) >= 4 and b in brand_lbl and "-" not in brand_lbl:
                    add(25, f"[071] Brand '{b}' embedded inside domain '{brand_lbl}'")
                    break

            for b in BRANDS:
                if b != brand_lbl and b in set(TOKEN_RE.findall(p.path.lower())):
                    add(20, f"[072] Brand '{b}' referenced in URL path")
                    break

            for b in BRANDS:
                if b != brand_lbl and b in set(TOKEN_RE.findall(p.query.lower())):
                    add(15, f"[073] Brand '{b}' referenced in query parameters")
                    break

            if brand_lbl not in BRANDS and len(brand_lbl) >= 5:
                for b in BRANDS:
                    if len(b) >= 5 and abs(len(brand_lbl) - len(b)) <= 1 and levenshtein(brand_lbl, b) == 1:
                        add(25, f"[074] Typosquatting '{b}' as '{brand_lbl}' (1-edit distance)")
                        break

            if brand_lbl not in BRANDS and len(brand_lbl) >= 5:
                for b in BRANDS:
                    if is_transposition(brand_lbl, b):
                        add(25, f"[075] Transposition typosquatting '{b}' as '{brand_lbl}'")
                        break

            de_leeted = normalize_leet(brand_lbl)
            if brand_lbl not in BRANDS and de_leeted in BRANDS:
                add(30, f"[076] Leet-speak brand spoofing '{de_leeted}' as '{brand_lbl}'")

            if brand_lbl not in BRANDS:
                for b in BRANDS:
                    if brand_lbl == f"{b}s" or brand_lbl == f"{b}{b[-1]}":
                        add(20, f"[077] Plural/doubled-letter brand variant '{brand_lbl}'")
                        break

            if brand_lbl not in BRANDS and any(is_qwerty_typo(brand_lbl, b) for b in BRANDS):
                add(25, f"[078] Keyboard-proximity typosquatting in '{brand_lbl}'")

            if brand_lbl not in BRANDS and any(is_bitsquat(brand_lbl, b) for b in BRANDS):
                add(25, f"[079] Bit-squatting domain variant '{brand_lbl}'")

            if any(b in host_tokens for b in BRANDS) and (host_tokens & GEO_WORDS) and brand_lbl not in BRANDS:
                add(25, f"[080] Geo-targeted brand combo-squatting ({brand_lbl})")

            if any(b in host_tokens for b in BRANDS) and (host_tokens & ACTION_WORDS) and brand_lbl not in BRANDS:
                add(25, f"[081] Action-verb brand combo-squatting ({brand_lbl})")

            ascii_norm = brand_lbl.replace("rn", "m").replace("vv", "w").replace("cl", "d")
            if brand_lbl not in BRANDS and ascii_norm in BRANDS:
                add(25, f"[082] ASCII glyph spoofing ('{brand_lbl}' mimics '{ascii_norm}')")

            no_vowel_lbl = re.sub(r"[aeiou]", "", brand_lbl)
            if brand_lbl not in BRANDS and len(no_vowel_lbl) >= 3:
                for b in BRANDS:
                    if len(b) >= 5 and re.sub(r"[aeiou]", "", b) == no_vowel_lbl and abs(len(b) - len(brand_lbl)) <= 2:
                        add(20, f"[083] Vowel-omitted brand variant '{brand_lbl}' for '{b}'")
                        break

            mentioned = {b for b in BRANDS if b in f"{host}{p.path}{p.query}".lower()}
            if len(mentioned) >= 2:
                add(25, f"[084] Multiple brands combined in URL ({', '.join(sorted(mentioned)[:3])})")

        # Lexical & Entropy [085 - 095]
        if not is_trusted_site:
            if brand_lbl not in BRANDS and len(brand_lbl) >= 9 and shannon_entropy(brand_lbl) >= 3.4:
                add(15, f"[085] High-entropy random domain ({brand_lbl})")

            vowels = sum(1 for c in brand_lbl if c in "aeiou")
            if brand_lbl not in BRANDS and len(brand_lbl) >= 8 and (vowels / len(brand_lbl)) < 0.15:
                add(15, f"[086] Abnormally low vowel ratio in domain ({brand_lbl})")

            if brand_lbl not in BRANDS and CONSONANT_CLUSTER_RE.search(brand_lbl):
                add(15, f"[087] Long consonant cluster in domain ({brand_lbl})")

            if any(c.isdigit() for c in brand_lbl) and brand_lbl not in BRANDS:
                add(15, f"[088] Digits mixed into main domain ({brand_lbl})")

            digit_count = sum(1 for c in host if c.isdigit())
            if len(host) >= 6 and (digit_count / len(host)) > 0.30 and not is_shared_platform:
                add(15, "[089] High percentage of digits (> 30%) in hostname")

        if HEX_STR_RE.search(f"{subs} {p.path}".lower()) and not is_trusted_site:
            add(10, "[090] Long hexadecimal token in subdomain or path")

        if UUID_RE.search(f"{subs}{p.path}") and not is_trusted_site:
            add(10, "[091] UUID/GUID string embedded in URL structure")

        if BASE64_RE.search(f"{p.path}{p.query}") and not is_trusted_site:
            add(15, "[092] Base64-encoded payload detected in URL")

        if REPEAT_CHAR_RE.search(brand_lbl) and not is_trusted_site:
            add(10, f"[093] Repeated character sequence in domain ({brand_lbl})")

        if any(yr in brand_lbl for yr in ("2023", "2024", "2025", "2026", "2027")) and not is_trusted_site:
            add(15, f"[094] Year stamp embedded in domain ({brand_lbl})")

        if port and port not in {80, 443} and any(b in url.lower() for b in BRANDS):
            add(25, "[095] Non-standard port combined with brand name")

    # ========================================================================
    # 3. KEYWORDS, PATH, QUERY & ENCODING CHECKS [096 - 130]
    # ========================================================================
    full_tokens = set(TOKEN_RE.findall(f"{host} {p.path} {p.query}".lower()))
    kw_categories = 0

    if not is_trusted_site:
        if full_tokens & AUTH_WORDS:
            add(10, "[096] Authentication/login lure keywords found")
            kw_categories += 1

        if full_tokens & VERIFY_WORDS:
            add(10, "[097] Account verification/recovery keywords found")
            kw_categories += 1

        if full_tokens & URGENCY_WORDS:
            add(15, "[098] Urgency or account-suspension threat keywords found")
            kw_categories += 1

        if full_tokens & FINANCE_WORDS:
            add(10, "[099] Financial/banking/billing keywords found")
            kw_categories += 1

        if full_tokens & OTP_WORDS:
            add(15, "[100] OTP/PIN/2FA credential lure keywords found")
            kw_categories += 1

        if full_tokens & LURE_WORDS:
            add(15, "[101] Prize, bonus, or free giveaway lure keywords found")
            kw_categories += 1

        if full_tokens & SUPPORT_WORDS:
            add(10, "[102] Support/security portal keywords found")
            kw_categories += 1

        if kw_categories >= 3:
            add(15, "[103] Multiple phishing lure categories combined in one URL")

        if any(host.startswith(pref) or f".{pref}" in host for pref in BADGE_PREFIXES):
            add(20, "[104] False security/trust prefix used in hostname")

        if full_tokens & WEBMAIL_WORDS:
            add(15, "[105] Webmail or cloud document lure keywords found")

    decoded_query = unquote(p.query)
    if REDIRECT_RE.search(decoded_query) and not is_trusted_site:
        add(20, "[106] Open redirect URL parameter in query")

    if "//" in p.path:
        add(15, "[107] Double slash '//' in URL path")

    if "../" in decoded_url or "..\\" in decoded_url:
        add(20, "[108] Directory traversal sequence '../' in URL")

    if url.count("%") >= 5 and not is_trusted_site:
        add(15, f"[109] Excessive URL percent-encoding ({url.count('%')} sequences)")

    if "%25" in lower_raw:
        add(20, "[110] Double URL encoding (%25) used to evade filters")

    if "%" in p.netloc:
        add(25, "[111] Percent-encoded characters inside hostname")

    if "%2e" in lower_raw or "%2f" in lower_raw:
        add(20, "[112] URL-encoded dot (%2e) or slash (%2f) obfuscation")

    if any(seq in lower_raw for seq in ("%00", "%0d", "%0a")):
        add(25, "[113] Null byte or CRLF header injection sequence in URL")

    if EMAIL_RE.search(f"{decoded_query} {unquote(p.fragment)}") and not is_trusted_site:
        add(20, "[114] Pre-filled email address in query or fragment")

    lower_path = p.path.lower()
    if lower_path.endswith(DANGEROUS_EXTS):
        add(30, "[115] Direct executable or mobile app (.apk/.exe) download")

    if lower_path.endswith(SMUGGLE_EXTS):
        add(25, "[116] Disk image or script-container download (.iso/.img/.hta)")

    if re.search(r"\.(?:pdf|doc|docx|xls|xlsx|jpg|png|txt|zip)\.(?:exe|apk|bat|cmd|scr|js|vbs|hta)$", lower_path):
        add(35, "[117] Double file extension masquerading malware payload")

    if any(lower_path.endswith(g) for g in PHISH_GATES) and not is_trusted_site:
        add(15, "[118] Common phishing-kit form handler script (.php)")

    q_keys = [k.lower() for k, _ in query_pairs]
    if len(q_keys) != len(set(q_keys)) and not is_trusted_site:
        add(15, "[119] Query parameter pollution (duplicate parameter names)")

    if len(query_pairs) >= 6 and not is_trusted_site:
        add(10, f"[120] Excessive query parameters ({len(query_pairs)} params)")

    if len(path_parts) >= 5 and not is_trusted_site:
        add(10, f"[121] Deep URL path hierarchy ({len(path_parts)} levels)")

    if ";" in p.path or ";" in p.query:
        add(15, "[122] Semicolon ';' separator in path or query")

    if "~" in p.path:
        add(10, "[123] Tilde '~' user directory in path")

    if ("/" in p.fragment or "?" in p.fragment or "=" in p.fragment) and not is_trusted_site:
        add(10, "[124] Complex route/query hidden inside URL fragment (#)")

    if len(p.path) >= 16 and shannon_entropy(p.path) >= 4.3 and not is_trusted_site:
        add(10, "[125] High-entropy randomized URL path")

    if len(p.query) >= 20 and shannon_entropy(p.query) >= 4.5 and not is_trusted_site:
        add(10, "[126] High-entropy randomized query string")

    if has_scheme and scheme == "http" and any(k in {"token", "session", "sid", "auth", "key", "password", "otp"} for k in q_keys):
        add(25, "[127] Sensitive auth/token parameter transmitted over unencrypted HTTP")

    if "api.telegram.org/bot" in lower_raw or "discord.com/api/webhooks" in lower_raw:
        add(35, "[128] Direct Telegram Bot or Discord Webhook exfiltration endpoint")

    if CRYPTO_ADDR_RE.search(decoded_url):
        add(20, "[129] Cryptocurrency wallet address embedded in URL")

    if (host in {"wa.me", "api.whatsapp.com"} or "whatsapp.com/send" in lower_raw or url.count("#") >= 2) and not is_trusted_site:
        add(15, "[130] WhatsApp direct redirect lure or multi-fragment URL")

    # ========================================================================
    # 4. LIVE DNS & RDAP/WHOIS CHECKS [131 - 160]
    # ========================================================================
    resolved_ips: list[str] = []
    if host and not is_ip and not is_trusted_site:
        a_res = doh_query(host, "A")
        answers = a_res.get("Answer", []) if isinstance(a_res, dict) else []
        a_records = [ans for ans in answers if ans.get("type") == 1]
        cname_records = [ans for ans in answers if ans.get("type") == 5]
        resolved_ips = [ans["data"] for ans in a_records if "data" in ans]

        ptr_host = ""
        if resolved_ips:
            try:
                ptr_host = socket.gethostbyaddr(resolved_ips[0])[0].lower()
            except Exception:
                pass
        is_cdn_backed = any(cdn in ptr_host for cdn in CDN_PROVIDERS)

        if a_res.get("Status") == 3 or (a_res and not a_records and not cname_records):
            add(20, "[131] Domain fails DNS resolution (NXDOMAIN / inactive host)")

        for rip in resolved_ips:
            try:
                r_obj = ipaddress.ip_address(rip)
                if r_obj.is_private or r_obj.is_loopback or r_obj.is_reserved:
                    add(30, f"[132] DNS rebinding: domain resolves to private/local IP ({rip})")
                    break
            except ValueError:
                pass

        ttls = [ans.get("TTL", 9999) for ans in a_records]
        if ttls and not is_cdn_backed:
            if min(ttls) <= 60:
                add(15, f"[134] Ultra-low DNS TTL ({min(ttls)}s — possible Fast-Flux)")
            elif min(ttls) < 300:
                add(10, f"[133] Low DNS A-record TTL ({min(ttls)}s)")

        if len(resolved_ips) >= 5 and not is_cdn_backed:
            add(10, f"[135] Many A-record IPs returned ({len(resolved_ips)} IPs)")

        aaaa_res = doh_query(host, "AAAA")
        if a_records and not aaaa_res.get("Answer"):
            add(1, "[136] No IPv6 (AAAA) DNS record configured")

        mx_res = doh_query(main_dom, "MX")
        mx_answers = [a for a in mx_res.get("Answer", []) if a.get("type") == 15]
        if mx_res and not mx_answers and not is_shared_platform:
            add(5, "[137] Root domain has no MX mail records")

        if any(ans.get("data", "").strip().rstrip(".").endswith(tuple(f".{t}" for t in FREE_ABUSED_TLDS)) or "0 ." in ans.get("data", "") for ans in mx_answers):
            add(15, "[138] Null or suspicious MX mail exchange target")

        txt_res = doh_query(main_dom, "TXT")
        txt_vals = [a.get("data", "").strip('"').lower() for a in txt_res.get("Answer", []) if a.get("type") == 16]
        spf_records = [t for t in txt_vals if t.startswith("v=spf1")]
        if txt_res and not spf_records and not is_shared_platform:
            add(5, "[139] Missing SPF email authentication record")

        if any("+all" in s or "?all" in s for s in spf_records):
            add(10, "[140] Weak/permissive SPF policy (+all or ?all)")

        dmarc_res = doh_query(f"_dmarc.{main_dom}", "TXT")
        dmarc_vals = [a.get("data", "").strip('"').lower() for a in dmarc_res.get("Answer", []) if a.get("type") == 16]
        if dmarc_res and not dmarc_vals and not is_shared_platform:
            add(5, "[141] Missing DMARC DNS record")

        if any("p=none" in d for d in dmarc_vals):
            add(2, "[142] Weak DMARC policy (p=none)")

        ns_res = doh_query(main_dom, "NS")
        ns_vals = [a.get("data", "").lower() for a in ns_res.get("Answer", []) if a.get("type") == 2]
        if ns_vals and len(ns_vals) < 2:
            add(10, "[143] Fewer than 2 authoritative Name Servers (NS)")

        if any(any(prov in ns for prov in ("afraid.org", "duckdns", "no-ip", "freenom", "000webhost")) for ns in ns_vals):
            add(20, "[144] Authoritative NS hosted on free/DDNS infrastructure")

        if resolved_ips and not ptr_host:
            add(5, "[145] Server IP has no Reverse DNS (PTR) record")

        if ptr_host and not is_cdn_backed and any(k in ptr_host for k in ("vps", "contabo", "vultr", "linode", "digitalocean", "ec2-", "ovh.net", "hetzner")):
            add(10, f"[146] Reverse DNS points to unmanaged VPS/cloud node ({ptr_host})")

        if len(cname_records) >= 3 and not is_cdn_backed:
            add(15, f"[147] Multi-hop DNS CNAME chain ({len(cname_records)} hops)")

        if any(any(fh in c.get("data", "").lower() for fh in FREE_HOSTING) for c in cname_records):
            add(10, "[148] DNS CNAME points to free static/app hosting")

        # RDAP / WHOIS [149 - 158]
        rdap = rdap_query(main_dom)
        if rdap:
            events = {ev.get("eventAction"): parse_iso_date(ev.get("eventDate", "")) for ev in rdap.get("events", [])}
            reg_dt = events.get("registration")
            exp_dt = events.get("expiration")
            chg_dt = events.get("last changed")
            now_dt = datetime.now(timezone.utc)

            if reg_dt:
                age_days = (now_dt - reg_dt).days
                if age_days < 7:
                    add(35, f"[151] Extremely fresh domain registered {age_days} days ago")
                elif age_days < 30:
                    add(25, f"[149] Newly registered domain ({age_days} days old)")
                elif age_days < 90:
                    add(15, f"[150] Young domain registered < 90 days ago ({age_days} days)")
                if exp_dt and (exp_dt - reg_dt).days <= 370:
                    add(10, "[152] Short 1-year domain registration duration")

            if exp_dt and 0 <= (exp_dt - now_dt).days <= 30:
                add(10, "[153] Domain expiring within 30 days")

            if chg_dt and reg_dt and (now_dt - chg_dt).days < 7 and (now_dt - reg_dt).days > 60:
                add(15, "[154] Older domain modified within last 7 days (possible takeover)")

            rdap_str = json.dumps(rdap).lower()
            if any(reg in rdap_str for reg in ABUSED_REGISTRARS):
                add(5, "[155] Registered via high-volume discount registrar")

            statuses = [s.lower() for s in rdap.get("status", [])]
            if any("hold" in s or "pendingdelete" in s for s in statuses):
                add(30, "[156] Domain status is on Hold or PendingDelete")

            if statuses and not any("transferprohibited" in s for s in statuses):
                add(3, "[157] Domain lacks transfer-lock protection")
        elif not is_shared_platform:
            add(5, "[158] WHOIS/RDAP ownership data unavailable for TLD")

        caa_res = doh_query(main_dom, "CAA")
        if caa_res and not caa_res.get("Answer") and not is_shared_platform:
            add(1, "[159] No DNS CAA record restricting SSL issuance")

        if ptr_host and any(k in ptr_host for k in ("tor-exit", "exit-node", "proxy", "vpn", "bulletproof")):
            add(30, "[160] Hosting IP Reverse DNS indicates Tor exit or anonymizer node")

    # ========================================================================
    # 5. LIVE SSL/TLS & HTTP RESPONSE CHECKS [161 - 190]
    # ========================================================================
    cert_info = None
    tls_version = ""
    if host:
        try:
            ctx = ssl.create_default_context()
            with socket.create_connection((host, 443), timeout=5) as sock:
                with ctx.wrap_socket(sock, server_hostname=host) as ssock:
                    cert_info = ssock.getpeercert()
                    tls_version = ssock.version() or ""
        except ssl.SSLCertVerificationError as ssl_err:
            err_msg = str(ssl_err).lower()
            if "self signed" in err_msg or "self-signed" in err_msg or "unable to get local issuer" in err_msg:
                add(30, "[162] Self-signed or untrusted SSL certificate")
            elif "expired" in err_msg:
                add(30, "[163] Expired SSL certificate")
            elif "mismatch" in err_msg or "doesn't match" in err_msg:
                add(30, "[164] SSL certificate hostname mismatch")
            else:
                add(25, "[162] SSL certificate validation failure")
        except Exception:
            add(20, "[161] Site does not support HTTPS / TLS port 443 unreachable")

    if cert_info and not is_trusted_site:
        now_dt = datetime.now(timezone.utc)
        try:
            nb_dt = datetime.strptime(cert_info.get("notBefore", ""), "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
            na_dt = datetime.strptime(cert_info.get("notAfter", ""), "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
            cert_age = (now_dt - nb_dt).days
            cert_span = (na_dt - nb_dt).days

            if cert_age <= 3 and not is_shared_platform:
                add(15, "[166] Brand-new SSL certificate issued within 72 hours")
            elif cert_age < 14 and not is_shared_platform:
                add(10, f"[165] Recently issued SSL certificate ({cert_age} days old)")
            if cert_span <= 95:
                add(1, "[167] Short-lived (<= 90 day) automated SSL certificate")
        except Exception:
            pass

        issuer_flat = " ".join(v for rdn in cert_info.get("issuer", ()) for _, v in rdn).lower()
        subject_dict = {k: v for rdn in cert_info.get("subject", ()) for k, v in rdn}

        if any(ca in issuer_flat for ca in FREE_CAS):
            add(1, "[168] Free automated SSL Certificate Authority used")

        if "organizationName" not in subject_dict:
            add(1, "[169] Domain-Validated (DV) cert without verified organization name")

        sans = cert_info.get("subjectAltName", ())
        if len(sans) >= 20 and not is_shared_platform:
            add(15, f"[170] Shared SSL certificate covering {len(sans)} SAN domains")

        if any(v.startswith("*.") for _, v in sans) and tld in FREE_ABUSED_TLDS:
            add(15, "[171] Wildcard SSL certificate on high-abuse TLD")

        if tls_version in {"TLSv1", "TLSv1.1"}:
            add(15, f"[172] Weak/deprecated TLS protocol ({tls_version})")

    html_body = ""
    final_url = target
    final_host = host
    resp_headers: dict[str, str] = {}
    status_code = 0
    redirect_chain: list[str] = []

    if host:
        opener = urllib.request.build_opener(NoRedirectHandler())
        curr_url = target
        for _ in range(6):
            req = urllib.request.Request(
                curr_url,
                headers={
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36",
                    "Accept": "text/html,application/xhtml+xml,*/*;q=0.8",
                },
            )
            try:
                with opener.open(req, timeout=6) as resp:
                    status_code = resp.status
                    resp_headers = {k.lower(): v for k, v in resp.headers.items()}
                    if status_code in {301, 302, 303, 307, 308} and "location" in resp_headers:
                        nxt = urljoin(curr_url, resp_headers["location"])
                        redirect_chain.append(nxt)
                        curr_url = nxt
                        continue
                    html_body = resp.read(250_000).decode("utf-8", errors="ignore")
                    final_url = curr_url
                    final_host = (urlsplit(final_url).hostname or "").rstrip(".").lower()
                    break
            except urllib.error.HTTPError as he:
                status_code = he.code
                resp_headers = {k.lower(): v for k, v in he.headers.items()}
                try:
                    html_body = he.read(100_000).decode("utf-8", errors="ignore")
                except Exception:
                    pass
                break
            except Exception:
                break

    if status_code:
        if final_url.startswith("http://"):
            add(15, "[174] Site serves content over plaintext HTTP without HTTPS redirect")

        if len(redirect_chain) >= 3 and not is_trusted_site:
            add(15, f"[175] Multi-hop HTTP redirect chain ({len(redirect_chain)} hops)")

        if redirect_chain and final_host and final_host != host:
            _, final_main, _, final_tld = split_domain(final_host)
            if final_main != main_dom and final_main not in TRUSTED_DOMAINS:
                add(20, f"[176] Redirects across domains to '{final_main}'")
            if final_tld in FREE_ABUSED_TLDS:
                add(25, f"[177] Redirects to high-abuse TLD (.{final_tld})")

        if not is_trusted_site:
            if final_url.startswith("https://") and "strict-transport-security" not in resp_headers:
                add(1, "[178] Missing Strict-Transport-Security (HSTS) header")

            if "content-security-policy" not in resp_headers:
                add(1, "[179] Missing Content-Security-Policy (CSP) header")

            if "x-frame-options" not in resp_headers:
                add(1, "[180] Missing X-Frame-Options clickjacking header")

            if "x-content-type-options" not in resp_headers:
                add(1, "[181] Missing X-Content-Type-Options header")

            if resp_headers.get("access-control-allow-origin") == "*" and not is_shared_platform:
                add(5, "[182] Wildcard CORS policy (Access-Control-Allow-Origin: *)")

            srv = resp_headers.get("server", "").lower()
            if any(k in srv for k in ("ngrok", "python", "simplehttp")):
                add(15, f"[183] Development or tunnel Server header ({srv})")

            if "php" in resp_headers.get("x-powered-by", "").lower():
                add(10, "[184] X-Powered-By exposes PHP backend (common in phishing kits)")

        if "attachment" in resp_headers.get("content-disposition", "").lower():
            add(25, "[185] Response forces automatic file attachment download")

        ctype = resp_headers.get("content-type", "").lower()
        if any(m in ctype for m in ("application/octet-stream", "android.package-archive", "x-msdownload")):
            add(30, f"[186] Binary/executable Content-Type ({ctype.split(';')[0]})")

        if status_code in {401, 403, 503} and not is_trusted_site:
            add(10, f"[187] Restricted or cloaked HTTP status code ({status_code})")

        if status_code == 401 and "basic" in resp_headers.get("www-authenticate", "").lower():
            add(25, "[188] HTTP Basic Authentication popup phishing prompt")

        set_cookie = resp_headers.get("set-cookie", "").lower()
        if set_cookie and ("httponly" not in set_cookie or "secure" not in set_cookie) and not is_trusted_site:
            add(2, "[189] Cookies issued without Secure/HttpOnly protection")

        if html_body and len(html_body.strip()) < 300 and not is_trusted_site:
            add(15, "[190] Minimal/blank HTML response (possible anti-scanner cloaking)")

    # ========================================================================
    # 6. LIVE WEBPAGE HTML, DOM & JAVASCRIPT CHECKS [191 - 250]
    # ========================================================================
    if html_body and not is_trusted_site:
        parser = PageInspector()
        try:
            parser.feed(html_body)
        except Exception:
            pass

        lower_html = html_body.lower()
        joined_scripts = "\n".join(parser.scripts)
        lower_scripts = joined_scripts.lower()
        visible_joined = " ".join(parser.visible_text).lower()
        all_attrs_str = " ".join(parser.raw_attrs).lower()
        _, active_main_dom, active_brand_lbl, _ = split_domain(final_host)

        pw_inputs = [i for i in parser.all_inputs if i["type"] == "password"]

        if pw_inputs:
            add(15, "[191] Webpage contains password input field")

        if pw_inputs and final_url.startswith("http://"):
            add(35, "[192] CRITICAL: Password field served over plaintext HTTP")

        if len(pw_inputs) >= 2:
            add(10, "[193] Multiple password fields present on page")

        for fm in parser.forms:
            act = fm["action"].strip()
            act_lower = act.lower()
            has_pw_in_form = any(i["type"] == "password" for i in fm["inputs"]) or bool(pw_inputs)

            if act_lower.startswith(("http://", "https://")):
                act_host = (urlsplit(act).hostname or "").rstrip(".").lower()
                _, act_main, _, _ = split_domain(act_host)
                if act_main and act_main != active_main_dom and has_pw_in_form:
                    add(35, f"[194] Form submits credentials to external domain ({act_main})")
                try:
                    ipaddress.ip_address(act_host)
                    add(35, "[195] Form submits data directly to a raw IP address")
                except ValueError:
                    pass

            if any(act_lower.endswith(ext) for ext in (".php", ".asp", ".aspx", ".cgi")) and has_pw_in_form:
                add(15, f"[196] Login form posts to server script ({act})")

            if act in {"", "#", "javascript:void(0)"} and has_pw_in_form:
                add(10, "[197] Login form uses empty/JavaScript-intercepted action")

            if fm["method"] == "get" and has_pw_in_form:
                add(20, "[198] Password form transmits credentials via HTTP GET")

            if act_lower.startswith("mailto:"):
                add(35, "[199] Form exfiltrates data via mailto: email")

        if "api.telegram.org/bot" in lower_html:
            add(40, "[200] Webpage sends stolen data to a Telegram Bot API")

        if "discord.com/api/webhooks" in lower_html:
            add(40, "[201] Webpage sends stolen data to a Discord Webhook")

        input_meta = " ".join(f"{i['name']} {i['id']} {i['placeholder']}" for i in parser.all_inputs)

        if parser.all_inputs and any(k in input_meta for k in ("otp", "pin", "2fa", "passcode", "verification_code")):
            add(20, "[202] Page requests OTP, PIN, or 2FA code")

        if parser.all_inputs and any(k in input_meta for k in ("cvv", "cvc", "cardnumber", "ccnum", "card_number", "exp_date")):
            add(25, "[203] Page requests Credit/Debit Card or CVV details")

        if parser.all_inputs and any(k in input_meta for k in ("ssn", "nid", "passport", "national_id", "social_security")):
            add(20, "[204] Page requests NID, SSN, or Passport identification")

        if parser.all_inputs and any(k in input_meta for k in ("seed phrase", "recovery phrase", "mnemonic", "private key")):
            add(35, "[205] Page requests Cryptocurrency wallet seed phrase or private key")

        hidden_inputs = [i for i in parser.all_inputs if i["type"] == "hidden"]
        if len(hidden_inputs) >= 5:
            add(10, f"[206] Excessive hidden form fields ({len(hidden_inputs)} hidden inputs)")

        title_lower = parser.title.strip().lower()
        for b in BRANDS:
            if b in title_lower and b != active_brand_lbl:
                add(30, f"[207] Page <title> impersonates '{b}' on unrelated domain '{active_main_dom}'")
                break

        if not title_lower:
            add(10, "[208] Webpage has empty or missing <title> tag")

        if title_lower in {"login", "sign in", "signin", "verify", "account", "webmail", "home"}:
            add(15, f"[209] Generic credential-harvest page title ('{parser.title.strip()}')")

        if "index of /" in title_lower or "index of /" in visible_joined:
            add(25, "[210] Open directory listing ('Index of /') exposed on server")

        if parser.meta_refresh and "url=" in parser.meta_refresh.lower():
            add(20, "[211] HTML <meta http-equiv='refresh'> redirect detected")

        for fav in parser.favicons:
            if fav.startswith(("http://", "https://")):
                f_host = (urlsplit(fav).hostname or "").lower()
                if not f_host.endswith(SAFE_CDNS) and any(b in f_host and b != active_brand_lbl for b in BRANDS):
                    add(25, "[212] Favicon hotlinked directly from impersonated brand's server")
                    break

        if not parser.favicons:
            add(2, "[213] Webpage defines no Favicon icon")

        for css in parser.stylesheets:
            if css.startswith(("http://", "https://")):
                c_host = (urlsplit(css).hostname or "").lower()
                if not c_host.endswith(SAFE_CDNS) and any(b in c_host and b != active_brand_lbl for b in BRANDS):
                    add(25, "[214] CSS stylesheet hotlinked from impersonated brand's server")
                    break

        for img in parser.images:
            if img.startswith(("http://", "https://")):
                i_host = (urlsplit(img).hostname or "").lower()
                if not i_host.endswith(SAFE_CDNS) and any(b in i_host and b != active_brand_lbl for b in BRANDS):
                    add(20, "[215] Images hotlinked directly from impersonated brand's server")
                    break

        if any(img.startswith("data:image/") and len(img) > 500 for img in parser.images):
            add(10, "[216] Large inline Base64 data:image embedded in HTML")

        if parser.base_href:
            b_host = (urlsplit(parser.base_href).hostname or "").lower()
            if b_host and b_host != final_host:
                add(25, f"[217] <base href> hijacks relative links toward '{b_host}'")

        for ifr in parser.iframes:
            src = ifr.get("src", "")
            style_attr = ifr.get("style", "").lower()
            w = ifr.get("width", "")
            h = ifr.get("height", "")
            if w in {"0", "1"} or h in {"0", "1"} or "display:none" in style_attr.replace(" ", "") or "visibility:hidden" in style_attr.replace(" ", ""):
                add(25, "[218] Hidden zero-size or invisible <iframe> detected")
            if w == "100%" and h == "100%":
                add(20, "[219] Full-screen 100% <iframe> wrapper detected")
            if src.startswith(("http://", "https://")):
                if_host = (urlsplit(src).hostname or "").lower()
                if if_host and split_domain(if_host)[1] != active_main_dom:
                    add(15, f"[220] External <iframe> loads content from '{if_host}'")

        if "oncontextmenu" in all_attrs_str or "contextmenu" in lower_scripts:
            add(15, "[221] Right-click inspection disabled via JavaScript")

        if any(k in lower_scripts for k in ("keycode == 123", "keycode===123", "ctrlkey && shiftkey", "ctrlkey && u")):
            add(20, "[222] Developer Tools (F12 / View Source) shortcuts blocked")

        if "user-select:none" in lower_html.replace(" ", "") or "onselectstart" in all_attrs_str:
            add(10, "[223] Text selection disabled on page")

        if "eval(" in lower_scripts:
            add(15, "[224] Dynamic JavaScript eval() execution detected")

        if "unescape(" in lower_scripts or lower_scripts.count("decodeuricomponent(") >= 2:
            add(15, "[225] URL/string unescape() obfuscation in JavaScript")

        if "fromcharcode(" in lower_scripts:
            add(20, "[226] String.fromCharCode() payload assembly in JavaScript")

        if "atob(" in lower_scripts:
            add(15, "[227] Runtime Base64 atob() decoding in JavaScript")

        if "document.write(" in lower_scripts:
            add(15, "[228] Dynamic document.write() HTML injection")

        if "eval(function(p,a,c,k,e," in lower_scripts.replace(" ", ""):
            add(25, "[229] Packed/obfuscated JavaScript signature detected")

        if len(re.findall(r"\\x[0-9a-f]{2}", lower_scripts)) >= 15:
            add(20, "[230] Heavy hex-escaped string obfuscation in scripts")

        if len(re.findall(r"\\u[0-9a-f]{4}", lower_scripts)) >= 15:
            add(20, "[231] Heavy Unicode-escaped string obfuscation in scripts")

        if any(k in lower_scripts for k in ("window.location", "location.href=", "location.replace(")):
            add(10, "[232] JavaScript programmatic window.location redirect")

        if not parser.links and pw_inputs:
            add(15, "[233] Single-purpose credential form with zero navigation links")

        ext_brand_links = 0
        null_links = 0
        for lnk in parser.links:
            l_low = lnk.strip().lower()
            if l_low in {"", "#", "#!", "javascript:void(0)", "javascript:;"}:
                null_links += 1
            elif l_low.startswith(("http://", "https://")):
                l_host = (urlsplit(l_low).hostname or "").lower()
                if any(b in l_host and b != active_brand_lbl for b in BRANDS):
                    ext_brand_links += 1

        if len(parser.links) >= 4 and (ext_brand_links / len(parser.links)) > 0.5 and pw_inputs:
            add(25, "[234] Majority of page links point to an external brand domain (cloned navbar)")

        if len(parser.links) >= 4 and (null_links / len(parser.links)) > 0.6:
            add(15, "[235] Majority of page links are dead '#' placeholders")

        for b in BRANDS:
            if b != active_brand_lbl and (f"© {b}" in visible_joined or f"copyright {b}" in visible_joined):
                add(25, f"[236] Footer copyright claims '{b}' on unrelated domain")
                break

        if any(phrase in visible_joined for phrase in ("account has been suspended", "account will be locked", "within 24 hours", "unusual activity detected", "verify your identity immediately")):
            add(20, "[237] High-urgency account suspension threat message in page text")

        if any(phrase in visible_joined for phrase in ("congratulations! you won", "claim your reward", "free bonus", "lucky winner", "cashback offer")):
            add(20, "[238] Prize, giveaway, or free bonus lure in page text")

        if any(phrase in visible_joined for phrase in ("verify you are human", "checking your browser before accessing", "complete captcha to continue")) and "cloudflare" not in active_main_dom:
            add(15, "[239] Fake human-verification / CAPTCHA interstitial lure")

        if any(phrase in visible_joined for phrase in ("update your browser", "chrome update required", "critical security update", "download update")):
            add(20, "[240] Fake browser or software update download lure")

        if any(k in lower_html.replace(" ", "") for k in ("font-size:0", "opacity:0", "text-indent:-9999px")):
            add(15, "[241] Hidden CSS text cloaking detected")

        for esrc in parser.external_scripts:
            if esrc.startswith(("http://", "https://")):
                ehost = (urlsplit(esrc).hostname or "").lower()
                _, _, _, etld = split_domain(ehost)
                try:
                    ipaddress.ip_address(ehost)
                    add(25, "[242] External JavaScript loaded from raw IP address")
                    break
                except ValueError:
                    if etld in FREE_ABUSED_TLDS:
                        add(20, f"[242] External JavaScript loaded from high-abuse TLD (.{etld})")
                        break

        if len(joined_scripts) > 5000 and len(visible_joined) < 150:
            add(15, "[243] Script-heavy page with almost no visible text")

        if any(i["autocomplete"] == "off" for i in pw_inputs):
            add(5, "[244] Password input disables browser autocomplete")

        if any(seal in lower_html for seal in ("norton-secured", "mcafee-secure", "ssl-verified", "100%-safe")):
            add(15, "[245] Fake security/trust badge keywords in HTML")

        if any(EMAIL_RE.match(i["value"]) for i in parser.all_inputs if i["value"]):
            add(20, "[246] Victim email address pre-filled inside HTML form input")

        if any(fn in lower_scripts for fn in ("alert(", "confirm(", "prompt(")) and pw_inputs:
            add(10, "[247] Blocking browser popup dialog on credential page")

        if "clipboard.writetext" in lower_scripts or "execcommand('copy')" in lower_scripts or 'execcommand("copy")' in lower_scripts:
            add(20, "[248] JavaScript clipboard manipulation/hijacking detected")

        if any(api in lower_scripts for api in ("navigator.geolocation", "getusermedia(")):
            add(15, "[249] Page requests device geolocation or camera/microphone access")

        if len(parser.images) == 1 and len(parser.links) == 1 and len(visible_joined) < 30:
            add(20, "[250] Single-image clickable lure page with no text content")

    score = min(100, sum(pts for pts, _ in reasons))
    if score == 0:
        level = "NO RISK"
    elif score < 30:
        level = "LOW RISK"
    elif score < 60:
        level = "SUSPICIOUS"
    else:
        level = "HIGH RISK"
    return {"url": final_url, "score": score, "level": level, "reasons": reasons}


# ============================================================================
# T4WH1D BANNER & LIVE SYSTEM MONITOR
# ============================================================================
KALI = [
    '⠀⠀⠀⠀⠀⠀⠀⠀⡀⠤⠐⠂⣃⣑⣉⣉⣑⡑⠒⠔⢄⢀⠀⠀⠀⠀⠀⠀⠀⠀',
    '⠀⠀⠀⠀⠀⠀⠔⠁⣠⣦⣷⣿⣿⣿⣿⣿⣿⣿⣿⣶⣤⡀⠑⢀⠀⠀⠀⠀⠀⠀',
    '⠀⠀⢀⢴⠄⠀⠀⣾⣷⢿⡿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⠀⢀⣠⠀⠀⠀⠀',
    '⠀⢠⢾⠉⠀⠀⣸⢽⣞⣯⣯⣯⣯⣟⣷⣿⣾⣯⣿⡿⣿⣽⣿⡂⠀⠘⣳⡄⠀⠀',
    '⠀⣤⠁⠀⠀⠀⡺⣯⢟⠟⣝⣙⣭⣭⣭⣮⣧⣯⣽⣛⡝⢿⣾⡅⠀⠀⠀⠩⡤⠀',
    '⠀⣷⡁⣀⠤⡆⠙⣬⣶⣿⣿⣿⣿⣿⣿⣿⣿⢿⣿⣿⣿⣷⣜⠅⡤⢀⣀⡠⡿⠀',
    '⠀⢾⣯⣿⡎⡳⠈⠹⠿⡿⠟⠛⠉⠉⢀⢄⣄⣀⣀⡀⡉⠻⢿⣿⡜⢴⣿⣺⡯⠀',
    '⢾⡽⣷⢿⡇⢩⠀⢀⡼⠢⠒⠂⠖⠞⠮⡗⢟⣞⢗⠯⠷⠲⠤⢉⠛⢸⣟⢿⣯⡷',
    '⠹⡍⣷⡱⣗⢰⠀⢸⢧⠀⠀⠀⠀⠀⢠⣻⣗⡄⠀⠀⠀⠀⢀⠆⠀⡽⡎⣿⠸⡕',
    '⠈⠪⢚⡊⣓⠀⠠⣿⡿⣦⣤⡤⣤⢶⣗⠏⠁⢻⣲⢤⠤⠤⣞⡆⠀⣝⢑⢏⠚⠀',
    '⠀⠀⠙⠑⠉⠂⠀⠈⠻⠝⠚⡗⣤⣻⠆⢀⠀⢘⢎⢔⠿⠽⡽⠁⠈⠊⠊⠃⠀⠀',
    '⠀⠀⠀⠀⠀⠀⠀⠀⠈⣮⠀⢸⣳⢯⣗⡾⣳⡽⣝⠠⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀',
    '⠀⠀⠀⠀⠀⠀⠀⠀⠀⡿⣦⡨⣙⡛⠷⡿⠷⡟⢏⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀',
    '⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠳⡻⣵⢼⢭⣎⣇⣭⣖⠄⠀⠀⠀⠀⠀⠀⡀⠀⠀⠀',
    '⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠿⡿⡾⡺⠞⠎⠀⠀⠀⠀⠀⠀⠁⠀⠀⠀⠀',
]

_bat = {"v": "loading"}
_api = {"bad": False}
LOCK = threading.Lock()
RUN = True
PAUSED = False
BANNER_INTACT = True
USER_NAME = "T4WH1D"
SHIFT = 2
W = max(len(k) for k in KALI) + 6
TOP = (len(KALI) - 6) // 2


def slow(text: str, delay: float = 0.1):
    for c in text:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(delay)


def safe_print(msg: str = ""):
    with LOCK:
        sys.stdout.write(msg + "\n")
        sys.stdout.flush()


def read_battery():
    pct, st = None, ""
    if not _api["bad"]:
        p = None
        try:
            p = subprocess.Popen(
                ["termux-battery-status"],
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                text=True,
                start_new_session=True,
            )
            out, _ = p.communicate(timeout=8)
            d = json.loads(out)
            pct, st = d["percentage"], d["status"].capitalize()
        except Exception:
            _api["bad"] = True
            if p is not None:
                try:
                    os.killpg(p.pid, signal.SIGKILL)
                    p.wait(timeout=2)
                except Exception:
                    pass
    if pct is None:
        try:
            base = "/sys/class/power_supply/battery/"
            pct = int(open(base + "capacity").read())
            st = open(base + "status").read().strip()
        except Exception:
            pass
    return pct, st


def battery_worker():
    while RUN:
        _bat["v"] = read_battery()
        time.sleep(10)


def get_battery():
    return _bat["v"]


def bar(p: int, n: int = 10) -> str:
    f = round(p / 100 * n)
    return "[" + "#" * f + "-" * (n - f) + "]"


def get_storage():
    for path in ("/storage/emulated/0", os.path.expanduser("~")):
        try:
            u = shutil.disk_usage(path)
            return u.used / 2**30, u.total / 2**30
        except Exception:
            continue
    return None


def get_ram():
    try:
        m = {}
        for line in open("/proc/meminfo"):
            k, v = line.split(":")
            m[k] = int(v.split()[0])
        total = m["MemTotal"] / 2**20
        return total - m["MemAvailable"] / 2**20, total
    except Exception:
        return None


def info_lines() -> list[str]:
    now = datetime.now()
    bv = get_battery()
    sto, rm = get_storage(), get_ram()
    if bv == "loading":
        batt, stat = "...", "..."
    else:
        pct, st = bv
        batt = f"{pct}% {bar(pct)}" if pct is not None else "N/A"
        stat = st or "N/A"
    C = "\033[1;36m"
    Y = "\033[1;33m"
    G = "\033[1;32m"
    Z = "\033[0m"
    return [
        Y + "TIME : " + G + now.strftime("%I:%M:%S %p") + Z,
        Y + "DATE : " + G + now.strftime("%a, %d %b %Y") + Z,
        Y + "BATT : " + C + batt + Z,
        Y + "STAT : " + C + stat + Z,
        Y + "DISK : " + C + (f"{sto[0]:.0f}G/{sto[1]:.0f}G ({sto[0]/sto[1]*100:.0f}%)" if sto else "N/A") + Z,
        Y + "RAM  : " + C + (f"{rm[0]:.1f}G/{rm[1]:.1f}G" if rm else "N/A") + Z,
    ]


def startup_verification() -> str:
    os.system("clear")
    cols = shutil.get_terminal_size((80, 40)).columns
    pad = " " * max(0, (cols - 16) // 2)
    print("\n" * 6)
    sys.stdout.write("\033[?25l" + pad)
    slow("System Loading ")

    spinner = ['◐', '◓', '◑', '◒']
    for i in range(24):
        sys.stdout.write(f"\r{pad}System Loading \033[1;36m{spinner[i % 4]}\033[0m")
        sys.stdout.flush()
        time.sleep(0.1)

    sys.stdout.write(f"\r{pad}System Loading \033[1;32m✔\033[0m\033[?25h\n")
    print("\n")
    print(" " * max(0, (cols - 20) // 2) + "\033[1;32m", end="")
    slow("Successfully Loaded!")
    print("\033[0m")

    entered_name = input("\n\t\033[1;33mName: \033[0m").strip() or "T4WH1D"

    a = random.randint(1, 20)
    b = random.randint(1, 20)
    while True:
        ans = input(f"\n\t\033[1;36mCaptcha ({a} + {b}) = \033[0m").strip()
        if ans.isdigit() and int(ans) == a + b:
            print("\t\033[1;32mCaptcha Verified!\033[0m")
            break
        else:
            print("\t\033[1;31mWrong! Try again.\033[0m")
            a = random.randint(1, 20)
            b = random.randint(1, 20)

    print("\n\t\033[1;33mHello \033[1;32m" + entered_name + "\033[1;33m, welcome!\033[0m")
    time.sleep(1)

    print("\n\t\033[1;32m", end="")
    slow("Access Granted", 0.08)
    print("\033[0m")
    os.system("clear")
    return entered_name


def draw_static() -> int:
    cols = shutil.get_terminal_size((80, 40)).columns
    pub_text = "Published by: T4WH1D BHAI || SINCE 2019"
    tool_text = "Tool : PHISH-HUNTER"
    user_text = f"User : {USER_NAME}"

    pub_pad = " " * max(0, (cols - len(pub_text)) // 2)
    tool_pad = " " * max(0, (cols - len(tool_text)) // 2)
    user_pad = " " * max(0, (cols - len(user_text)) // 2)

    out = [""]
    for k in KALI:
        out.append(" " * SHIFT + "\033[1;36m" + k + "\033[0m")
    out.append("")
    out.append(f"{pub_pad}\033[1;33m{pub_text}\033[0m")
    out.append(f"{tool_pad}\033[1;35m{tool_text}\033[0m")
    out.append(f"{user_pad}\033[1;36mUser : \033[1;32m{USER_NAME}\033[0m")
    line_pad = " " * max(0, (cols - 56) // 2)
    out.append(f"{line_pad}\033[1;31m" + "-" * 56 + "\033[0m")
    sys.stdout.write("\033[r\033[H\033[J" + "\n".join(out) + "\n")
    sys.stdout.flush()
    return len(out)


def update_info():
    with LOCK:
        if PAUSED or not BANNER_INTACT:
            return
        buf = "\0337"
        for j, line in enumerate(info_lines()):
            row = 2 + TOP + j
            buf += f"\033[{row};{W + 1}H{line}\033[K"
        buf += "\0338"
        sys.stdout.write(buf)
        sys.stdout.flush()


def reset_view() -> tuple[int, int]:
    global PAUSED, BANNER_INTACT
    with LOCK:
        PAUSED = True
        used = draw_static()
        rows = shutil.get_terminal_size((80, 40)).lines
        start = used + 1
        if rows > start + 3:
            sys.stdout.write(f"\033[{start};{rows}r\033[{start};1H")
        sys.stdout.flush()
        BANNER_INTACT = True
        PAUSED = False
    update_info()
    return start, rows


def ticker():
    while RUN:
        try:
            update_info()
        except Exception:
            pass
        time.sleep(1)


def main():
    global RUN, USER_NAME
    USER_NAME = startup_verification()
    _, rows = reset_view()
    threading.Thread(target=battery_worker, daemon=True).start()
    threading.Thread(target=ticker, daemon=True).start()

    safe_print("\033[1;36m[*] Enter a URL to scan (type 'clear' to refresh, 'exit' to quit)\033[0m\n")

    try:
        while True:
            try:
                raw = input("\033[1;33mURL > \033[0m").strip()
            except (EOFError, KeyboardInterrupt):
                break

            if not raw:
                continue
            if raw.lower() in ("exit", "quit", "q"):
                break
            if raw.lower() in ("clear", "cls"):
                _, rows = reset_view()
                safe_print("\033[1;36m[*] Enter a URL to scan (type 'clear' to refresh, 'exit' to quit)\033[0m\n")
                continue

            safe_print("\033[1;36m[~] Scanning URL across 250 security vectors...\033[0m")
            try:
                res = analyze_url(raw)
                lvl = res["level"]
                scr = res["score"]
                if lvl == "NO RISK":
                    badge = f"\033[1;32m{lvl} ({scr}/100)\033[0m"
                elif lvl == "LOW RISK":
                    badge = f"\033[1;36m{lvl} ({scr}/100)\033[0m"
                elif lvl == "SUSPICIOUS":
                    badge = f"\033[1;33m{lvl} ({scr}/100)\033[0m"
                else:
                    badge = f"\033[1;37;41m {lvl} ({scr}/100) \033[0m"

                safe_print(f"\033[1;37mTarget:\033[0m {res['url']}")
                safe_print(f"\033[1;37mResult:\033[0m {badge}")
                for pts, reason in res["reasons"]:
                    safe_print(f"  \033[1;31m+{pts}:\033[0m {reason}")
                safe_print("")
            except ValueError as e:
                safe_print(f"\033[1;31m[!] Error: {e}\033[0m\n")
    finally:
        RUN = False
        rows = shutil.get_terminal_size((80, 40)).lines
        sys.stdout.write(f"\033[r\033[{rows};1H\033[?25h\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
    
    