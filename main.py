# type: ignore
import random
from js import setTimeout, document

# 定数の宣言
GMAE_TURNS = 30 # ゲーム終了までのターン数
INTERVAL = 1000 # モグラが出現する間隔（ミリ秒）
WIDTH = 50 # モグラのサイズ（正方形の一辺の長さ）

# info要素の取得
info = document.getElementById("info") # 情報表示用の要素を取得
# Canvasの取得
canvas = document.getElementById("canvas") # Canvas要素を取得
context = canvas.getContext("2d") # Canvasの描画コンテキストを取得
# ゲーム全体の流れを辞書型変数で管理
game = {
    "turns": GAME_TURNS, # 残りのゲームターン数
    "score": 0, # スコア
    "mx": 0, # モグラのX座標
    "my": 0, # モグラのY座標
    "hide": True, # モグラが隠れているかどうかのフラグ
} 

def next_turn():
    """次のターンに進める関数"""
    # 残り絵のターン数を確認
    if game["turns"] <= 0:
        game_over()
        return
    game["turns"] -= 1 # 残りターン数を1減らす
    # モグラの状態を変更して画面を描画
    updaet_mogura()
    update_screen()
    # 次回のタイマーをセット
    setTimeout(next_turn, INTERVAL)

def update_mogura():
    """モグラの状態を更新する関数"""
    # モグラが頭を出すかを更新
    game["hide"] = not game["hide"]
    if not game["hide"]:
        # モグラの位置をランダムに決定する
        game["mx"] = random.randint(0, canvas.width - WIDTH)
        game["my"] = random.randint(0, canvas.height - WIDTH)

def update_screen():
    """ゲーム画面の更新処理する関数"""
    # 画面をクリア
    cntext.clearTect(0, 0, canvas.width, canvas.height)
    # モグラを描画
    if not game["hide"]:
        context.fillStyle = "brown"
        context.fillRect(game["mx"], game["my"], WIDTH, WIDTH)
    # スコアを更新
    info.innerText = (f"スコア: {game['score']}点 /"
                      f"残り時間: {game['turns']}")

def game_over():
    """ゲーム終了処理を行う関数"""
    # 最終スコアを表示
    info.innerText = f"モグラ叩き終了: スコア {game['score']}点"
    # ゲーム開始ボタンを有効化
    document.getElementById("start_buton").disabled = False
