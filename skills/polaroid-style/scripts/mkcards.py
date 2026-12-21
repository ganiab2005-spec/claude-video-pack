"""Skill cards in the polaroid frame: a dark SKILL.md panel instead of the photo."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
CARDS = [("humanizer", "мәтінді адамша\nжазып береді", "мәтін"),
         ("hyperframes", "видеоға мәтін мен\nанимация қосады", "анимация"),
         ("ghost-editor", "шикі видеодан\nрилс құрастырады", "монтаж"),
         ("gemini-images", "сурет пен мұқаба\nжасайды", "сурет"),
         ("wrap-up", "сессияны есте\nсақтап қояды", "жады")]
mono = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 50, index=1)
small = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 26, index=0)
desc = ImageFont.truetype("arimo-700.ttf", 34)
lab = ImageFont.truetype("arimo-700.ttf", 36)
for name, text, label in CARDS:
    W, H = 640, 730; im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle([66, 70, 586, 684], fill=(0, 0, 0, 150))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im); d.rectangle([60, 60, 580, 670], fill=(246, 240, 228, 255))
    d.rectangle([90, 90, 550, 550], fill=(22, 24, 30, 255))
    d.rectangle([90, 90, 550, 134], fill=(38, 41, 50, 255))
    for k, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([110 + k * 28, 104, 126 + k * 28, 120], fill=c)
    d.text((540, 112), "SKILL.md", font=small, fill=(150, 156, 170), anchor="rm")
    m = mono if mono.getlength("/" + name) < 400 else ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", int(50 * 400 / mono.getlength("/" + name)), index=1)
    d.text((120, 250), "/", font=m, fill=(217, 119, 87), anchor="ls")
    d.text((120 + m.getlength("/"), 250), name, font=m, fill=(245, 245, 245), anchor="ls")
    d.multiline_text((120, 320), text, font=desc, fill=(176, 182, 196), spacing=14)
    d.rounded_rectangle([120, 470, 300, 516], 10, fill=(217, 119, 87))
    d.text((210, 494), "Claude", font=desc, fill=(255, 255, 255), anchor="mm")
    tw = d.textlength(label, font=lab); d.text((320 - tw / 2, 588), label, font=lab, fill=(59, 52, 44, 255))
    tape = Image.new("RGBA", (180, 48), (240, 230, 205, 190)).rotate(-4, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(tape, (230, 38)); im.save(f"pol_{name}.png")
print("ok")
