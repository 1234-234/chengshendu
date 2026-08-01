import streamlit as st

st.set_page_config(
    page_title="高级的提示词生成",
    page_icon="✅️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("高级的提示词生成")
st.markdown("这是一个**AI提示词生成工具**，用于生成符合要求的提示词，填入描述的对象，复制给豆包，即可生成图片，音乐，视频等。")


category = st.selectbox(
    "请用户选择：",
    ["🌄景点", "👤人物", "🍜食物"],
    index=None,
    placeholder="选择你想要的类型吧！",
    accept_new_options=True,
)
st.write("你选择了:", category)


site = st.text_input(
    "输入地点:",
    placeholder="输入你想要的地点吧！",
)
st.write("你输入的地点:", site)


style = st.selectbox(
    "选择风格:",
    ["👤传统", "🌄现代", "🎨水墨"],
    index=None,
    placeholder="选择你想要的风格吧！",
    accept_new_options=True,
)
st.write("你选择了风格:", style)


ratio = st.selectbox(
    "选择比例:",
    ["🌄1:1", "👤2:3", "🍜3:4", "🌄4:3","👤16:9","🍜9:16"],
    index=None,
    placeholder="选择你想要的比例吧！",
    accept_new_options=True,
)
st.write("你选择了比例:", ratio)


if st.button("生成提示词", type="primary"):
    st.code(f"""
        生成一张{site}的{category}视觉素材。
        要求：
        地点：
        中国河南洛阳。
        文化背景：
        真实还原历史特色。
        用途：
        用于互动作品。
        视觉风格：
        {style}
        画面比例：
        {ratio}
        要求：
        高清，
        主体突出，
        背景干净，
        无文字。
        """)




