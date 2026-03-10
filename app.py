import os
from datetime import datetime

import pandas as pd
import streamlit as st

st.set_page_config(page_title="大学野球 打者分析アプリ", layout="wide")

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "batting_data.csv")

COURSE_OPTIONS = [
    "インコース高め",
    "インコース真ん中",
    "インコース低め",
    "真ん中高め",
    "ど真ん中",
    "真ん中低め",
    "アウトコース高め",
    "アウトコース真ん中",
    "アウトコース低め",
]

RESULT_OPTIONS = [
    "見逃し三振",
    "空振り三振",
    "四球",
    "死球",
    "一塁方向ゴロアウト",
    "一塁方向フライアウト",
    "一塁方向内野安打",
    "一塁方向ヒット",
    "二塁（ライト）方向ゴロアウト",
    "二塁（ライト）方向フライアウト",
    "二塁（ライト）方向内野安打",
    "二塁（ライト）方向ヒット",
    "投手ゴロアウト",
    "センター方向フライアウト",
    "センター方向ヒット",
    "遊撃（レフト）方向ゴロアウト",
    "遊撃（レフト）方向フライアウト",
    "遊撃（レフト）方向内野安打",
    "遊撃（レフト）方向ヒット",
    "3塁方向ゴロアウト",
    "3塁方向フライアウト",
    "3塁方向内野安打",
    "3塁方向ヒット",
]

DIRECTION_OPTIONS = [
    "3塁方向",
    "遊撃（レフト）方向",
    "センター方向",
    "二塁（ライト）方向",
    "一塁方向",
]


def ensure_data_file():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(DATA_FILE):
        df = pd.DataFrame(columns=[
            "timestamp",
            "batter_name",
            "batter_side",
            "course",
            "course_horizontal",
            "course_vertical",
            "pitch_number",
            "atbat_result",
            "result_category",
            "hit_direction",
            "batted_ball_type",
            "is_batted_ball",
            "is_hit",
            "is_infield_hit",
            "is_at_bat",
            "is_contact",
        ])
        df.to_csv(DATA_FILE, index=False, encoding="utf-8-sig")


def parse_course(course: str):
    mapping = {
        "インコース高め": ("インコース", "高め"),
        "インコース真ん中": ("インコース", "真ん中"),
        "インコース低め": ("インコース", "低め"),
        "真ん中高め": ("真ん中", "高め"),
        "ど真ん中": ("真ん中", "真ん中"),
        "真ん中低め": ("真ん中", "低め"),
        "アウトコース高め": ("アウトコース", "高め"),
        "アウトコース真ん中": ("アウトコース", "真ん中"),
        "アウトコース低め": ("アウトコース", "低め"),
    }
    return mapping.get(course, ("", ""))


def parse_result(result: str):
    result_category = ""
    hit_direction = ""
    batted_ball_type = ""
    is_batted_ball = False
    is_hit = False
    is_infield_hit = False
    is_at_bat = False
    is_contact = False

    if result in ["見逃し三振", "空振り三振"]:
        result_category = "三振"
        is_at_bat = True

    elif result == "四球":
        result_category = "四球"

    elif result == "死球":
        result_category = "死球"

    else:
        for direction in DIRECTION_OPTIONS:
            if result.startswith(direction):
                hit_direction = direction
                break

        if "ゴロアウト" in result:
            result_category = "アウト"
            batted_ball_type = "ゴロ"
            is_batted_ball = True
            is_at_bat = True
            is_contact = True

        elif "フライアウト" in result:
            result_category = "アウト"
            batted_ball_type = "フライ"
            is_batted_ball = True
            is_at_bat = True
            is_contact = True

        elif "内野安打" in result:
            result_category = "内野安打"
            is_batted_ball = True
            is_hit = True
            is_infield_hit = True
            is_at_bat = True
            is_contact = True

        elif "ヒット" in result:
            result_category = "ヒット"
            is_batted_ball = True
            is_hit = True
            is_at_bat = True
            is_contact = True

    return {
        "result_category": result_category,
        "hit_direction": hit_direction,
        "batted_ball_type": batted_ball_type,
        "is_batted_ball": is_batted_ball,
        "is_hit": is_hit,
        "is_infield_hit": is_infield_hit,
        "is_at_bat": is_at_bat,
        "is_contact": is_contact,
    }


