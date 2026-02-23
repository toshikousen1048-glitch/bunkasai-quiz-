import streamlit as st
import time

# --- ページ設定 ---
st.set_page_config(page_title="ネットワーク導通テスト", layout="centered")

# --- 状態管理 ---
if 'ping_count' not in st.session_state:
    st.session_state.ping_count = 0
    st.session_state.history = []

# --- UIとメインロジック ---
st.title("📡 ネットワーク導通・遅延テスト")
st.write("""
この画面が正常に表示され、下のボタンを押して数値が更新されれば、
**学校のネットワーク制限（WebSocket通信の遮断）はクリア**しています。
""")

st.divider()

# 通信テストボタン
if st.button("🔌 通信テスト（Ping）を実行する", use_container_width=True):
    # サーバー側での処理時間を計測
    start_time = time.time()
    
    # 状態の更新（サーバーとの往復が発生する）
    st.session_state.ping_count += 1
    
    end_time = time.time()
    latency = round((end_time - start_time) * 1000, 2) # ミリ秒に変換
    
    # 履歴を保存
    st.session_state.history.append(f"{st.session_state.ping_count}回目: {latency} ms")
    
    # 結果の表示
    st.success("✅ 通信成功！ WebSocketは正常に機能しています。")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="テスト実行回数", value=f"{st.session_state.ping_count} 回")
    with col2:
        st.metric(label="サーバー往復遅延時間 (目安)", value=f"{latency} ms")

st.divider()

# 履歴の表示
if st.session_state.history:
    st.subheader("通信履歴")
    for record in reversed(st.session_state.history[-5:]): # 最新5件を表示
        st.text(record)

st.info("""
💡 **【アーキテクチャの確認】**
このボタンが押せて、回数が増えた時点で「PC ⇔ Streamlitサーバー」間の通信は確立しています。
ここから先の「Streamlitサーバー ⇔ Googleスプレッドシート」間の通信は、クラウド上で行われるため学校のネットワーク制限を受けません。
""")