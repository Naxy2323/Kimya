"""
KİMYA OYUNU — Pygame versiyası
Quraşdırma: pip install pygame
İşə salma: python kimya_oyun.py
"""

import pygame
import sys
import random
import math

pygame.init()
pygame.mixer.init()

# ─────────────────────────────────────────────
# SABITLƏR
# ─────────────────────────────────────────────
SW, SH = 1000, 620
FPS = 60

# Rənglər
C_SKY_TOP    = (20,  30,  80)
C_SKY_BOT    = (80, 140, 220)
C_GROUND     = (34, 139,  34)
C_GROUND_DRK = (20,  90,  20)
C_WHITE      = (255, 255, 255)
C_BLACK      = (  0,   0,   0)
C_PANEL      = ( 20,  20,  40, 220)
C_GOLD       = (255, 200,  30)
C_RED        = (220,  50,  50)
C_GREEN      = ( 46, 213, 115)
C_BLUE       = ( 52, 152, 219)
C_ORANGE     = (230, 126,  34)
C_PURPLE     = (142,  68, 173)
C_DARK       = ( 30,  30,  50)
C_HINT       = (255, 180,  50)

# ─────────────────────────────────────────────
# VERİ BAZASI
# ─────────────────────────────────────────────
ELEMENTS = {
    "Hidrogen":"H",  "Oksigen":"O",   "Karbon":"C",     "Azot":"N",
    "Kükürd":"S",    "Fosfor":"P",    "Flüor":"F",      "Xlor":"Cl",
    "Silisium":"Si", "Helium":"He",   "Neon":"Ne",      "Natrium":"Na",
    "Kalium":"K",    "Kalsium":"Ca",  "Alüminium":"Al", "Dəmir":"Fe",
    "Mis":"Cu",      "Civə":"Hg",     "Brom":"Br",      "Yod":"I",
    "Argon":"Ar",    "Sink":"Zn",     "Qızıl":"Au",     "Gümüş":"Ag",
}

# Düzəliş: stexiometriya düzgünləşdirildi, CH3COOH reaksiyası tamamlandı
# Reaksiyalar bazası yeniləndi
REACTIONS = {
    ("HCl",      "NaOH"):          {"res":"NaCl + H₂O",               "desc":"Neytrallaşma baş verdi!",      "color":(116,185,255)},
    ("NaOH",     "Fenolftalein"):   {"res":"Çəhrayı Rəng",             "desc":"Qələvi mühit aşkar edildi!",   "color":(255,  50,180)},
    ("KI",       "Pb(NO₃)₂"):      {"res":"PbI₂↓ + 2KNO₃",           "desc":"Qızıl Çöküntü (PbI₂)!",       "color":(253,203, 110)},
    ("CH₃COOH",  "NaHCO₃"):        {"res":"CH₃COONa + CO₂↑ + H₂O",   "desc":"Sirkə ilə soda köpükləndi!",   "color":(200,255,200)},
    ("HCl",      "Zn"):            {"res":"ZnCl₂ + H₂↑",             "desc":"Hidrogen qazı ayrıldı!",       "color":(180,220,255)},
    ("NaOH",     "CuSO₄"):         {"res":"Cu(OH)₂↓ + Na₂SO₄",       "desc":"Mavi çöküntü əmələ gəldi!",   "color":( 50,100,255)},
    
    # Yeni əlavə edilən reaksiyalar:
    ("NaHCO₃",   "HCl"):           {"res":"NaCl + H₂O + CO₂↑",        "desc":"Şiddətli köpüklənmə!",         "color":(240,240,240)},
    ("CuSO₄",    "Zn"):            {"res":"ZnSO₄ + Cu",               "desc":"Sink lövhə mislə örtüldü!",    "color":(150,75,0)},
    ("CH₃COOH",  "NaOH"):          {"res":"CH₃COONa + H₂O",           "desc":"Neytrallaşma (Məhlul qızdı)","color":(220,220,255)},
    ("Zn",       "CH₃COOH"):       {"res":"(CH₃COO)₂Zn + H₂↑",        "desc":"Yavaş hidrogen ayrılması...", "color":(200,230,255)},
}


QUEST_POOL = [
    {"text":"Dəm qazı (karbon monoksid) formulu:",  "ans":"co",   "hint":"C + 1 O",        "xp":30},
    {"text":"Karbon qazı formulu:",                  "ans":"co2",  "hint":"C + 2 O",        "xp":20},
    {"text":"Amonyak formulu:",                      "ans":"nh3",  "hint":"N + 3 H",        "xp":30},
    {"text":"Metan formulu:",                        "ans":"ch4",  "hint":"C + 4 H",        "xp":30},
    {"text":"Su formulu:",                           "ans":"h2o",  "hint":"2 H + O",        "xp":15},
    {"text":"Hidrogen peroksid formulu:",            "ans":"h2o2", "hint":"2 H + 2 O",      "xp":35},
    {"text":"Sulfat turşusu formulu:",               "ans":"h2so4","hint":"2H + S + 4O",    "xp":40},
    {"text":"Xlorid turşusu formulu:",               "ans":"hcl",  "hint":"H + Cl",         "xp":20},
    {"text":"Azot turşusu formulu:",                 "ans":"hno3", "hint":"H + N + 3O",     "xp":35},
    {"text":"Kükürd simvolu:",                       "ans":"s",    "hint":"S...",            "xp":10},
    {"text":"Fosfor simvolu:",                       "ans":"p",    "hint":"P...",            "xp":10},
    {"text":"Flüor simvolu:",                        "ans":"f",    "hint":"F...",            "xp":10},
    {"text":"Silisium simvolu:",                     "ans":"si",   "hint":"Si...",           "xp":15},
    {"text":"Helium simvolu:",                       "ans":"he",   "hint":"He...",           "xp":10},
    {"text":"Neon simvolu:",                         "ans":"ne",   "hint":"Ne...",           "xp":10},
    {"text":"Kalsium simvolu:",                      "ans":"ca",   "hint":"Ca...",           "xp":15},
    {"text":"Alüminium simvolu:",                    "ans":"al",   "hint":"Al...",           "xp":15},
    {"text":"Natrium simvolu:",                      "ans":"na",   "hint":"Na...",           "xp":15},
    {"text":"Dəmir simvolu:",                        "ans":"fe",   "hint":"Fe...",           "xp":20},
    {"text":"Mis simvolu:",                          "ans":"cu",   "hint":"Cu...",           "xp":20},
]

