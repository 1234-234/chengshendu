import streamlit as st
import json
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"

def load_json_data():
    data = {}
    files = [
        ("sites.json", "sites"),
        ("tasks.json", "tasks"),
        ("problems.json", "problems"),
        ("echo_cards.json", "echo_cards"),
        ("archetype_sites.json", "archetypes")
    ]
    
    for filename, expected_key in files:
        file_path = DATA_DIR / filename
        if file_path.exists():
            with open(file_path, "r", encoding="utf-8") as f:
                content = json.load(f)
                if isinstance(content, dict):
                    if expected_key in content:
                        data[expected_key] = content[expected_key]
                    else:
                        for k, v in content.items():
                            if isinstance(v, list):
                                data[expected_key] = v
                                break
                        else:
                            data[expected_key] = []
                elif isinstance(content, list):
                    data[expected_key] = content
                else:
                    data[expected_key] = []
        else:
            data[expected_key] = []
    return data

def find_by_id(data_list, target_id):
    for item in data_list:
        if isinstance(item, dict) and item.get("id") == target_id:
            return item
    return None

st.title("EchoLuoyang - 神都洛阳行")
st.subheader("数据管理面板")

data = load_json_data()

st.markdown("### 📊 各数据表元素总数")
cols = st.columns(5)
with cols[0]:
    st.metric("景点 (sites)", len(data["sites"]))
with cols[1]:
    st.metric("任务 (tasks)", len(data["tasks"]))
with cols[2]:
    st.metric("问题 (problems)", len(data["problems"]))
with cols[3]:
    st.metric("回声卡 (echo_cards)", len(data["echo_cards"]))
with cols[4]:
    st.metric("角色 (archetypes)", len(data["archetypes"]))

st.markdown("---")
st.markdown("### 🔍 ID 查询测试")

all_ids = []
for key, items in data.items():
    for item in items:
        if isinstance(item, dict) and "id" in item:
            all_ids.append((key, item["id"]))

if all_ids:
    selected_id = st.selectbox("选择一个 ID 查询", options=[f"{key}: {item_id}" for key, item_id in all_ids])
    
    if selected_id:
        key, item_id = selected_id.split(": ", 1)
        item = find_by_id(data[key], item_id)
        
        if item:
            st.success(f"✅ 找到数据: {key}.{item_id}")
            st.json(item)
            st.code(json.dumps(item, ensure_ascii=False, indent=2), language="json")
        else:
            st.error(f"❌ 未找到 ID: {item_id}")
else:
    st.warning("⚠️ 未找到任何包含 ID 的数据")
    st.write("可用数据:")
    for key, items in data.items():
        st.write(f"- {key}: {len(items)} 条")
        if items:
            st.write(f"  示例: {type(items[0])}")
            if isinstance(items[0], dict):
                st.write(f"  键: {list(items[0].keys())}")

st.markdown("---")
st.markdown("### 📋 数据预览")
for key, items in data.items():
    with st.expander(f"{key} ({len(items)} 条)"):
        if items:
            for idx, item in enumerate(items[:3]):
                st.write(f"**第 {idx+1} 条:**")
                if isinstance(item, dict):
                    st.code(json.dumps(item, ensure_ascii=False, indent=2), language="json")
                else:
                    st.write(item)
        else:
            st.write("(空)")

st.markdown("---")
st.markdown("### 💡 使用说明")
st.write("1. 上方显示各 JSON 数据表的元素数量")
st.write("2. 通过下拉框选择任意 ID，测试外键引用是否正常")
st.write("3. 选中后会显示该条数据的完整 JSON 内容")