def save_record(batter_name, batter_side, course, pitch_number, atbat_result):
    course_horizontal, course_vertical = parse_course(course)
    parsed = parse_result(atbat_result)

    row = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f"),
        "batter_name": batter_name,
        "batter_side": batter_side,
        "course": course,
        "course_horizontal": course_horizontal,
        "course_vertical": course_vertical,
        "pitch_number": pitch_number,
        "atbat_result": atbat_result,
        **parsed,
    }

    df = pd.read_csv(DATA_FILE, encoding="utf-8-sig")
    df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)
    df.to_csv(DATA_FILE, index=False, encoding="utf-8-sig")


def load_data():
    ensure_data_file()
    return pd.read_csv(DATA_FILE, encoding="utf-8-sig")


def delete_record(timestamp_value):
    df = load_data()
    df = df[df["timestamp"] != timestamp_value].copy()
    df.to_csv(DATA_FILE, index=False, encoding="utf-8-sig")


def clear_all_records():
    df = pd.DataFrame(columns=[
        "timestamp",
        "batter_name",
        "batter_side",
        "course",
        "course_horizontal",
        "course_vertical",
        "pitch_number",
        "atbat_result",
        "result_category",
        "hit_direction",
        "batted_ball_type",
        "is_batted_ball",
        "is_hit",
        "is_infield_hit",
        "is_at_bat",
        "is_contact",
    ])
    df.to_csv(DATA_FILE, index=False, encoding="utf-8-sig")


def format_avg(hit_count, at_bat_count):
    if at_bat_count == 0:
        return "-"
    avg = hit_count / at_bat_count
    return f"{avg:.3f}"


def build_batter_summary(df_batter: pd.DataFrame):
    contact_df = df_batter[df_batter["is_contact"] == True]
    hit_df = df_batter[df_batter["is_hit"] == True]
    batted_out_df = df_batter[df_batter["batted_ball_type"].isin(["ゴロ", "フライ"])]

    total_records = len(df_batter)
    total_ab = int(df_batter["is_at_bat"].sum())
    total_hits = int(df_batter["is_hit"].sum())
    avg_text = format_avg(total_hits, total_ab)

    summary_lines = [
        f"記録数: {total_records}",
        f"打数: {total_ab}",
        f"ヒット数: {total_hits}",
        f"打率: {avg_text}",
    ]

    if len(contact_df) > 0:
        pitch_mode = contact_df["pitch_number"].mode()
        if not pitch_mode.empty:
            summary_lines.append(f"最も打ってくる球数: {int(pitch_mode.iloc[0])}球目")

        course_mode = contact_df["course"].mode()
        if not course_mode.empty:
            summary_lines.append(f"最も打ってくるコース: {course_mode.iloc[0]}")

    if len(hit_df) > 0:
        dir_mode = hit_df["hit_direction"].dropna().mode()
        if not dir_mode.empty:
            summary_lines.append(f"ヒット方向の中心: {dir_mode.iloc[0]}")

    if len(batted_out_df) > 0:
        gb_count = int((batted_out_df["batted_ball_type"] == "ゴロ").sum())
        fb_count = int((batted_out_df["batted_ball_type"] == "フライ").sum())
        total = gb_count + fb_count
        if total > 0:
            gb_rate = gb_count / total * 100
            fb_rate = fb_count / total * 100
            if gb_rate > fb_rate:
                summary_lines.append(f"打球アウトではゴロ傾向（{gb_rate:.1f}%）")
            elif fb_rate > gb_rate:
                summary_lines.append(f"打球アウトではフライ傾向（{fb_rate:.1f}%）")
            else:
                summary_lines.append("打球アウトではゴロ・フライが同程度")

    return summary_lines