# ─────────────────────────────────────────────
# YARDIMÇI FUNKSİYALAR
# ─────────────────────────────────────────────
def lerp_color(c1, c2, t):
    return tuple(int(c1[i] + (c2[i]-c1[i])*t) for i in range(3))

def draw_gradient_rect(surf, c1, c2, rect, vertical=True):
    x, y, w, h = rect
    for i in range(h if vertical else w):
        t = i / max(h if vertical else w, 1)
        col = lerp_color(c1, c2, t)
        if vertical:
            pygame.draw.line(surf, col, (x, y+i), (x+w, y+i))
        else:
            pygame.draw.line(surf, col, (x+i, y), (x+i, y+h))

def draw_rounded_rect(surf, color, rect, radius=12, alpha=None):
    if alpha is not None:
        s = pygame.Surface((rect[2], rect[3]), pygame.SRCALPHA)
        pygame.draw.rect(s, (*color[:3], alpha), (0,0,rect[2],rect[3]), border_radius=radius)
        surf.blit(s, (rect[0], rect[1]))
    else:
        pygame.draw.rect(surf, color, rect, border_radius=radius)

def render_text_center(surf, text, font, color, cx, cy):
    t = font.render(text, True, color)
    surf.blit(t, (cx - t.get_width()//2, cy - t.get_height()//2))

def render_text(surf, text, font, color, x, y):
    t = font.render(text, True, color)
    surf.blit(t, (x, y))

# ─────────────────────────────────────────────
# FONTLAR
# ─────────────────────────────────────────────
def load_fonts():
    f = {}
    sizes = {"sm":16, "md":20, "lg":28, "xl":40, "xxl":56}
    for k, s in sizes.items():
        try:
            f[k] = pygame.font.SysFont("segoeui", s, bold=(k in ("lg","xl","xxl")))
        except:
            f[k] = pygame.font.Font(None, s+4)
    return f

# ─────────────────────────────────────────────
# PARÇACIQ SİSTEMİ
# ─────────────────────────────────────────────
class Particle:
    def __init__(self, x, y, color, vx=None, vy=None, life=40, size=5):
        self.x, self.y = float(x), float(y)
        self.vx = vx if vx is not None else random.uniform(-3, 3)
        self.vy = vy if vy is not None else random.uniform(-5, -1)
        self.color = color
        self.life = life
        self.max_life = life
        self.size = size

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.15
        self.life -= 1

    def draw(self, surf):
        alpha_ratio = self.life / self.max_life
        r = max(1, int(self.size * alpha_ratio))
        col = tuple(int(c * alpha_ratio) for c in self.color)
        try:
            s = pygame.Surface((r*2, r*2), pygame.SRCALPHA)
            pygame.draw.circle(s, (*col, int(255*alpha_ratio)), (r,r), r)
            surf.blit(s, (int(self.x)-r, int(self.y)-r))
        except:
            pass

class ParticleSystem:
    def __init__(self):
        self.particles = []

    def emit(self, x, y, color, count=15, **kwargs):
        for _ in range(count):
            self.particles.append(Particle(x, y, color, **kwargs))

    def update_draw(self, surf):
        self.particles = [p for p in self.particles if p.life > 0]
        for p in self.particles:
            p.update(); p.draw(surf)

# ─────────────────────────────────────────────
# OYUNÇU
# ─────────────────────────────────────────────
class Player:
    W, H = 28, 48
    SPEED = 5
    JUMP_V = -15
    GRAV = 0.7

    def __init__(self, x, y):
        self.x, self.y = float(x), float(y)
        self.vx, self.vy = 0.0, 0.0
        self.on_ground = False
        self.facing = 1       # 1=sağ, -1=sol
        self.anim_t = 0
        self.step_phase = 0.0

    def update(self, keys, floor_y, x_min=None, x_max=None):
        dx = 0
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: dx = 1; self.facing = 1
        if keys[pygame.K_LEFT]  or keys[pygame.K_a]: dx = -1; self.facing = -1
        self.vx = dx * self.SPEED

        if (keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]) and self.on_ground:
            self.vy = self.JUMP_V
            self.on_ground = False

        self.vy += self.GRAV
        self.x += self.vx
        self.y += self.vy

        if x_min is not None: self.x = max(x_min, self.x)
        if x_max is not None: self.x = min(x_max, self.x)

        if self.y + self.H >= floor_y:
            self.y = floor_y - self.H
            self.vy = 0
            self.on_ground = True
        else:
            self.on_ground = False

        if dx != 0:
            self.step_phase += 0.18
        else:
            self.step_phase *= 0.8

    def draw(self, surf, sx, sy):
        """sx, sy — ekran koordinatları"""
        cx = int(sx + self.W//2)
        # Bədən
        draw_rounded_rect(surf, (52,152,219), (int(sx), int(sy)+16, self.W, 22), 5)
        # Baş
        pygame.draw.ellipse(surf, (255,205,160), (cx-11, int(sy), 22, 22))
        # Gözlər
        ex = cx+3 if self.facing==1 else cx-3
        pygame.draw.circle(surf, (30,30,60), (ex, int(sy)+8), 3)
        pygame.draw.circle(surf, (255,255,255), (ex-1, int(sy)+7), 1)
        # Ayaqlar
        leg_swing = math.sin(self.step_phase) * 8
        ll = int(sy) + 38
        pygame.draw.line(surf, (44,62,80), (cx-6, ll), (cx-6, ll+12+int(leg_swing)), 5)
        pygame.draw.line(surf, (44,62,80), (cx+6, ll), (cx+6, ll+12-int(leg_swing)), 5)
        # Ayaq ucu
        pygame.draw.ellipse(surf, (30,30,50), (cx-11, ll+10+int(leg_swing), 10, 5))
        pygame.draw.ellipse(surf, (30,30,50), (cx+1,  ll+10-int(leg_swing), 10, 5))

# ─────────────────────────────────────────────
# DÜNYA OBYEKTLƏRİ
# ─────────────────────────────────────────────
FLOOR_Y = 510
HOUSE_W, HOUSE_H = 200, 160
HOUSE_Y = FLOOR_Y - HOUSE_H
CHEST_W, CHEST_H = 46, 36

class House:
    def __init__(self, wx, quests):
        self.wx = wx           # dünya x
        self.door_wx = wx + HOUSE_W//2 - 18
        # Ev içi ekran koordinatları (player x_min=20, x_max=SW-Player.W-20)
        self.chests = [
            {"wx": 120,           "q": quests[0], "solved": False},
            {"wx": SW - 200,      "q": quests[1], "solved": False},
        ]
        # Rəng varyasiyası
        hues = [
            ((231,76,60),(192,57,43)),    # qırmızı
            ((52,152,219),(41,128,185)),  # mavi
            ((46,204,113),(39,174,96)),   # yaşıl
            ((155,89,182),(142,68,173)),  # bənövşəyi
            ((230,126,34),(211,84,0)),    # narıncı
            ((26,188,156),(22,160,133)),  # firuzəyi
        ]
        idx = (wx // 400) % len(hues)
        self.wall_col, self.roof_col = hues[idx]

    def draw(self, surf, cam_x, fonts):
        sx = self.wx - cam_x

        # Kölgə
        shadow = pygame.Surface((HOUSE_W, 10), pygame.SRCALPHA)
        pygame.draw.ellipse(shadow, (0,0,0,60), (0,0,HOUSE_W,10))
        surf.blit(shadow, (sx, FLOOR_Y-2))

        # Divar
        draw_rounded_rect(surf, self.wall_col, (sx, HOUSE_Y, HOUSE_W, HOUSE_H), 8)
        # Kənar
        pygame.draw.rect(surf, tuple(max(0,c-30) for c in self.wall_col),
                         (sx, HOUSE_Y, HOUSE_W, HOUSE_H), 3, border_radius=8)

        # Dam (üçbucaq)
        roof_pts = [(sx-12, HOUSE_Y), (sx+HOUSE_W//2, HOUSE_Y-65), (sx+HOUSE_W+12, HOUSE_Y)]
        pygame.draw.polygon(surf, self.roof_col, roof_pts)
        pygame.draw.polygon(surf, tuple(max(0,c-30) for c in self.roof_col), roof_pts, 3)

        # Qapı
        dx = self.door_wx - cam_x
        draw_rounded_rect(surf, (101,67,33), (dx, FLOOR_Y-70, 36, 70), 5)
        pygame.draw.circle(surf, C_GOLD, (dx+29, FLOOR_Y-35), 4)

        # Pəncərə
        wx2 = sx + HOUSE_W - 55
        draw_rounded_rect(surf, (180,230,255), (wx2, HOUSE_Y+20, 38, 32), 4)
        pygame.draw.line(surf, (100,160,200), (wx2+19, HOUSE_Y+20), (wx2+19, HOUSE_Y+52), 2)
        pygame.draw.line(surf, (100,160,200), (wx2, HOUSE_Y+36), (wx2+38, HOUSE_Y+36), 2)

        # Sandıqlar (ev xaricindən görünmür — daxildə çəkilir)

    def draw_interior(self, surf, player_x, fonts):
        """Ev içi səhnəsi"""
        # Döşəmə
        draw_gradient_rect(surf, (139,90,43), (101,67,33), (0, FLOOR_Y-10, SW, 120))
        # Divar
        draw_gradient_rect(surf, (245,230,210), (220,200,180), (0, 100, SW, FLOOR_Y-110))
        # Tavan
        pygame.draw.rect(surf, (180,160,140), (0, 100, SW, 15))

        # Sandıqlar
        for i, c in enumerate(self.chests):
            if not c["solved"]:
                self._draw_chest(surf, c["wx"], FLOOR_Y - CHEST_H - 2)

        # Çıxış qapısı
        draw_rounded_rect(surf, (80,40,20), (SW-80, FLOOR_Y-90, 55, 90), 5)
        render_text_center(surf, "ÇIXIŞ", fonts["sm"], C_GOLD, SW-52, FLOOR_Y-45)

    def _draw_chest(self, surf, x, y):
        # Adi sandıq
        draw_rounded_rect(surf, (101,67,33), (x, y, CHEST_W, CHEST_H), 4)
        draw_rounded_rect(surf, (139,90,43), (x, y, CHEST_W, CHEST_H//2), 4)
        pygame.draw.rect(surf, (80,50,20), (x, y, CHEST_W, CHEST_H), 2, border_radius=4)
        pygame.draw.rect(surf, C_GOLD, (x+CHEST_W//2-5, y+CHEST_H//2-5, 10, 10), border_radius=3)
        pygame.draw.circle(surf, C_GOLD, (x+CHEST_W//2, y+CHEST_H//2+2), 4)


# ─────────────────────────────────────────────
# MODAL / SUAL PANELİ
# ─────────────────────────────────────────────
class QuestionModal:
    def __init__(self, chest, fonts):
        self.chest = chest
        self.q = chest["q"]
        self.fonts = fonts
        self.answer = ""
        self.wrong = 0
        self.show_hint = False
        self.feedback = ""       # "correct" | "wrong" | ""
        self.feedback_t = 0
        self.active = True
        self.shake = 0

    def handle_event(self, ev):
        if ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_ESCAPE:
                self.active = False
                return None
            elif ev.key == pygame.K_BACKSPACE:
                self.answer = self.answer[:-1]
            elif ev.key == pygame.K_RETURN:
                return self._check()
            elif ev.unicode.isprintable() and len(self.answer) < 12:
                self.answer += ev.unicode
        return None

    def _check(self):
        if self.answer.strip().lower() == self.q["ans"].lower():
            self.feedback = "correct"
            self.feedback_t = 60
            return "correct"
        else:
            self.wrong += 1
            self.answer = ""
            self.feedback = "wrong"
            self.feedback_t = 40
            self.shake = 12
            if self.wrong >= 3:
                self.show_hint = True
            return "wrong"

    def update(self):
        if self.feedback_t > 0: self.feedback_t -= 1
        else: self.feedback = ""
        if self.shake > 0: self.shake -= 2

    def draw(self, surf):
        # Arxa plan soluklaşdırma
        overlay = pygame.Surface((SW, SH), pygame.SRCALPHA)
        overlay.fill((0,0,0,150))
        surf.blit(overlay, (0,0))

        off = random.randint(-self.shake, self.shake) if self.shake > 0 else 0
        mx, my = SW//2 + off, SH//2
        bw, bh = 520, 300
        bx, by = mx-bw//2, my-bh//2

        # Panel
        draw_rounded_rect(surf, (25,25,50), (bx,by,bw,bh), 18, alpha=245)
        pygame.draw.rect(surf, C_GOLD, (bx,by,bw,bh), 2, border_radius=18)

        # Başlıq
        render_text_center(surf, "📦  SANDIQ  📦", self.fonts["md"], C_GOLD, mx, by+32)
        pygame.draw.line(surf, C_GOLD, (bx+20, by+52), (bx+bw-20, by+52), 1)

        # Sual
        q_text = self.q["text"]
        render_text_center(surf, q_text, self.fonts["md"], C_WHITE, mx, by+90)

        # Giriş sahəsi
        iw, ih = 300, 42
        ix, iy = mx-iw//2, by+125
        border_col = C_GREEN if self.feedback=="correct" else C_RED if self.feedback=="wrong" else (100,100,150)
        draw_rounded_rect(surf, (40,40,70), (ix, iy, iw, ih), 8)
        pygame.draw.rect(surf, border_col, (ix, iy, iw, ih), 2, border_radius=8)

        cursor = "|" if pygame.time.get_ticks()//500 % 2 == 0 else ""
        render_text_center(surf, self.answer + cursor, self.fonts["lg"], C_WHITE, mx, iy+ih//2)

        # Feedback
        if self.feedback == "correct":
            render_text_center(surf, "✓ Düzgündür!", self.fonts["md"], C_GREEN, mx, by+188)
        elif self.feedback == "wrong":
            render_text_center(surf, "✗ Səhvdir, yenidən cəhd et", self.fonts["sm"], C_RED, mx, by+188)

        # İpucu
        if self.show_hint:
            hint_txt = f"İpucu: {self.q['hint']}"
            render_text_center(surf, hint_txt, self.fonts["sm"], C_HINT, mx, by+215)

        # XP məlumatı
        render_text_center(surf, f"+{self.q['xp']} XP qazanacaqsınız", self.fonts["sm"], (150,150,200), mx, by+248)

        # Alt mətn
        render_text_center(surf, "Enter → Təsdiq   |   ESC → Çıx", self.fonts["sm"], (100,100,140), mx, by+278)

# ─────────────────────────────────────────────
# LABORATORİYA
# ─────────────────────────────────────────────
class Lab:
    CHEMS = ["HCl", "NaOH", "Fenolftalein", "KI", "Pb(NO₃)₂", "CH₃COOH", "NaHCO₃", "Zn", "CuSO₄"]
    BTN_W, BTN_H = 100, 36

    def __init__(self, fonts, particles):
        self.fonts = fonts
        self.particles = particles
        self.selected = []
        self.result_text = "İki maddə seçin..."
        self.result_col = (180, 180, 220)
        self.liquid_col = (70, 130, 180)
        self.bubble_t = 0
        self.bubbles = []

    def handle_event(self, ev):
        if ev.type == pygame.KEYDOWN and ev.key == pygame.K_ESCAPE:
            return "exit"
        if ev.type == pygame.MOUSEBUTTONDOWN:
            mx, my = ev.pos
            # Maddə düymələri yoxlaması
            for i, name in enumerate(self.CHEMS):
                bx = 30 + (i % 5) * (self.BTN_W + 12)
                by = 110 + (i // 5) * (self.BTN_H + 10)
                if bx <= mx <= bx+self.BTN_W and by <= my <= by+self.BTN_H:
                    self._pick(name)
            
            # TƏMİZLƏ düyməsi koordinat düzəlişi (draw-dakı 530 koordinatı ilə uyğunlaşdırıldı)
            if 440 <= mx <= 560 and 530 <= my <= 566:
                self._reset()
        return None

    def _pick(self, name):
        if len(self.selected) >= 2:
            return
        if name not in self.selected:
            self.selected.append(name)
        if len(self.selected) == 1:
            self.result_text = f"{name} seçildi. İkinci maddəni seçin..."
            self.result_col = (180,220,255)
        elif len(self.selected) == 2:
            self._react()

    def _react(self):
        c1, c2 = self.selected
        res = REACTIONS.get((c1,c2)) or REACTIONS.get((c2,c1))
        if res:
            self.result_text = f"{res['res']}  —  {res['desc']}"
            self.result_col = C_GREEN
            self.liquid_col = res["color"]
            # Köpük effekti
            for _ in range(20):
                self.bubbles.append([random.randint(380,620), 490, random.uniform(-0.5,0.5), random.uniform(-2,-0.5)])
            self.particles.emit(SW//2, 400, res["color"], count=30)
        else:
            self.result_text = f"{c1} + {c2} → Reaksiya baş vermir"
            self.result_col = (255,150,100)
            self.liquid_col = (100,120,140)

    def _reset(self):
        self.selected = []
        self.result_text = "İki maddə seçin..."
        self.result_col = (180,180,220)
        self.liquid_col = (70,130,180)
        self.bubbles = []

    def update(self):
        self.bubble_t += 1
        for b in self.bubbles:
            b[0] += b[2]; b[1] += b[3]
        self.bubbles = [b for b in self.bubbles if b[1] > 320]

    def draw(self, surf):
        # Arxa plan
        draw_gradient_rect(surf, (10,15,35), (20,30,60), (0,0,SW,SH))

        # Başlıq
        render_text_center(surf, "🔬  KİMYA LABORATORİYASI  🔬", self.fonts["lg"], C_GOLD, SW//2, 45)
        pygame.draw.line(surf, C_GOLD, (50, 70), (SW-50, 70), 1)

        # Maddə düymələri
        for i, name in enumerate(self.CHEMS):
            bx = 30 + (i % 5) * (self.BTN_W + 12)
            by = 110 + (i // 5) * (self.BTN_H + 10)
            sel = name in self.selected
            col = C_GOLD if sel else (50,80,130)
            draw_rounded_rect(surf, col, (bx, by, self.BTN_W, self.BTN_H), 8)
            pygame.draw.rect(surf, C_WHITE if sel else (100,140,200),
                             (bx, by, self.BTN_W, self.BTN_H), 1, border_radius=8)
            render_text_center(surf, name, self.fonts["sm"],
                               C_BLACK if sel else C_WHITE, bx+self.BTN_W//2, by+self.BTN_H//2)

        # Kimyəvi stəkan (beaker)
        bkx, bky, bkw, bkh = 390, 280, 220, 200
        # Stəkan gövdəsi
        pts = [(bkx+10, bky), (bkx+bkw-10, bky),
               (bkx+bkw, bky+bkh), (bkx, bky+bkh)]
        pygame.draw.polygon(surf, (150,200,255,80), pts)
        pygame.draw.polygon(surf, (200,230,255), pts, 3)
        # Stəkan "ağzı"
        pygame.draw.ellipse(surf, (180,220,255), (bkx+5, bky-8, bkw-10, 20), 2)

        # Maye
        liq_h = int(120 * min(len(self.selected)+0.3, 1.8) / 2)
        liq_y = bky + bkh - liq_h
        liq_surf = pygame.Surface((bkw-20, liq_h), pygame.SRCALPHA)
        liq_col_a = (*self.liquid_col, 200)
        liq_surf.fill(liq_col_a)
        surf.blit(liq_surf, (bkx+10, liq_y))

        # Köpükcüklər
        for b in self.bubbles:
            r = random.randint(2,5)
            pygame.draw.circle(surf, (255,255,255,120), (int(b[0]), int(b[1])), r, 1)

        # Nəticə mətni
        draw_rounded_rect(surf, (20,20,45), (50, 465, SW-100, 50), 10, alpha=220)
        render_text_center(surf, self.result_text, self.fonts["sm"], self.result_col, SW//2, 490)

        # Düymələr
        draw_rounded_rect(surf, C_RED, (440, 530, 120, 36), 8)
        render_text_center(surf, "🔄 TƏMİZLƏ", self.fonts["sm"], C_WHITE, 500, 548)

        # ESC ipucu
        render_text_center(surf, "ESC — geri qayıt", self.fonts["sm"], (100,100,140), SW//2, SH-18)

# ─────────────────────────────────────────────
# ELEMENT QUİZİ — DÜZƏLDİLMİŞ VERSİYA
# ─────────────────────────────────────────────
class ElementQuiz:
    def __init__(self, fonts):
        self.fonts = fonts
        self.mode = 1   # 1: ad→simvol, 2: simvol→ad
        self.items = list(ELEMENTS.items())
        random.shuffle(self.items)
        self.idx = 0
        self.answer = ""
        self.feedback = ""       
        self.feedback_t = 0
        self.score = 0
        self.total = 0
        self.streak = 0
        self.best_streak = 0
        self.attempts = 0        
        self.max_attempts = 3    
        self.waiting_next = False  
        self.correct_answer = ""   

    def current(self):
        return self.items[self.idx]

    def handle_event(self, ev):
        if ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_ESCAPE: 
                return "exit"
            elif ev.key == pygame.K_TAB:
                self.mode = 2 if self.mode==1 else 1
                random.shuffle(self.items)
                self.idx = 0
                self.answer = ""
                self.attempts = 0
                self.waiting_next = False
                self.feedback = ""
                self.feedback_t = 0
            elif ev.key == pygame.K_BACKSPACE: 
                self.answer = self.answer[:-1]
            elif ev.key == pygame.K_RETURN: 
                self._check()
            elif ev.unicode.isprintable() and len(self.answer) < 10:
                self.answer += ev.unicode
        return None

    def _check(self):
        name, sym = self.current()
        if self.mode == 1:
            correct = self.answer.strip().lower() == sym.lower()
        else:
            correct = self.answer.strip().lower() == name.lower()

        self.total += 1

        if correct:
            self.score += 1
            self.streak += 1
            self.best_streak = max(self.streak, self.best_streak)
            self.feedback = "correct"
            self.feedback_t = 40 
            self._next_question() # Düzdürsə birbaşa növbəti suala keçir
        else:
            self.streak = 0
            self.attempts += 1
            if self.attempts >= self.max_attempts:
                self.feedback = "attempts_over"
                self.feedback_t = 60
                self._next_question() # 3 cəhd bitdisə növbəti suala keçir
            else:
                self.feedback = "wrong"
                self.feedback_t = 40
                self.answer = "" 

    def _next_question(self):
        self.idx = (self.idx + 1) % len(self.items)
        self.answer = ""
        self.attempts = 0

    def update(self):
        if self.feedback_t > 0: 
            self.feedback_t -= 1
        else: 
            self.feedback = ""

    def draw(self, surf):
        draw_gradient_rect(surf, (15,5,40), (30,15,70), (0,0,SW,SH))

        render_text_center(surf, "⚗  ELEMENT QUİZİ  ⚗", self.fonts["lg"], C_GOLD, SW//2, 45)
        pygame.draw.line(surf, C_GOLD, (50,70), (SW-50,70), 1)

        mode_col = C_PURPLE if self.mode==2 else C_GREEN
        draw_rounded_rect(surf, mode_col, (SW-185, 15, 170, 36), 8)
        mode_lbl = "Rejim: Simvol→Ad" if self.mode==2 else "Rejim: Ad→Simvol"
        render_text_center(surf, mode_lbl, self.fonts["sm"], C_WHITE, SW-100, 33)

        acc = int(self.score/self.total*100) if self.total>0 else 0
        render_text(surf, f"Düzgün: {self.score}/{self.total}  ({acc}%)", self.fonts["sm"], (180,180,220), 30, 88)
        render_text(surf, f"Ardıcıl: {self.streak}  (Rekord: {self.best_streak})", self.fonts["sm"], C_GOLD, 30, 112)

        name, sym = self.current()
        question = name if self.mode==1 else sym.upper()
        bw, bh = 480, 180
        bx, by = SW//2-bw//2, 150
        draw_rounded_rect(surf, (30,30,65), (bx,by,bw,bh), 20, alpha=230)
        pygame.draw.rect(surf, C_GOLD, (bx,by,bw,bh), 2, border_radius=20)

        lbl = "Simvolu nədir?" if self.mode==1 else "Bu element nədir?"
        render_text_center(surf, lbl, self.fonts["sm"], (150,150,200), SW//2, by+30)
        render_text_center(surf, question, self.fonts["xl"], C_WHITE, SW//2, by+105)

        # Giriş sahəsi
        iw, ih = 280, 48
        ix, iy = SW//2-iw//2, 360
        border_col = C_RED if self.feedback=="wrong" else (100,100,160)
        draw_rounded_rect(surf, (35,35,65), (ix,iy,iw,ih), 10)
        pygame.draw.rect(surf, border_col, (ix,iy,iw,ih), 2, border_radius=10)
        cursor = "|" if pygame.time.get_ticks()//500%2==0 else ""
        render_text_center(surf, self.answer+cursor, self.fonts["lg"], C_WHITE, SW//2, iy+ih//2)

        # Feedback mesajları (Cavabı göstərmədən)
        if self.feedback == "correct":
            render_text_center(surf, "✓ Afərin! Düzdür.", self.fonts["md"], C_GREEN, SW//2, 440)
        elif self.feedback == "wrong":
            remaining = self.max_attempts - self.attempts
            render_text_center(surf, f"✗ Səhvdir! Qalan cəhd: {remaining}", self.fonts["md"], C_RED, SW//2, 440)
        elif self.feedback == "attempts_over":
            render_text_center(surf, "✗ Şansınız bitdi, növbəti sual.", self.fonts["md"], C_ORANGE, SW//2, 440)

        # Cəhd göstəricisi
        for i in range(self.max_attempts):
            cx = SW//2 - 40 + i * 40
            cy = 500
            col = C_RED if i < self.attempts else (80, 80, 120)
            pygame.draw.circle(surf, col, (cx, cy), 10)
            pygame.draw.circle(surf, (150,150,180), (cx, cy), 10, 2)

        if self.streak >= 3:
            flame = "🔥" * min(self.streak, 5)
            render_text_center(surf, flame, self.fonts["md"], C_ORANGE, SW//2, 540)

        render_text_center(surf, "TAB → Rejim dəyiş   |   ESC → Geri", self.fonts["sm"], (100,100,140), SW//2, SH-18)
# ─────────────────────────────────────────────
# 2D DÜNYA OYUNU
# ─────────────────────────────────────────────
class World2D:
    HOUSE_SPACING = 420
    NUM_HOUSES = 14
    XP_GOAL = 300
    FLOOR_Y = FLOOR_Y

    def __init__(self, fonts, particles):
        self.fonts = fonts
        self.particles = particles

        # Adi suallar hovuzu — 28 lazımdır (14 ev × 2), pool-da 20 var, shuffle + cycle
        pool = list(QUEST_POOL)
        random.shuffle(pool)
        # Kifayət olmasa iki dəfə əlavə et
        if len(pool) < self.NUM_HOUSES * 2:
            extra = list(QUEST_POOL)
            random.shuffle(extra)
            pool += extra
        pool_iter = iter(pool)

        self.houses = []
        for i in range(self.NUM_HOUSES):
            wx = 600 + i * self.HOUSE_SPACING
            q1 = next(pool_iter)
            q2 = next(pool_iter)
            self.houses.append(House(wx, [q1, q2]))

        self.player = Player(200, self.FLOOR_Y - Player.H)
        self.cam_x = 0
        self.xp = 0
        self.in_house = None       # House obyekti və ya None
        self.active_house = None   # yaxınlıqdakı ev
        self.modal = None          # QuestionModal
        self.stars = [(random.randint(0,SW), random.randint(0,200), random.random()) for _ in range(80)]
        self.clouds = [{"x": random.randint(0,3000), "y": random.randint(30,160), "s": random.uniform(0.6,1.2)} for _ in range(12)]
        self.trees = [{"wx": 100+i*280+random.randint(-40,40), "h": random.randint(60,110)} for i in range(30)]

    def handle_event(self, ev):
        # Modal açıqdırsa
        if self.modal:
            result = self.modal.handle_event(ev)
            if result == "correct":
                q = self.modal.chest
                q["solved"] = True
                gained = self.modal.q["xp"]
                self.xp += gained
                self.particles.emit(SW//2, SH//2, C_GOLD, count=40)
                self.modal = None
                if self.xp >= self.XP_GOAL:
                    pass  # Lab açılır
            elif result == "wrong":
                pass
            elif not self.modal.active:
                self.modal = None
            return None

        if ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_ESCAPE:
                if self.in_house:
                    self.exit_house()
                else:
                    return "menu"
            elif ev.key in (pygame.K_e, pygame.K_RETURN):
                self._interact()
            elif ev.key == pygame.K_q and self.in_house:
                self.exit_house()
        return None

    def _interact(self):
        if self.in_house is None:
            # Qapıya yaxınlıq yoxlaması
            for h in self.houses:
                sx = h.door_wx - self.cam_x
                px_screen = self.player.x - self.cam_x if False else SW//2
                # Dünya koordinatlarında yoxla
                if abs(self.player.x - h.door_wx) < 60:
                    self.enter_house(h)
                    return
        else:
            h = self.in_house
            for chest in h.chests:
                if not chest["solved"] and abs(self.player.x - chest["wx"]) < 60:
                    self.modal = QuestionModal(chest, self.fonts)
                    return

    def enter_house(self, h):
        self.in_house = h
        self.player.x = 80   # qapı tərəfindən (sol)

    def exit_house(self):
        # Oyunçunu evin qapısının sağına yerləşdir
        self.player.x = self.in_house.door_wx + 30
        self.cam_x = self.player.x - SW//3
        self.in_house = None

    def update(self):
        if self.modal:
            self.modal.update()
            return

        keys = pygame.key.get_pressed()

        if self.in_house is None:
            # Açıq dünyada
            old_x = self.player.x
            self.player.update(keys, self.FLOOR_Y, x_min=100)
            # Kamera oyunçuya baxır
            self.cam_x = self.player.x - SW//3

            # Aktiv ev yoxlaması
            self.active_house = None
            for h in self.houses:
                if abs(self.player.x - h.door_wx) < 60:
                    self.active_house = h
                    break
        else:
            # Ev içi
            self.player.update(keys, self.FLOOR_Y, x_min=20, x_max=SW-Player.W-20)
            self.active_house = None

        # Bulud hərəkəti
        for c in self.clouds:
            c["x"] -= 0.3
            if c["x"] < -200: c["x"] = SW + 200

    def draw(self, surf):
        if self.in_house:
            self._draw_interior(surf)
        else:
            self._draw_world(surf)

        self._draw_hud(surf)
        if self.modal:
            self.modal.draw(surf)

    def _draw_world(self, surf):
        # Göy — qradient
        draw_gradient_rect(surf, C_SKY_TOP, C_SKY_BOT, (0,0,SW,SH))

        # Ulduzlar
        t = pygame.time.get_ticks() / 1000.0
        for sx, sy, sp in self.stars:
            br = int(128 + 127*math.sin(t*sp*2))
            pygame.draw.circle(surf, (br,br,br), (sx, sy), 1)

        # Bulud
        for c in self.clouds:
            self._draw_cloud(surf, int(c["x"]), int(c["y"]), c["s"])

        # Ağaclar
        for tr in self.trees:
            tx = tr["wx"] - self.cam_x
            if -50 < tx < SW+50:
                self._draw_tree(surf, tx, self.FLOOR_Y, tr["h"])

        # Torpaq
        draw_gradient_rect(surf, C_GROUND, C_GROUND_DRK, (0, self.FLOOR_Y, SW, SH-self.FLOOR_Y))
        pygame.draw.line(surf, (50,180,50), (0, self.FLOOR_Y), (SW, self.FLOOR_Y), 3)

        # Evlər
        for h in self.houses:
            sx = h.wx - self.cam_x
            if -300 < sx < SW+100:
                h.draw(surf, self.cam_x, self.fonts)

        # Qapı prompt
        if self.active_house:
            psx = SW//3  # oyunçu ekranda sabit görünür
            draw_rounded_rect(surf, C_DARK, (psx-40, self.player.y-50, 80, 26), 8, alpha=180)
            render_text_center(surf, "[E] Gir", self.fonts["sm"], C_WHITE, psx, self.player.y-37)

        # Oyunçu (ekranın 1/3-ündə)
        self.player.draw(surf, SW//3 - Player.W//2, self.player.y)

    def _draw_interior(self, surf):
        self.in_house.draw_interior(surf, self.player.x, self.fonts)

        # Sandıq prompt
        for chest in self.in_house.chests:
            if not chest["solved"] and abs(self.player.x - chest["wx"]) < 60:
                draw_rounded_rect(surf, C_DARK, (int(self.player.x)-45, self.player.y-50, 100, 26), 8, alpha=180)
                render_text_center(surf, "[E] Aç", self.fonts["sm"], C_WHITE,
                                   int(self.player.x), self.player.y-37)

        # Oyunçu (real x mövqeyində)
        self.player.draw(surf, self.player.x - Player.W//2, self.player.y)

        # Çıxış promptu
        if self.player.x > SW - 120:
            draw_rounded_rect(surf, C_DARK, (SW-130, self.player.y-50, 110, 26), 8, alpha=180)
            render_text_center(surf, "[Q/ESC] Çıx", self.fonts["sm"], C_WHITE, SW-75, self.player.y-37)

    def _draw_hud(self, surf):
        # XP bar
        bw = 260
        draw_rounded_rect(surf, (20,20,45), (15,15,bw,34), 8, alpha=200)
        filled = min(int((self.xp / self.XP_GOAL) * (bw-4)), bw-4)
        if filled > 0:
            draw_rounded_rect(surf, C_GOLD, (17,17,filled,30), 7)
        pygame.draw.rect(surf, C_GOLD, (15,15,bw,34), 2, border_radius=8)
        render_text_center(surf, f"XP: {self.xp} / {self.XP_GOAL}", self.fonts["sm"], C_WHITE, 15+bw//2, 32)

        # Lab düyməsi
        if self.xp >= self.XP_GOAL:
            lab_col = C_GREEN
            draw_rounded_rect(surf, lab_col, (SW-195,10,180,36), 8)
            render_text_center(surf, "🧪  LABORATORİYA", self.fonts["sm"], C_BLACK, SW-105, 28)
        else:
            draw_rounded_rect(surf, (60,60,80), (SW-195,10,180,36), 8, alpha=160)
            render_text_center(surf, f"Lab: {self.xp}/{self.XP_GOAL} XP", self.fonts["sm"], (140,140,160), SW-105, 28)

        # Nəzarət ipucusu
        if not self.in_house:
            render_text(surf, "← → Hərəkət  |  SPACE Zıpla  |  E Gir  |  ESC Menyu", self.fonts["sm"], (200,200,220), 15, SH-22)
        else:
            render_text(surf, "← → Hərəkət  |  E Sandıq  |  Q/ESC Çıx", self.fonts["sm"], (200,200,220), 15, SH-22)

    def _draw_cloud(self, surf, x, y, scale):
        s = pygame.Surface((int(120*scale), int(50*scale)), pygame.SRCALPHA)
        for ox, oy, r in [(20,25,20),(40,15,28),(70,15,28),(95,22,20),(110,28,18)]:
            pygame.draw.circle(s, (255,255,255,180), (int(ox*scale), int(oy*scale)), int(r*scale))
        surf.blit(s, (x, y))

    def _draw_tree(self, surf, x, fy, h):
        # Gövdə
        pygame.draw.rect(surf, (101,67,33), (x-5, fy-h//3, 10, h//3))
        # Yarpaq
        for lx, ly, lr, lc in [
            (x,      fy-h,       h//3,   (34,139,34)),
            (x,      fy-h*2//3,  h//2+5, (46,139,87)),
            (x,      fy-h//3-10, h//2+8, (56,160,50)),
        ]:
            pygame.draw.circle(surf, lc, (lx, ly), lr)

    def lab_unlocked(self):
        return self.xp >= self.XP_GOAL

# ─────────────────────────────────────────────
# ANA MENYU
# ─────────────────────────────────────────────
class Menu:
    def __init__(self, fonts):
        self.fonts = fonts
        self.t = 0
        self.buttons = [
            {"label":"🌍  2D DÜNYA OYUNU",   "action":"world", "col":C_RED,    "hov":(255,100,100)},
            {"label":"⚗  ELEMENT QUİZİ",    "action":"quiz",  "col":C_BLUE,   "hov":(100,180,255)},
            {"label":"🧪  LABORATORİYA",     "action":"lab",   "col":C_GREEN,  "hov":(100,255,160)},
        ]
        self.hovered = -1

    def handle_event(self, ev):
        if ev.type == pygame.MOUSEMOTION:
            mx, my = ev.pos
            self.hovered = -1
            for i, b in enumerate(self.buttons):
                bx, by = SW//2-170, 230+i*90
                if bx<=mx<=bx+340 and by<=my<=by+58:
                    self.hovered = i
        if ev.type == pygame.MOUSEBUTTONDOWN:
            if 0 <= self.hovered < len(self.buttons):
                return self.buttons[self.hovered]["action"]
        if ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_1: return "world"
            if ev.key == pygame.K_2: return "quiz"
            if ev.key == pygame.K_3: return "lab"
        return None

    def draw(self, surf):
        self.t += 1
        # Arxa plan
        draw_gradient_rect(surf, (8,8,25), (20,20,55), (0,0,SW,SH))

        # Dekorativ dairələr
        for i in range(5):
            r = 80 + i*60
            alpha = int(20 + 10*math.sin(self.t*0.02 + i))
            s = pygame.Surface((r*2, r*2), pygame.SRCALPHA)
            pygame.draw.circle(s, (100,100,200,alpha), (r,r), r, 2)
            surf.blit(s, (SW//2-r, SH//2-r-50))

        # Başlıq
        title_y = 85 + int(6*math.sin(self.t*0.04))
        render_text_center(surf, "⚗", self.fonts["xxl"], C_GOLD, SW//2, title_y-10)
        render_text_center(surf, "KİMYA OYUNU", self.fonts["xl"], C_GOLD, SW//2, title_y+55)
        render_text_center(surf, "Öyrən · Kəşf et · Reaksiya ver", self.fonts["sm"], (150,150,200), SW//2, title_y+95)

        # Düymələr
        for i, b in enumerate(self.buttons):
            bx, by = SW//2-170, 230+i*90
            hover = (i == self.hovered)
            col = b["hov"] if hover else b["col"]
            scale = 1.04 if hover else 1.0
            sw2 = int(340*scale); sh2 = int(58*scale)
            bx2 = SW//2 - sw2//2; by2 = by + (58-sh2)//2
            draw_rounded_rect(surf, col, (bx2, by2, sw2, sh2), 12)
            shadow_s = pygame.Surface((sw2, sh2), pygame.SRCALPHA)
            pygame.draw.rect(shadow_s, (0,0,0,60), (0,0,sw2,sh2), border_radius=12)
            surf.blit(shadow_s, (bx2+4, by2+4))
            render_text_center(surf, b["label"], self.fonts["md"], C_WHITE if not hover else C_BLACK,
                               SW//2, by2+sh2//2)
            if hover:
                pygame.draw.rect(surf, C_WHITE, (bx2,by2,sw2,sh2), 2, border_radius=12)

        # Versiya
        render_text_center(surf, "v2.0 · Pygame  |  1/2/3 — Klaviatura ilə seçin",
                           self.fonts["sm"], (80,80,110), SW//2, SH-20)

# ─────────────────────────────────────────────
# ƏSAS OYUN
# ─────────────────────────────────────────────
def main():
    screen = pygame.display.set_mode((SW, SH))
    pygame.display.set_caption("Kimya Oyunu")
    clock = pygame.time.Clock()

    fonts = load_fonts()
    particles = ParticleSystem()

    state = "menu"      # menu | world | quiz | lab
    menu   = Menu(fonts)
    world  = None
    quiz   = None
    lab    = None

    running = True
    while running:
        dt = clock.tick(FPS)

        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                running = False

            if state == "menu":
                result = menu.handle_event(ev)
                if result == "world":
                    world = World2D(fonts, particles)
                    state = "world"
                elif result == "quiz":
                    quiz = ElementQuiz(fonts)
                    state = "quiz"
                elif result == "lab":
                    lab = Lab(fonts, particles)
                    state = "lab"

            elif state == "world":
                result = world.handle_event(ev)
                if result == "menu":
                    state = "menu"
                # Lab açılışı
                if ev.type == pygame.MOUSEBUTTONDOWN:
                    mx, my = ev.pos
                    if world and world.lab_unlocked():
                        if SW-195<=mx<=SW-15 and 10<=my<=46:
                            lab = Lab(fonts, particles)
                            state = "lab"

            elif state == "quiz":
                result = quiz.handle_event(ev)
                if result == "exit": state = "menu"

            elif state == "lab":
                result = lab.handle_event(ev)
                if result == "exit": state = "menu"

        # Yenilə
        if state == "world" and world:
            world.update()
            particles.update_draw(screen) if False else None  # world.draw-dan sonra
        if state == "quiz" and quiz:
            quiz.update()
        if state == "lab" and lab:
            lab.update()

        # Çək
        if state == "menu":
            menu.draw(screen)
        elif state == "world" and world:
            world.draw(screen)
            particles.update_draw(screen)
        elif state == "quiz" and quiz:
            quiz.draw(screen)
        elif state == "lab" and lab:
            lab.draw(screen)
            particles.update_draw(screen)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
