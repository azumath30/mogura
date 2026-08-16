def start_button_on_click(event):
    """ゲーム開始ボタンがクリックされたときの処理"""
    # ボタンを無効化
    document.getElementById("start_button").disabled = True
    # ゲーム状態の初期化
    game["turns"] = GAME_TURNS # 残りのゲームターン数を初期化
    game["score"] = 0 # スコアを初期化
    # ゲームを開始
    next_turn()

def canvas_on_click(event):
    """Canvasがクリックされたときの処理"""
    # クリックされた位置を取得
    rect = canvas.getBoundingClientRect() # Canvasの位置とサイズを取得
    click_x = event.clientX - rect.left # クリックされたX座標
    click_y = event.clientY - rect.top # クリックされたY座標
    # モグラが出ているかを確認
    if not game["hide"]:
        # モグラの範囲内をクリックしたか？
        if (game["mx"] <= click_x <= game["mx"] + WIDTH and
            game["my"] <= click_y <= game["my"] + WIDTH):
            # スコアを加算
            game["score"] += 1
            # モグラを隠す
            game["hide"] = True
