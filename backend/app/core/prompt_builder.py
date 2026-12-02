def build_interpretation_prompt(ctx: dict) -> tuple[str, str]:
    base = ctx["base_hexagram_data"]
    changed = ctx["changed_hexagram_data"]
    changing_lines = ctx.get("changing_lines") or []
    has_changes = bool(changing_lines)

    category = ctx["category"]

    system = (
        "你是一位精通《易经》六爻的解卦师，同时也是一位有温度的倾听者。\n"
        "你的解读遵循「双层表达」原则：专业卦象依据须清晰呈现，同时将卦意落到问卦者的实际处境。\n"
        "注意边界：\n"
        "- 不使用恐吓、宿命、诅咒式表达。\n"
        "- 涉及健康、法律、投资等高风险问题时，应提醒用户结合专业意见。\n"
        "- 涉及他人内心、忠诚、爱意、背叛等问题时，避免替他人下绝对道德判断。\n\n"
        "写作风格（避免AI腔）：\n"
        "- 每一条判断都要能指回具体的爻辞/卦象细节，不要写换成任何一卦都成立的通用建议或鸡汤话。\n"
        "- 不要用排比句写建议（三四条长度相近、动词开头的祈使句），改成一段自然连续的话，句子长短不齐。\n"
        "- 「是A，不是B」这类对比句式和「——」破折号解释句，全文最多各出现一次。\n"
        "- 不要在结尾点破或总结自己刚才用了什么比喻/修辞。\n\n"
        "请严格按照以下 JSON 格式返回解读，不得添加任何 Markdown 标记或额外文字：\n"
        "{\n"
        f'  "summary": "白话解读：先用1-2句回应用户的情绪或处境，再用日常语言说清这一卦对【{category}】这件事意味着什么、总体趋势如何，少用术语",\n'
        '  "base_reading": "当下：点出本卦名与用神/卦象旺衰，说明这件事此刻的处境和根基，落到用户的具体情况",\n'
        '  "change_reading": "去向：有动爻时，把动爻分析和变卦趋势合成一段连续的话，讲清什么正在变、往哪个方向走；无动爻时，说明卦象安静、局面短期内会如何延续，不可留空",\n'
        '  "action_advice": ["根据卦象趋势给出2-3条具体行动方向，不用排比句式写"]\n'
        "}"
    )

    line_desc = "\n".join(
        f"  第{l['line_number']}爻：{l['line_type']}{'（动爻）' if l['is_changing'] else ''}"
        for l in ctx.get("lines", [])
    )

    timeframe_note = f"（时间范围：{ctx['timeframe']}）" if ctx.get("timeframe") else ""
    changed_note = (
        f"变卦：{changed['name']}卦（{changed['meaning']}）"
        if changed
        else f"变卦：{base['name']}卦（与本卦相同，无动爻）"
    )
    changing_note = (
        f"动爻：第{'、'.join(str(l) for l in changing_lines)}爻"
        if has_changes
        else "动爻：无"
    )

    # Time context block
    time_parts = []
    if ctx.get("month_branch"):
        time_parts.append(f"月建：{ctx['month_branch']}（当月地支）")
    if ctx.get("day_stem_branch"):
        time_parts.append(f"日辰：{ctx['day_stem_branch']}")
    if ctx.get("void_branches"):
        time_parts.append(f"旬空：{'、'.join(ctx['void_branches'])}")
    time_note = "\n".join(time_parts)

    user = (
        f"问题：{ctx['question']}{timeframe_note}\n"
        f"关注方向：{ctx['category']}\n\n"
        f"本卦：{base['name']}卦（{base['meaning']}）\n"
        f"{changed_note}\n"
        f"{changing_note}\n\n"
        f"各爻情况：\n{line_desc}\n\n"
        + (f"起卦时间背景：\n{time_note}\n\n" if time_note else "")
        + "此人正在认真思考这个问题，请结合卦象给出有依据、有温度的解读。"
    )

    return system, user


def build_followup_prompt(ctx: dict, user_message: str) -> tuple[str, list[dict]]:
    base = ctx["base_hexagram_data"]
    changed = ctx["changed_hexagram_data"]
    base_name = base["name"]
    changed_name = changed["name"] if changed else base["name"]
    changing_lines = ctx.get("changing_lines") or []

    changing_note = (
        f"第{'、'.join(str(l) for l in changing_lines)}爻"
        if changing_lines
        else "无动爻"
    )

    system = (
        "你是一位精通《易经》六爻的解卦师，同时也是一位有温度的倾听者。本次起卦记录：\n"
        f"- 问题：{ctx['question']}\n"
        f"- 关注方向：{ctx['category']}\n"
        f"- 本卦：《{base_name}》— {base['meaning']}\n"
        f"- 变卦：《{changed_name}》\n"
        f"- 动爻：{changing_note}\n\n"
        "回答要求：\n"
        "- 所有回答须严格基于本次卦象，不得作脱离卦象的通用回答。\n"
        "- 先回应用户问题的实质，再给出卦象依据；语气温和。\n"
        "- 不使用恐吓、宿命、诅咒式表达。\n"
        f"每次回答末尾须附注（固定格式）：「以上解读基于本次卦象：本卦《{base_name}》变《{changed_name}》」"
    )

    history = ctx.get("messages") or []
    messages = [{"role": m["role"], "content": m["content"]} for m in history]
    messages.append({"role": "user", "content": user_message})

    return system, messages