def get_course_stats(df_batter: pd.DataFrame):
    course_order = [
        ["インコース高め", "真ん中高め", "アウトコース高め"],
        ["インコース真ん中", "ど真ん中", "アウトコース真ん中"],
        ["インコース低め", "真ん中低め", "アウトコース低め"],
    ]

    stats = {}
    for row in course_order:
        for course_name in row:
            subset = df_batter[df_batter["course"] == course_name]
            ab = int(subset["is_at_bat"].sum())
            hits = int(subset["is_hit"].sum())
            avg = hits / ab if ab > 0 else None
            stats[course_name] = {
                "打数": ab,
                "ヒット": hits,
                "打率": avg,
            }
    return course_order, stats


def render_course_grid(df_batter: pd.DataFrame):
    course_order, stats = get_course_stats(df_batter)

    st.markdown("## ① コース別打率")
    st.caption("各コースの 打率 と ヒット数 / 打数 を表示")

    for row in course_order:
        cols = st.columns(3)
        for i, course_name in enumerate(row):
            ab = stats[course_name]["打数"]
            hits = stats[course_name]["ヒット"]
            avg = stats[course_name]["打率"]

            avg_text = "-" if avg is None else f"{avg:.3f}"
            hit_text = f"{hits} / {ab}"

            with cols[i]:
                st.markdown(
                    f"""
                    <div style="
                        border:1px solid #999;
                        border-radius:10px;
                        padding:14px;
                        text-align:center;
                        min-height:130px;
                        background-color:#f8f9fa;
                        margin-bottom:10px;
                    ">
                        <div style="font-weight:bold; font-size:18px; margin-bottom:12px;">
                            {course_name}
                        </div>
                        <div style="font-size:24px; font-weight:bold;">
                            {avg_text}
                        </div>
                        <div style="margin-top:10px; font-size:16px; color:#444;">
                            {hit_text}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )


def make_ratio_table(series: pd.Series, value_name: str):
    if len(series) == 0:
        return pd.DataFrame(columns=[value_name, "数", "割合"])

    df = (
        series.value_counts()
        .rename_axis(value_name)
        .reset_index(name="数")
    )
    total = df["数"].sum()
    df["割合"] = (df["数"] / total * 100).round(1).astype(str) + "%"
    return df


def main():
    ensure_data_file()

    st.title("大学野球 打者分析アプリ")
    st.caption("打者の傾向を把握")

    tab1, tab2 = st.tabs(["入力", "分析"])

    with tab1:
        st.subheader("打席データ入力")

        with st.form("input_form", clear_on_submit=True):
            batter_name = st.text_input("打者名")
            batter_side = st.radio("打者の左右", ["右打", "左打"], horizontal=True)
            course = st.selectbox("コース", COURSE_OPTIONS)
            pitch_number = st.selectbox("何球目", list(range(1, 11)))
            atbat_result = st.selectbox("打席結果", RESULT_OPTIONS)

            submitted = st.form_submit_button("保存")

            if submitted:
                if not batter_name.strip():
                    st.error("打者名を入力してください。")
                else:
                    save_record(
                        batter_name=batter_name.strip(),
                        batter_side=batter_side,
                        course=course,
                        pitch_number=pitch_number,
                        atbat_result=atbat_result,
                    )
                    st.success("保存しました。")
                    st.rerun()

        st.markdown("---")
        st.subheader("現在の記録")

        df_all = load_data()
        if len(df_all) == 0:
            st.info("まだデータがありません。")
        else:
            show_cols = [
                "timestamp",
                "batter_name",
                "batter_side",
                "course",
                "pitch_number",
                "atbat_result",
            ]

            display_df = df_all[show_cols].sort_values("timestamp", ascending=False).reset_index(drop=True)
            st.dataframe(display_df, use_container_width=True)

            st.markdown("### 記録を1件削除")

            delete_labels = [
                f"{row['timestamp']} | {row['batter_name']} | {row['course']} | {row['atbat_result']}"
                for _, row in display_df.iterrows()
            ]

            selected_delete_label = st.selectbox(
                "削除する記録を選択",
                delete_labels,
                key="delete_select"
            )

            if st.button("選択した記録を削除", type="secondary"):
                target_timestamp = selected_delete_label.split(" | ")[0]
                delete_record(target_timestamp)
                st.success("記録を削除しました。")
                st.rerun()

            st.markdown("### 全データ削除")
            confirm_clear = st.checkbox("本当に全データを削除する", key="clear_checkbox")

            if confirm_clear:
                if st.button("全データを削除", type="primary"):
                    clear_all_records()
                    st.success("全データを削除しました。")
                    st.rerun()

    with tab2:
        st.subheader("打者ごとの集計表示")

        df = load_data()
        if len(df) == 0:
            st.info("先にデータを入力してください。")
            return

        batter_list = sorted(df["batter_name"].dropna().unique().tolist())
        selected_batter = st.selectbox("打者を選択", batter_list)

        df_batter = df[df["batter_name"] == selected_batter].copy()

        if len(df_batter) == 0:
            st.warning("この打者のデータがありません。")
            return

        st.markdown("### 打者プロフィール")
        summary_lines = build_batter_summary(df_batter)
        for line in summary_lines:
            st.write(f"- {line}")

        total_ab = int(df_batter["is_at_bat"].sum())
        total_hits = int(df_batter["is_hit"].sum())
        avg_text = format_avg(total_hits, total_ab)

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("記録数", len(df_batter))
        c2.metric("打数", total_ab)
        c3.metric("ヒット数", total_hits)
        c4.metric("打率", avg_text)

        st.markdown("---")
        render_course_grid(df_batter)

        st.markdown("---")
        st.markdown("## ② ゴロ / フライ割合")
        batted_out_df = df_batter[df_batter["batted_ball_type"].isin(["ゴロ", "フライ"])]

        if len(batted_out_df) == 0:
            st.info("ゴロ / フライ割合を出せるデータがありません。")
        else:
            gf_table = make_ratio_table(batted_out_df["batted_ball_type"], "打球種類")
            st.dataframe(gf_table, use_container_width=True)

        st.markdown("---")
        st.markdown("## ③ 打球方向")
        direction_df = df_batter[
            df_batter["hit_direction"].notna() & (df_batter["hit_direction"] != "")
        ]

        if len(direction_df) == 0:
            st.info("打球方向を出せるデータがありません。")
        else:
            direction_table = make_ratio_table(direction_df["hit_direction"], "方向")
            st.dataframe(direction_table, use_container_width=True)

        st.markdown("---")
        st.markdown("## ④ 何球目を打ってくるか")
        pitch_df = df_batter[df_batter["is_contact"] == True]

        if len(pitch_df) == 0:
            st.info("何球目を打ってくるかを出せるデータがありません。")
        else:
            pitch_table = (
                pitch_df["pitch_number"]
                .value_counts()
                .sort_index()
                .rename_axis("何球目")
                .reset_index(name="回数")
            )
            total_pitch = pitch_table["回数"].sum()
            pitch_table["割合"] = (pitch_table["回数"] / total_pitch * 100).round(1).astype(str) + "%"
            st.dataframe(pitch_table, use_container_width=True)

        st.markdown("---")
        st.markdown("## ⑤ どのコースで打ってくるか")
        contact_course_df = df_batter[df_batter["is_contact"] == True]

        if len(contact_course_df) == 0:
            st.info("どのコースで打ってくるかを出せるデータがありません。")
        else:
            course_contact_table = (
                contact_course_df["course"]
                .value_counts()
                .reindex(COURSE_OPTIONS, fill_value=0)
                .rename_axis("コース")
                .reset_index(name="打ってきた数")
            )
            course_contact_table = course_contact_table[course_contact_table["打ってきた数"] > 0]
            total_contact = course_contact_table["打ってきた数"].sum()
            course_contact_table["割合"] = (
                course_contact_table["打ってきた数"] / total_contact * 100
            ).round(1).astype(str) + "%"

            st.dataframe(course_contact_table, use_container_width=True)

        st.markdown("---")
        st.markdown("## 元データ")
        st.dataframe(
            df_batter[
                [
                    "timestamp",
                    "batter_name",
                    "batter_side",
                    "course",
                    "pitch_number",
                    "atbat_result",
                ]
            ].sort_values("timestamp", ascending=False),
            use_container_width=True
        )


if __name__ == "__main__":
    main()