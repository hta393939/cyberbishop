
import pyxel
import math
import copy
import random

from res import Res

W, H = 112, 128

GAME_NAME = "memorypoker"
GAME_GENRE = GAME_NAME

MES_Y = 120

CI_GROUND = 3
CI_MAINFONT = pyxel.COLOR_WHITE
# 透明キーインデックス
CI_TR0 = 15


CH_SUBSE = 2
CH_SE = 3


# 128, 32 から 16, 2
EI_OK = 16
EI_NG = 20
EI_MINI = 24
EI_CURSOR = 28

MODE_TITLE = "20TH!"
MODE_PLAY = "play"
MODE_GAME_CLEAR = "CLEAR!"
MODE_GAME_OVER = "GAME OVER"


class InputManager:
  def __init__(self):
    self.lefts = (pyxel.KEY_A, pyxel.KEY_LEFT, pyxel.GAMEPAD1_BUTTON_DPAD_LEFT)
    self.rights = (pyxel.KEY_D, pyxel.KEY_RIGHT, pyxel.GAMEPAD1_BUTTON_DPAD_RIGHT)
    self.ups = (pyxel.KEY_W, pyxel.KEY_UP, pyxel.GAMEPAD1_BUTTON_DPAD_UP)
    self.downs = (pyxel.KEY_S, pyxel.KEY_DOWN, pyxel.GAMEPAD1_BUTTON_DPAD_DOWN)

    self.abuts = (
      pyxel.KEY_Z,
      pyxel.KEY_SPACE,
      pyxel.GAMEPAD1_BUTTON_A,
    )
    self.bbuts = (
      pyxel.KEY_X,
      pyxel.GAMEPAD1_BUTTON_B,
    )
    self.cbuts = (
      pyxel.KEY_C,
      pyxel.GAMEPAD1_BUTTON_X,
    )
    self.dbuts = (
      pyxel.KEY_V,
      pyxel.GAMEPAD1_BUTTON_Y,
      pyxel.GAMEPAD1_BUTTON_BACK,
      pyxel.GAMEPAD1_BUTTON_START,
    )

    self.keyss = (self.ups, self.rights, self.downs, self.lefts)
    self.triggerss = (self.abuts, self.bbuts, self.cbuts, self.dbuts)

    self.axes = (
      pyxel.GAMEPAD1_AXIS_LEFTX,
      pyxel.GAMEPAD1_AXIS_LEFTY,
    )

    self.mod_value = 10
    #self.mod_mask = 15
    self.reset()

  def reset(self):
    self.counts = [0] * 8
    self.fires = [False] * 8
    # 上の 0 から
    self.pre_list = []

  def update(self):
    """結果は fires から取得する"""

    for (i, keys) in enumerate(self.keyss):
      kdown = 0
      for k in keys:
        kdown += 1 if pyxel.btn(k) else 0
        #kdown += 1
      if kdown >= 1:
        self.counts[i] += 1
      else:
        self.counts[i] = 0
    
      self.fires[i] = self.counts[i] != 0

    '''
    for (i, triggers) in enumerate(self.triggerss):
      trig = False
      for k in triggers:
        trig = trig or pyxel.btnp(k, 15, 4)
      self.fires[i + 4] = trig
    '''

    for (i, keys) in enumerate(self.triggerss):
      kdown = 0
      for k in keys:
        #kdown += 1 if pyxel.btn(k) else 0
        kdown += 1
      if kdown >= 1:
        self.counts[i + 4] += 1
      else:
        self.counts[i + 4] = 0
    
      self.fires[i + 4] = (self.counts[i + 4] % self.mod_value) == 1

    if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):

      x = pyxel.mouse_x
      y = pyxel.mouse_y
      if y < H * 4 / 8:
        self.fires[0] = True # 上
      if y >= H * 4 / 8:
        self.fires[2] = True # 下

      if x >= W * 6 / 8:
        self.pre_list = [
          2,2,2,2,2, 2,2,2,2,2,
          2,2,2,2,2, 2,2,2,2,2,
          0,0,0,0,0, 0,0,0,0,0,0,0,0,0,0,
          2,2,2,2,2, 2,2,2,2,2,2,2,2,2,2,
          0,0,0,0,0, 0,0,0,0,0,0,0,
          2,2,2,2,2, 2,2,2,2,2,2,2,
          0,0,0,0,0, 0,0,0,0,0,0,0,0,0,0,
          2,2,2,2,2, 2,2,2,2,2,2,2,
          0,0,0,0,0, 0,0,0,0,0,0,0,0,0,0,0,0,0,
          2,2,2,2,2, 2,2,2,2,2,2,2,2,2,2,2,2,2,
          0,0,0,0,0, 0,0,0,0,0,0,0,0,0,0,
          2,2,2,2,2, 2,2,2,2,2,2,2,2,2,2,2,2,2,
          0,0,0,0,0, 0,0,0,0,0,0,0,0,
          2,2,2,2,2, 2,2,2,2,2,2,2,2,
          0,0,0,0,0, 0,0,0,0,0,
          2,2,2,2,2, 2,2,2,2,2,2,2,2,2,2,2,
          0,0,0,0,0, 0,0,0,0,0,0,0,0,0,0,0,
          2,2,2,2,2, 2,2,2,2,2,2,2,2,2,
          0,0,0,0,0, 0,0,0,0,0,0,0,0,0,
          2,2,2,2,2, 2,2,2,2,2,
          0,0,0,0,0, 0,0,0,0,0,0,0,0,0,0,
          2,2,2,2,2, 2,2,2,2,2,2,2,2,2,2,
          0,0,0,0,0, 0,0,0,0,0,0,0,0,0,0,
          2,2,2,2,2, 2,2,2,2,2,
          0,0,0,0,0, 0,0,0,0,0,
          2,2,2,2,2, 2,2,2,2
        ]
      elif x >= W * 6 / 8:
        self.fires[1] = True
      elif x < W * 2 / 8:
        self.fires[3] = True

    if len(self.pre_list) >= 1:
      index = self.pre_list.pop(0)
      self.fires = [False] * 8
      self.fires[index] = True

      self.fires[4] = True if pyxel.frame_count % self.mod_value == 1 else False


