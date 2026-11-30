"""언어별 페이지를 만든다: index.html이나 chat/index.html을 고친 뒤 `python build.py`를 돌리면
ko/ · en/ · ja/ 의 index.html과 그 아래 chat/index.html(챗 화면 에디터)이 새로 써진다.

세 페이지는 index.html과 같고, 주소를 붙였을 때 보이는 제목·설명·그림(머리글)만 그 언어의 것이다.
화면의 글은 페이지가 열릴 때 주소(/ko/ 등)를 보고 그 언어로 채운다.
"""
import io, os, re

here = os.path.dirname(os.path.abspath(__file__))
source = io.open(os.path.join(here, "index.html"), encoding="utf-8").read()
PAGES = {
    "ko": ("Komo — 코딩 없이 만드는 비주얼 노벨", "그림과 글만 있으면 비주얼 노벨이 됩니다. 코딩 없이 쓰는 Windows용 제작 도구.", "thumb-ko.jpg"),
    "en": ("Komo — Make visual novels without code", "With your art and your words, you have a visual novel. A free maker for Windows, no code needed.", "thumb.jpg"),
    "ja": ("Komo — コードなしで作るビジュアルノベル", "絵と文章があれば、ビジュアルノベルになります。コードなしで使えるWindows用の制作ツール。", "thumb-ja.jpg"),
}
for lang, (title, text, image) in PAGES.items():
    page = source
    for pattern, new in [
        (r'<html lang="[^"]*">', f'<html lang="{lang}">'),
        (r"<title>[^<]*</title>", f"<title>{title}</title>"),
        (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{text}">'),
        (r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="https://komovn.com/{lang}/">'),
        (r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="https://komovn.com/{lang}/">'),
        (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">'),
        (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{text}">'),
        (r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="https://komovn.com/assets/{image}">'),
    ]:
        page, n = re.subn(pattern, new, page)
        assert n == 1, (lang, pattern)
    os.makedirs(os.path.join(here, lang), exist_ok=True)
    io.open(os.path.join(here, lang, "index.html"), "w", encoding="utf-8", newline="\n").write(page)

# 챗 화면 에디터: chat/index.html과 같고, 머리글(제목·설명·그림)만 그 언어의 것이다. 화면의 글은 주소를 보고 그 언어로 바뀐다
chat = io.open(os.path.join(here, "chat", "index.html"), encoding="utf-8").read()
CHAT = {
    "ko": ("챗 화면 에디터 — Komo", "휴대폰 채팅 화면을 원하는 디자인으로 만들어 그림으로 저장하거나 Komo 게임에 넣습니다.", "thumb-chat-ko.jpg"),
    "en": ("Chat Screen Editor — Komo", "Design a phone chat screen your way, then save it as a picture or put it in your Komo game.", "thumb-chat-en.jpg"),
    "ja": ("チャット画面エディター — Komo", "スマホのチャット画面を好きなデザインで作り、画像で保存したり、Komoのゲームに入れたりできます。", "thumb-chat-ja.jpg"),
}
for lang, (title, text, image) in CHAT.items():
    page = chat
    for pattern, new in [
        (r'<html lang="[^"]*">', f'<html lang="{lang}">'),
        (r"<title>[^<]*</title>", f"<title>{title}</title>"),
        (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{text}">'),
        (r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="https://komovn.com/{lang}/chat/">'),
        (r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="https://komovn.com/{lang}/chat/">'),
        (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">'),
        (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{text}">'),
        (r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="https://komovn.com/assets/{image}">'),
        # 썸네일 크기(2400x1260 = 1200x630의 두 배 해상도)를 함께 적어 둔다
        (r'<meta name="twitter:card" content="[^"]*">', '<meta property="og:image:width" content="2400">\n<meta property="og:image:height" content="1260">\n<meta name="twitter:card" content="summary_large_image">'),
    ]:
        page, n = re.subn(pattern, new, page)
        assert n == 1, (lang, pattern)
    os.makedirs(os.path.join(here, lang, "chat"), exist_ok=True)
    io.open(os.path.join(here, lang, "chat", "index.html"), "w", encoding="utf-8", newline="\n").write(page)
print("ok")
