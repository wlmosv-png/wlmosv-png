#!/usr/bin/env python3
"""生成 wlmosv 个人主页的编辑部式 SVG 资产。衬线体 + 墨/纸双主题 + 丝滑动画。"""
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
os.makedirs(OUT, exist_ok=True)

SERIF = "Georgia,'Times New Roman','Songti SC',STSong,'Noto Serif CJK SC','Source Han Serif SC',SimSun,serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Noto Sans Mono CJK SC',monospace"

CSS = (
    "@keyframes in{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}"
    "@keyframes glow{0%,100%{opacity:.55}50%{opacity:1}}"
    "@media (prefers-reduced-motion:reduce){.in,.glow{animation:none}}"
)

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def svg(w, h, body, title="wlmosv"):
    css = (
        ".t{font-family:" + SERIF + "}"
        ".m{font-family:" + MONO + "}"
        ".bg{fill:#10141B}.panel{fill:#161B24}.fg{fill:#E9EEF0}.mut{fill:#8A97A6}"
        ".ac{fill:#6EE7C4}.ac2{fill:#7DD3FC}.rule{stroke:#222A35;fill:none}"
        "@media (prefers-color-scheme:light){"
        ".bg{fill:#FBF9F3}.panel{fill:#FFFFFF}.fg{fill:#1F2530}.mut{fill:#5C6470}"
        ".ac{fill:#2F7A6E}.ac2{fill:#3E6FB0}.rule{stroke:#E4E0D4;fill:none}"
        "}" + CSS
    )
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="' + str(w) + '" height="' + str(h) +
            '" viewBox="0 0 ' + str(w) + ' ' + str(h) + '" role="img" font-family="' + SERIF +
            '"><title>' + esc(title) + '</title><style>' + css + '</style>' + body + '</svg>')

def label(text, sub=""):
    w, h = 720, 46
    t = '<text x="360" y="' + str(h/2+6) + '" text-anchor="middle" font-size="17" class="ac" letter-spacing="2">' + esc(text) + '</text>'
    if sub:
        t += '<text x="360" y="' + str(h/2+22) + '" text-anchor="middle" font-size="11" class="mut" letter-spacing="3">' + esc(sub) + '</text>'
    body = '<g class="in"><rect x="60" y="' + str(h/2-1.5) + '" width="560" height="3" rx="1.5" class="rule"/>' + t + '</g>'
    return svg(w, h, body, esc(text))

def hero(wide=True):
    if wide:
        w, h, nx, ny, ns = 760, 178, 40, 92, 52
    else:
        w, h, nx, ny, ns = 620, 210, 40, 96, 44
    body = '<defs><filter id="blur" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="22"/></filter></defs>'
    body += '<rect width="' + str(w) + '" height="' + str(h) + '" class="bg"/>'
    body += '<g filter="url(#blur)"><ellipse cx="' + str(w*0.28) + '" cy="' + str(h*0.4) + '" rx="200" ry="120" class="ac" opacity=".25" class="glow"/>'
    body += '<ellipse cx="' + str(w*0.8) + '" cy="' + str(h*0.55) + '" rx="220" ry="130" class="ac2" opacity=".2" class="glow"/></g>'
    body += '<rect x="0" y="' + str(h-6) + '" width="' + str(w) + '" height="6" class="ac" opacity=".18"/>'
    body += '<rect x="0" y="' + str(h-6) + '" width="140" height="6" class="ac" opacity=".8"><animateTransform attributeName="transform" type="translate" from="0 0" to="' + str(w-140) + ' 0" dur="4s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines="0.42 0 0.58 1"/></rect>'
    body += '<g class="in"><text x="' + str(nx) + '" y="' + str(ny) + '" font-size="' + str(ns) + '" font-weight="700" class="fg" letter-spacing="1">wlmosv</text>'
    body += '<text x="' + str(nx) + '" y="' + str(ny+30) + '" font-size="16" class="mut">Android system-level tools &middot; root / Xposed / reverse</text>'
    body += '<text x="' + str(nx) + '" y="' + str(ny+58) + '" font-size="15" class="ac" opacity=".9">在系统的缝隙里，造一点顺手的工具。</text></g>'
    return svg(w, h, body, 'wlmosv — Android system-level tools')