class BaseSprite:
  def __init__(self, x, y, w=8, h=8):
    """ コンストラクタ """
    self.x = x
    self.y = y
    self.w = w
    self.h = h
    self.visible = True
    self.timer = -1

  def update(self):
    """ 更新処理 """
    if self.timer > 0:
      self.timer -= 1
      if self.timer == 0:
        self.timer = -1
        self.visible = False
      else:
        self.visible = True


  def draw(self):
    """ 描画処理(派生クラスで実装) """
    pass


class ShotSprite(BaseSprite):
  def __init__(self, x, y):
    super().__init__(x, y, 16, 8)
    self.vx = 1
    self.enabled = True

  def update(self):
    super().update()
    self.x += self.vx
    if self.x >= W + 16:
      self.enabled = False


  def draw(self):
    pyxel.blt(self.x, self.y, 0,
      224 + 16, 64, self.w, self.h, CI_TR0)

class BossSprite(BaseSprite):
  def __init__(self, x, y):
    super().__init__(x, y, 16, 16)

  def draw(self):
    topo = pyxel.frame_count % 32
    u = 160 + (0 if topo < 16 else 16)
    pyxel.blt(self.x, self.y, 0,
      u, 64, self.w, self.h, CI_TR0)


class KeepSprite(BaseSprite):
  def __init__(self, x, y, u, v):
    """ コンストラクタ """
    super().__init__(x, y)
    self.u = u
    self.v = v
    self.max = 8 * 4
    self.count = 0

  def update(self):
    if self.count >= self.max:
      self.visible = False

  def draw(self):
    """ 描画処理 """
    if not self.visible:
      return

    index = self.count // 8

    pyxel.blt(self.x, self.y, 0,
      self.u + index * 8, self.v, self.w, self.h, CI_TR0)
    self.count += 1


