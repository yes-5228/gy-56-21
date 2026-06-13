from django.db import migrations


def seed_system_templates(apps, schema_editor):
    NoticeTemplate = apps.get_model("notifications", "NoticeTemplate")

    templates = [
        {
            "name": "集合提醒-标准模板",
            "notice_type": "assembly",
            "title": "出行集合提醒",
            "content": "【集合提醒】\n亲爱的团友们：\n\n本次出行集合信息如下：\n📍 集合地点：{assembly_location}\n⏰ 集合时间：{assembly_time}\n🚐 车牌号：{vehicle_plate}\n\n请大家准时到达，带上好心情，我们一起出发！\n如有特殊情况请及时联系领队：{leader_phone}",
            "is_system": True,
        },
        {
            "name": "集合提醒-机场集合",
            "notice_type": "assembly",
            "title": "机场集合提醒",
            "content": "【机场集合提醒】\n尊敬的旅客：\n\n请您留意以下机场集合信息：\n✈️ 航班号：{flight_number}\n📍 集合地点：{airport_terminal} {meeting_point}\n⏰ 集合时间：{assembly_time}（建议提前2小时到达）\n🎒 值机柜台：{checkin_counter}\n\n请务必携带：\n□ 身份证/护照原件\n□ 机票行程单\n□ 签证材料（如需）\n\n温馨提示：机场人流量大，请预留充足时间办理手续。",
            "is_system": True,
        },
        {
            "name": "天气提示-晴天",
            "notice_type": "weather",
            "title": "天气提示-晴朗好天气",
            "content": "【天气提示】\n明日天气：☀️ 晴朗\n气温：{temperature}℃\n风力：{wind_condition}\n\n出行建议：\n✅ 天气晴好，适合户外活动\n✅ 建议涂抹防晒霜，佩戴太阳镜\n✅ 紫外线较强，注意防晒补水\n✅ 穿着轻便透气衣物\n\n祝您出行愉快！",
            "is_system": True,
        },
        {
            "name": "天气提示-雨天",
            "notice_type": "weather",
            "title": "天气提示-雨天出行须知",
            "content": "【天气提示】\n明日天气：🌧️ 有雨\n气温：{temperature}℃\n降水概率：{rain_probability}%\n\n出行提醒：\n☔ 请务必携带雨伞或雨衣\n👟 建议穿着防滑防水的鞋子\n🚗 雨天路滑，行车请注意安全，保持车距\n🧥 天气转凉，建议携带一件外套\n\n如遇恶劣天气，行程可能调整，请留意后续通知。",
            "is_system": True,
        },
        {
            "name": "天气提示-高温",
            "notice_type": "weather",
            "title": "天气提示-高温预警",
            "content": "【高温天气提示】\n明日天气：🔥 高温\n最高气温：{max_temperature}℃\n\n防暑指南：\n💧 多喝水，及时补充水分\n🧢 佩戴遮阳帽，穿着浅色透气衣物\n⏰ 避免正午时段（11:00-15:00）长时间户外活动\n☀️ 备好防晒霜、太阳镜\n🍉 可多食用瓜果蔬菜\n💊 随身携带防暑药品（藿香正气水、风油精等）\n\n如有头晕、恶心等不适症状，请立即到阴凉处休息。",
            "is_system": True,
        },
        {
            "name": "物品清单-标准出行",
            "notice_type": "packing",
            "title": "出行物品清单",
            "content": "【出行物品清单】\n\n📋 证件类\n□ 身份证/护照\n□ 车票/机票确认单\n□ 酒店预订单\n□ 信用卡/适量现金\n\n👕 衣物类\n□ 换洗衣物（按天数准备）\n□ 外套/防风衣\n□ 舒适运动鞋\n□ 睡衣、内衣、袜子\n\n🎒 日用品类\n□ 洗漱用品（牙具、毛巾、洗发水等）\n□ 护肤品、防晒霜\n□ 充电器、充电宝\n□ 纸巾、湿巾\n\n💊 药品类\n□ 常用感冒药、肠胃药\n□ 创可贴、碘伏\n□ 个人特殊药品\n\n📱 其他\n□ 雨伞/雨衣\n□ 水杯\n□ 零食\n□ 相机/自拍杆\n\n建议提前一天开始收拾，逐项勾选，避免遗漏！",
            "is_system": True,
        },
        {
            "name": "物品清单-户外徒步",
            "notice_type": "packing",
            "title": "户外徒步装备清单",
            "content": "【户外徒步装备清单】\n\n🥾 装备类\n□ 专业徒步鞋（提前磨合，避免磨脚）\n□ 登山杖（强烈推荐，保护膝盖）\n□ 大容量登山包（建议30L以上）\n□ 防雨罩（背包防水）\n\n👕 服装类\n□ 速干T恤（建议2件以上）\n□ 抓绒衣/冲锋衣（保暖防风）\n□ 速干裤/冲锋裤\n□ 遮阳帽、魔术头巾\n□ 登山手套\n\n💧 补给类\n□ 饮用水（建议1.5L以上）\n□ 能量棒、巧克力、干果\n□ 急救包（创可贴、绷带、消毒棉片）\n\n🔧 工具类\n□ 头灯/手电筒（带备用电池）\n□ 指南针/GPS\n□ 求生哨\n□ 多功能刀具\n□ 打火机/防水火柴\n\n📱 其他\n□ 手机+充电宝\n□ 防晒用品\n□ 垃圾袋（无痕户外！）\n\n出发前请检查装备，确保功能完好。安全第一！",
            "is_system": True,
        },
        {
            "name": "行程变更-通知模板",
            "notice_type": "change",
            "title": "行程变更通知",
            "content": "【行程变更通知】\n尊敬的各位团友：\n\n很抱歉地通知您，由于{change_reason}，原行程安排需要进行以下调整：\n\n📌 变更内容：\n原计划：{original_plan}\n调整为：{new_plan}\n\n⏰ 调整后的时间：\n{updated_schedule}\n\n📍 集合地点变更：\n{updated_location}\n\n如给您带来不便，我们深表歉意。如有任何疑问，请及时联系领队：{leader_phone}\n\n感谢您的理解与配合！",
            "is_system": True,
        },
    ]

    for template_data in templates:
        NoticeTemplate.objects.get_or_create(
            name=template_data["name"],
            defaults=template_data,
        )


def remove_system_templates(apps, schema_editor):
    NoticeTemplate = apps.get_model("notifications", "NoticeTemplate")
    NoticeTemplate.objects.filter(is_system=True).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("notifications", "0002_noticetemplate"),
    ]

    operations = [
        migrations.RunPython(seed_system_templates, remove_system_templates),
    ]
