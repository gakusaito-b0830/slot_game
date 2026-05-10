from microbit import *

# スロットを動かすかどうか
on = 1
# 配列の順番をインデックス(index)と呼びます
index = 0
# 速さを決める
sokudo = 500
# 時間の変数
zikan = 0
# スコアを決める
score = 0

icons = [
        Image.ARROW_E,
        Image.ARROW_N,
        Image.ARROW_NE,
        Image.ARROW_NW,
        Image.HEART,
        Image.ARROW_S,
        Image.ARROW_SE,
        Image.ARROW_SW,
        Image.ARROW_W,
        Image.NO
]

while True:
        if button_a.was_pressed():
                if on == 1:
                        on = 0
                        if index == 5:
                                audio.play(Sound.HAPPY)
                                sokudo -= 10
                                display.show(int(zikan / 1000))
                                sleep(1000)
                                score += 9000 - zikan
                                display.show('SCORE=')
                                display.show(score)
                                zikan = 0
                else:
                        on = 1
        if on == 1:
                display.show(icons[index])
                index += 1
                zikan += sokudo
                if index >= len(icons):
                        index = 0
                sleep(sokudo)
        if score <= -1:
                display.scroll('GAMEOVER')
                audio.play(Sound.SAD)
