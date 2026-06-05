import streamlit as st
import pandas as pd
from pathlib import Path

EXCEL_FILE = "数据.xlsx"

# 初始化 Excel
def init_excel():
    if not Path(EXCEL_FILE).exists():
        df = pd.DataFrame(columns=["循环数","开始日期", "开始时间", "技师", "结束日期", "结束时间", "name"])
        df.to_excel(EXCEL_FILE, index=False)

# 读取当前最后一行（用于分次填写同一行）
def get_last_row():
    df = pd.read_excel(EXCEL_FILE)
    return df.iloc[-1] if not df.empty else None

# 新建一行（只在提交日期时调用）
def create_new_row(data):
    df = pd.read_excel(EXCEL_FILE)
    new_row = pd.DataFrame([data])
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_excel(EXCEL_FILE, index=False)

# 更新最后一行
def update_last_row(updated_data):
    df = pd.read_excel(EXCEL_FILE)
    if df.empty:
        new_row = pd.DataFrame([updated_data])
        df = pd.concat([df, new_row], ignore_index=True)
    else:
        for col, val in updated_data.items():
            if val is not None and val != "":
                df.iloc[-1, df.columns.get_loc(col)] = val
    df.to_excel(EXCEL_FILE, index=False)

init_excel()

st.title("✅ XPENG耐久试验信息录入")

# 创建两个等宽的列
col1, col2 = st.columns(2)

# 在第一列中添加内容
with col1:
    # ======================================
    # 1. 提交日期时间 → 新建一行
    # ======================================
    st.subheader("① 循环开始信息")
    with st.form("date_form"):
        # ==========================
        # ✅ 自动生成 0-10 到 300-310 区间
        # ==========================
        options = [f"{i}-{i + 10}" for i in range(0, 301, 10)]
        section = st.selectbox("选择区间", options=options)



        input_date = st.date_input("日期")
        input_time = st.time_input("时间", step=60)

        name = st.text_input("姓名")

        submit_date = st.form_submit_button("✅ 提交信息")

    if submit_date:
        create_new_row({
            "循环数": section,
            "开始日期": input_date.strftime("%Y-%m-%d"),
            "开始时间": input_time.strftime("%H:%M:%S"),
            "技师": name
        })
        st.success("✅ 新建一行成功！")


# 在第一列中添加内容
with col2:
    # ======================================
    # 2. 提交个人信息 → 修改最后一行
    # ======================================
    st.subheader("② 循环结束信息")
    with st.form("info_form"):
        input_date = st.date_input("日期")
        input_time = st.time_input("时间", step=60)

        name = st.text_input("姓名")
        submit_info = st.form_submit_button("✅ 保存到最后一行")

    if submit_info:
        update_last_row({
            "结束日期": input_date.strftime("%Y-%m-%d"),
            "结束时间": input_time.strftime("%H:%M:%S"),
            "name": name
        })
        st.success("✅ 最后一行已更新！")

st.divider()

# ======================================
# 显示最后一行
# ======================================
st.subheader("📌 当前最后一行")
last = get_last_row()
if last is not None:
    df_last = pd.DataFrame([last])
    # df_last["日期"] = df_last["日期"].astype(str)
    st.dataframe(df_last, use_container_width=True)

st.divider()

# ======================================
# 显示全部数据
# ======================================
st.subheader("📊 全部数据")
df = pd.read_excel(EXCEL_FILE)
# df["日期"] = df["日期"].astype(str)
st.dataframe(df, use_container_width=True)