class PlayerSprite(BaseSprite):

  def __init__(self, x, y):
    """ コンストラクタ """
    super().__init__(x, y, 16, 16)

  def update(self, fires):
    """ 更新処理 """
    super().update()

    # 移動
    dx = 0
    dy = 0

    if fires[3]:
      dx = -1
    if fires[1]:
      dx = 1
    if fires[0]:
      dy = -1
    if fires[2]:
      dy = 1

    #if dx != 0: # 横優先で斜め不可
    #  dy = 0

    self.x += dx
    self.y += dy
    if self.x < 0:
      self.x = 0
      dx = 0
    elif self.x >= W:
      self.x = W - 1
      dx = 0
    if self.y < 0:
      self.y = 0
      dy = 0
    elif self.y > H:
      self.y = H
      dy = 0


  def draw(self):
    """ 描画処理 128, 48,   144, 64 """
    pyxel.blt(self.x, self.y, 0,
      144, 64, self.w, self.h, CI_TR0)

# Game
class Game:
  def __init__(self):
    """ コンストラクタ """

    # スコアを初期化
    self.gain = 0.04
    self.first_gen = True


    # ゲームモード
    self.game_mode = MODE_PLAY

    # プレイヤーを初期化
    self.player = PlayerSprite(0, 0)
    self.boss = BossSprite(80, 48)

    self.shots = []
    self.nicos = []
    self.effs = []

    self.input_manager = InputManager()

    # ステージを初期化
    self.reset()

    # Pyxelの起動
    pyxel.init(W, H, title="nico")
    pyxel.mouse(True)  
    pyxel.load("my_resource.pyxres")
    #pyxel.playm(1, loop=False)
    pyxel.run(self.update, self.draw)

    # my_resource.pyxpal 取りに行ってるんだが??  


  def update(self):
    """ 更新処理 """

    self.input_manager.update()

    # プレイヤーを更新
    self.player.update(self.input_manager.fires)

    # コントロール
    self.control()

    # プレイ中判定
    if self.game_mode != MODE_PLAY: return

    self.boss.update()

    for shot in self.shots:
      shot.update()
    num = len(self.shots)
    for i in range(num):
      index = num - 1 - i
      if not self.shots[index].enabled:
        self.shots.pop(index)

    self.hittest()

    for nico in self.nicos:
      nico.update()

    for eff in self.effs:
      eff.update()

  def drawui(self):
    str = '      {:04}'.format(self.score)
    self.text(str, W - 16, 16, anchor_x='right')
    # スコアを描画


  def draw(self):
    """ 描画処理 """
    pyxel.cls(CI_GROUND)

    for i in range(14):
      pyxel.blt(0, (i + 1) * 8, 0,
        240, 72,
        8, 8, CI_TR0)
      pyxel.blt(W - 8, (i + 1) * 8, 0,
        240, 72,
        8, 8, CI_TR0)

      pyxel.blt(i * 8, 0, 0,
        240, 72,
        8, 8, CI_TR0)
      pyxel.blt(i * 8, H - 8, 0,
        240, 72,
        8, 8, CI_TR0)

    self.boss.draw()

    for nico in self.nicos:
      nico.draw()

    if self.game_mode != MODE_GAME_CLEAR:
      for shot in self.shots:
        shot.draw()

      for v in self.effs:
        v.draw()

    # プレイヤーを描画
    self.player.draw()

    # メッセージ
    if self.game_mode == MODE_PLAY:
      #msg = "CLICK TO PLAY"
      #pyxel.text(W/2-len(msg)*2, MES_Y, msg, CI_MAINFONT)

      if self.first_gen:
        self.first_gen = False
        #pyxel.

    elif self.game_mode == MODE_GAME_OVER:
      msg = "GAME OVER"
      px = W/2 - len(msg) * 2
      pyxel.rect(px - 2, MES_Y - 2, len(msg) * 4 + 2, 8, 8)
      pyxel.text(px, MES_Y, msg, CI_MAINFONT)
    elif self.game_mode == MODE_GAME_CLEAR:
      #px = W/2 - len(msg) * 2
      #pyxel.rect(px - 2, MES_Y - 2, len(msg) * 4 + 2, 8, 1)
      if (pyxel.frame_count % 32) < 16:
        pyxel.pal(pyxel.COLOR_WHITE, pyxel.COLOR_RED)
      else:
        pyxel.pal(pyxel.COLOR_WHITE, pyxel.COLOR_WHITE)
      self.text('20 YEARS', W//2, H - 40, anchor_x='center', anchor_y='bottom')
      self.text('OMEDETO-', W//2, H - 24, anchor_x='center', anchor_y='bottom')

    self.drawui()
    pyxel.pal()

    str = 'SCORE     '
    self.text(str, W - 16, 16, anchor_x='right')



  def reset(self):
    """ ステージを初期化 """

    self.score = 525
    self.fail_count = 0

    for eff in self.effs:
      eff.visible = False

    # カーソル
    self.player.x = 16
    self.player.y = 32


  def control(self):
    """ コントロール """

    if self.game_mode == MODE_PLAY:
      self.play_control()


  def play_control(self):
    self.fail_count -= 1
    if self.fail_count == 0:
      # 時間で発動するイベント処理
      pass

    fires = self.input_manager.fires
    abut = fires[4]
    if abut:
      self.fire()



  def fire(self):
    pyxel.play(CH_SE, Res.SE_SHOT22)


    bx = self.player.x
    by = self.player.y
    bx += 16
    by += 4
    shot = ShotSprite(bx, by)
    self.shots.append(shot)


  def hittest(self):
    bx = self.boss.x
    by = self.boss.y

    hs = []

    num = len(self.shots)
    for i in range(num):
      index = num - 1 - i
      shot = self.shots[index]
      # intersect
      x = shot.x
      y = shot.y

      # 
      sox = 2
      sw = 9 - 4
      soy = 2
      sh = 4

      box = 1
      bw = 16 - 2
      boy = 2
      bh = 16 - 4

      if x + sox + sw - 1 >= bx + box and bx + box + bw - 1 >= x + sox:
        if y + soy + sh - 1 >= by + boy and by + boy + bh - 1 >= y + soy:
          hs.append(self.shots.pop(index))

    if len(hs) <= 0:
      return

    pyxel.play(CH_SUBSE, Res.SE_PING27)

    for i, shot in enumerate(hs):
      self.score += 100
      if self.score >= 2525:
        self.score = 2525
        if self.game_mode != MODE_GAME_CLEAR:
          #self.game_mode = MODE_GAME_CLEAR
          self.cleared()
          pyxel.playm(1, loop=False)
      else:
        x = shot.x + 1 + pyxel.rndi(-1, 1)
        y = shot.y + pyxel.rndi(-1, 1)
        eff = KeepSprite(x, y, 224, 48)
        self.effs.append(eff)

  def cleared(self):
    self.game_mode = MODE_GAME_CLEAR
    for shot in self.shots:
      shot.visible = False

  def text(self, text, x, y, anchor_x='left', anchor_y='top'):
    chis = [ord(ch) for ch in text]
    num = len(chis)
    px = x
    if anchor_x == 'center':
      px = x - num * 4
    elif anchor_x == 'right':
      px = x - num * 8
    py = y
    if anchor_y == 'center':
      py = y - 4
    elif anchor_y == 'bottom':
      py = y - 8
    for chi in chis:
      bx = chi & 15
      by = chi // 16
      pyxel.blt(px, py, 0,
        bx * 8, by * 8,
        8, 8, 0)
      px += 8


def main():
    """ メイン処理 """
    Game()

if __name__ == "__main__":
    main()

