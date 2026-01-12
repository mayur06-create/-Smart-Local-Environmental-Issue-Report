import gradio as gr
import datetime

# ------------------ Global Data ------------------
green_score = 0

garbage_schedule = {
    "Monday": "8:00 AM",
    "Wednesday": "8:00 AM",
    "Friday": "8:00 AM"
}

illegal_dumping_reports = []
water_leakage_reports = []
plastic_usage_log = []

# ------------------ Functions ------------------

def view_garbage_schedule():
    schedule = "🗓️ Garbage Pickup Schedule\n\n"
    for day, time in garbage_schedule.items():
        schedule += f"• {day}: {time}\n"
    return schedule

def report_missed_garbage(area, day):
    global green_score
    green_score += 5
    return f"✅ Missed pickup reported\n📍 Area: {area}\n📅 Day: {day}\n🌱 Green Score +5"

def report_illegal_dumping(location, waste_type):
    global green_score
    illegal_dumping_reports.append({
        "location": location,
        "waste_type": waste_type,
        "date": datetime.date.today(),
        "status": "Reported"
    })
    green_score += 10
    return f"🚯 Illegal Dumping Reported\n📍 {location}\n🗑️ Type: {waste_type}\n🌱 Green Score +10"

def track_plastic_usage(items):
    global green_score
    plastic_usage_log.append(items)

    if items <= 2:
        green_score += 10
        return "♻️ Excellent!\nLow plastic usage today.\n🌱 Green Score +10"
    else:
        green_score -= 5
        return "⚠️ Alert!\nHigh plastic usage detected.\n🌱 Green Score -5"

def report_water_leakage(location, severity):
    global green_score
    water_leakage_reports.append({
        "location": location,
        "severity": severity,
        "date": datetime.date.today(),
        "status": "Reported"
    })
    green_score += 10
    return f"💧 Water Leakage Reported\n📍 {location}\n⚠️ Severity: {severity}\n🌱 Green Score +10"

def view_green_score():
    if green_score < 20:
        level = "Low 🌱"
    elif green_score < 50:
        level = "Medium 🌿"
    else:
        level = "High 🌳"

    return f"""
🌍 COMMUNITY GREEN DASHBOARD

🌱 Green Score: {green_score}
📊 Awareness Level: {level}

Together we can build a cleaner future!
"""

# ------------------ UI ------------------

with gr.Blocks(theme=gr.themes.Soft(), title="Smart Environmental Dashboard") as app:

    gr.Markdown("""
    # 🌍 Smart Environmental Dashboard  
    ### _Report • Track • Improve • Sustain_

    Empowering citizens to protect the environment 🌱
    """)

    with gr.Row():
        with gr.Column(scale=2):
            gr.Markdown("## 📊 Green Score Dashboard")
            score_output = gr.Textbox(lines=8, interactive=False)
            gr.Button("🔄 Refresh Green Score").click(
                view_green_score, outputs=score_output
            )

        with gr.Column(scale=3):
            gr.Markdown("## 🚀 Quick Actions")
            quick_output = gr.Textbox(lines=5)

            gr.Button("🗓️ View Garbage Schedule").click(
                view_garbage_schedule, outputs=quick_output
            )

    gr.Markdown("---")

    with gr.Tabs():

        with gr.Tab("🗑️ Garbage Pickup"):
            output1 = gr.Textbox(label="Status", lines=4)
            area = gr.Textbox(label="📍 Area Name")
            day = gr.Textbox(label="📅 Day of Missed Pickup")
            gr.Button("📢 Report Missed Pickup").click(
                report_missed_garbage, inputs=[area, day], outputs=output1
            )

        with gr.Tab("🚯 Illegal Dumping"):
            output2 = gr.Textbox(label="Status", lines=4)
            location = gr.Textbox(label="📍 Dumping Location")
            waste_type = gr.Dropdown(
                ["Plastic", "Organic", "Mixed"],
                label="🗑️ Waste Type"
            )
            gr.Button("📢 Report Dumping").click(
                report_illegal_dumping, inputs=[location, waste_type], outputs=output2
            )

        with gr.Tab("♻️ Plastic Usage"):
            output3 = gr.Textbox(label="Feedback", lines=4)
            items = gr.Number(label="🔢 Plastic Items Used Today", precision=0)
            gr.Button("✅ Submit Usage").click(
                track_plastic_usage, inputs=items, outputs=output3
            )

        with gr.Tab("💧 Water Leakage"):
            output4 = gr.Textbox(label="Status", lines=4)
            leak_location = gr.Textbox(label="📍 Leakage Location")
            severity = gr.Dropdown(
                ["Low", "Medium", "High"],
                label="⚠️ Severity Level"
            )
            gr.Button("📢 Report Leakage").click(
                report_water_leakage, inputs=[leak_location, severity], outputs=output4
            )

    gr.Markdown("""
    ---
    🌱 **Small actions by citizens lead to big environmental impact**  
    _Designed for smart and sustainable communities_
    """)

app.launch(show_error=True)