CARDS = [
    ("wpaforge", "WPAForge", "无线网络安全自查", "按 SSID 与线索现场派生候选，逐条真实发起关联验证。", "Android · Root"),
    ("tgautosign", "TGAutoSign", "Telegram 自动签到", "Xposed 模块，多账号槽位与群签到判定，聊天里发指令即管。", "Xposed · Java"),
    ("apkindex", "apk-index", "APK / DEX 静态索引", "按字符串、签名、结构反查 hook 点，并暴露 MCP 工具。", "Python · MCP"),
]

def card(idx, name, tag, desc, tech, wide=True):
    if wide:
        w, h = 900, 118
        body = '<rect width="' + str(w) + '" height="' + str(h) + '" rx="16" class="panel"/>'
        body += '<rect x="0" y="0" width="5" height="' + str(h) + '" rx="2.5" class="ac"/>'
        body += '<text x="44" y="50" font-size="13" class="mut" class="m">' + idx + '</text>'
        body += '<text x="44" y="86" font-size="27" font-weight="700" class="fg">' + esc(name) + '</text>'
        body += '<text x="44" y="108" font-size="14" class="mut" font-style="italic">' + esc(tag) + '</text>'
        body += '<text x="330" y="62" font-size="14.5" class="fg" opacity=".85">' + esc(desc) + '</text>'
        body += '<rect x="330" y="78" width="24" height="3" rx="1.5" class="ac2" opacity=".6"/>'
        body += '<text x="330" y="108" font-size="12" class="mut" class="m">' + esc(tech) + '</text>'
    else:
        w, h = 620, 176
        body = '<rect width="' + str(w) + '" height="' + str(h) + '" rx="16" class="panel"/>'
        body += '<rect x="0" y="0" width="5" height="' + str(h) + '" rx="2.5" class="ac"/>'
        body += '<text x="44" y="52" font-size="13" class="mut" class="m">' + idx + '</text>'
        body += '<text x="44" y="82" font-size="25" font-weight="700" class="fg">' + esc(name) + '</text>'
        body += '<text x="44" y="102" font-size="14" class="mut" font-style="italic">' + esc(tag) + '</text>'
        body += '<text x="44" y="128" font-size="13.5" class="fg" opacity=".8">' + esc(desc) + '</text>'
        body += '<text x="44" y="152" font-size="12" class="mut" class="m">' + esc(tech) + '</text>'
    body = '<g class="in">' + body + '</g>'
    return svg(w, h, body, name + ' — ' + tag)

def footer():
    w, h = 760, 96
    body = '<rect x="60" y="14" width="640" height="2" rx="1" class="rule"/>'
    body += '<text x="380" y="60" text-anchor="middle" font-size="17" class="fg">把复杂的事留给自己，把顺手的东西递给你。</text>'
    body += '<text x="380" y="82" text-anchor="middle" font-size="13" class="mut">— wlmosv</text>'
    body = '<g class="in">' + body + '</g>'
    return svg(w, h, body, 'wlmosv')

files = {
    "hero.svg": hero(True),
    "hero-narrow.svg": hero(False),
    "label-works.svg": label("一些作品", "SELECTED WORK"),
    "label-about.svg": label("关于", "ABOUT"),
    "footer.svg": footer(),
}
for i, (slug, name, tag, desc, tech) in enumerate(CARDS, 1):
    files["card-" + slug + ".svg"] = card("%02d" % i, name, tag, desc, tech, True)
    files["card-" + slug + "-narrow.svg"] = card("%02d" % i, name, tag, desc, tech, False)

for name, content in files.items():
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", name, len(content))
