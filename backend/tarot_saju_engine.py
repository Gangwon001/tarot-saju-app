#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
타로 × 사주 융합 엔진 — 전체 서비스 플로우

플로우:
  1. 주제 선택 + 질문 입력
  2. 메이저 카드 3장 선택 (사용자)
  3. 1차 답변 (메이저 타로 해석)
  4. 생년월일 + 시간 + 국가/도시 + 성별 입력
  5. 사주 계산 → 마이너 카드 4장 자동 매칭
  6. 2차 답변 (1차 + 사주 오행 융합)
"""

import sys
sys.path.insert(0, '/mnt/user-data/outputs')
sys.path.insert(0, '/home/claude/saju')

from saju_complete_v4 import calculate_saju, print_result as print_saju
from card_matching import match_saju_to_cards, full_reading, print_card_matching

# ── 메이저 아르카나 78장 기본 데이터 ──────────────────────────────
MAJOR_ARCANA = {
    0:  {"ko":"우인",           "en":"The Fool"},
    1:  {"ko":"마법사",         "en":"The Magician"},
    2:  {"ko":"여사제",         "en":"The High Priestess"},
    3:  {"ko":"여황제",         "en":"The Empress"},
    4:  {"ko":"황제",           "en":"The Emperor"},
    5:  {"ko":"교황",           "en":"The Hierophant"},
    6:  {"ko":"연인들",         "en":"The Lovers"},
    7:  {"ko":"전차",           "en":"The Chariot"},
    8:  {"ko":"힘",             "en":"Strength"},
    9:  {"ko":"은자",           "en":"The Hermit"},
    10: {"ko":"운명의수레바퀴", "en":"Wheel of Fortune"},
    11: {"ko":"정의",           "en":"Justice"},
    12: {"ko":"매달린자",       "en":"The Hanged Man"},
    13: {"ko":"죽음",           "en":"Death"},
    14: {"ko":"절제",           "en":"Temperance"},
    15: {"ko":"악마",           "en":"The Devil"},
    16: {"ko":"탑",             "en":"The Tower"},
    17: {"ko":"별",             "en":"The Star"},
    18: {"ko":"달",             "en":"The Moon"},
    19: {"ko":"태양",           "en":"The Sun"},
    20: {"ko":"심판",           "en":"Judgement"},
    21: {"ko":"세계",           "en":"The World"},
}

POSITIONS = ["과거·원인", "현재·상황", "미래·방향"]
TOPICS    = ["일·사업", "연애·관계", "재물·투자", "건강", "진로·학업", "자기성장"]

# ── 핵심 함수 ─────────────────────────────────────────────────────
def build_reading_payload(
    # 1단계
    topic: str,
    question: str,
    # 2단계 — 메이저 3장 (사용자 선택)
    major_selections: list,
    # 4단계 — 사주 입력
    birth_year: int,
    birth_month: int,
    birth_day: int,
    birth_hour=None,
    birth_minute=0,
    gender="M",
    country=None,
    city=None,
) -> dict:
    """
    전체 리딩 페이로드 생성

    Args:
        major_selections: [
            {"number": 1, "orientation": "정방향"},  # 과거
            {"number": 17, "orientation": "정방향"}, # 현재
            {"number": 19, "orientation": "정방향"}, # 미래
        ]

    Returns:
        프론트엔드 표시 + AI 프롬프트 생성에 필요한 전체 데이터
    """

    # ── 메이저 카드 포맷팅 ──────────────────────────────────────
    major_cards = []
    for i, sel in enumerate(major_selections[:3]):
        num  = sel.get("number", 0)
        card = MAJOR_ARCANA.get(num, {"ko":"?","en":"?"})
        major_cards.append({
            "position":    POSITIONS[i],
            "number":      num,
            "ko":          card["ko"],
            "en":          card["en"],
            "orientation": sel.get("orientation","정방향"),
        })

    # ── 사주 계산 ───────────────────────────────────────────────
    saju = calculate_saju(
        birth_year, birth_month, birth_day,
        hour=birth_hour, minute=birth_minute,
        gender=gender, country=country, city=city,
        sewoon_years=10, daewoon_count=10,
    )

    # ── 마이너 카드 매칭 ────────────────────────────────────────
    minor_cards = match_saju_to_cards(saju)

    # ── 현재 대운·세운 ──────────────────────────────────────────
    from datetime import datetime
    current_age = datetime.now().year - birth_year
    current_daewoon = next(
        (d for d in reversed(saju["daewoon"]["list"])
         if d["age"] <= current_age), saju["daewoon"]["list"][0]
    )
    current_sewoon = saju["sewoon"][0] if saju["sewoon"] else None

    return {
        # ── 1단계 ───────────────────────────────────────────────
        "topic":    topic,
        "question": question,

        # ── 2단계: 메이저 카드 ──────────────────────────────────
        "major_cards": major_cards,

        # ── 4단계: 사주 원본 데이터 ─────────────────────────────
        "saju": {
            "meta":     saju["meta"],
            "pillars":  saju["pillars"],
            "ilgan":    saju["ilgan"],
            "ohaeng":   saju["ohaeng"],
            "strength": saju["strength"],
            "yongsin":  saju["yongsin"],
            "heesin":   saju["heesin"],
            "gisin":    saju["gisin"],
            "gusin":    saju["gusin"],
            "hansin":   saju.get("hansin"),
        },

        # ── 5단계: 마이너 카드 매칭 ─────────────────────────────
        "minor_cards": minor_cards,

        # ── 운세 타이밍 ─────────────────────────────────────────
        "current_daewoon": current_daewoon,
        "current_sewoon":  current_sewoon,

        # ── AI 프롬프트 생성용 요약 ──────────────────────────────
        "prompt_context": _build_prompt_context(
            topic, question, major_cards, minor_cards, saju,
            current_daewoon, current_sewoon
        ),
    }

def _build_prompt_context(topic, question, major_cards, minor_cards,
                           saju, daewoon, sewoon) -> str:
    """AI 융합 해석 프롬프트용 컨텍스트 문자열 생성"""
    il = saju["ilgan"]
    st = saju["strength"]
    lines = [
        f"[주제] {topic}",
        f"[질문] {question}",
        "",
        "=== 메이저 아르카나 (타로 전통 해석) ===",
    ]
    for m in major_cards:
        lines.append(
            f"  {m['position']}: {m['ko']}({m['en']}) — {m['orientation']}"
        )
    lines += [
        "",
        "=== 사주 정보 ===",
        f"  일간: {il['cheongan']}({il['ohaeng']} {il['eumyang']}) — {st['label']}",
        f"  오행 분포: " + " ".join(
            f"{k}{'★' if k==saju['yongsin'] else '✗' if k==saju['gisin'] else ''}{v:.1f}"
            for k,v in saju["ohaeng"].items()
        ),
        f"  용신: {saju['yongsin']} / 희신: {saju['heesin']} / "
        f"기신: {saju['gisin']} / 구신: {saju['gusin']}",
        f"  현재 대운: {daewoon['ganji']}({daewoon['age']:.0f}세~) "
        f"{daewoon['stem_ohaeng']}/{daewoon['branch_ohaeng']}",
        f"  올해 세운: {sewoon['ganji']} "
        f"{sewoon['stem_ohaeng']}/{sewoon['branch_ohaeng']}" if sewoon else "",
        "",
        "=== 마이너 아르카나 (사주 오행 기반 자동 매칭) ===",
    ]
    for m in minor_cards:
        if m.get("card") is None:
            lines.append(f"  [{m['pillar']}] 시주 미입력")
            continue
        lines.append(
            f"  [{m['pillar']}·{m['role']}] {m['ganji']} → "
            f"{m['card_ko']}({m['card_en']}) {m['orientation']} | "
            f"{m['suit_ohaeng']}×{m['num_ohaeng']} {m['relation']} | "
            f"{m['saju_response']}"
        )
    return "\n".join(lines)

# ── 출력 헬퍼 ─────────────────────────────────────────────────────
def print_full_reading(payload):
    p = payload
    print()
    print("╔" + "═"*62 + "╗")
    print(f"║  타로 × 사주 융합 리딩{' ':40}║")
    print(f"║  [{p['topic']}] {p['question'][:45]:45}║")
    print("╠" + "═"*62 + "╣")

    print("║  ▶ 메이저 아르카나 (사용자 선택){' ':29}║")
    for m in p["major_cards"]:
        print(f"║    {m['position']:12} {m['ko']:12}({m['en']:20}) {m['orientation']:4}  ║")

    print("╠" + "═"*62 + "╣")
    sj = p["saju"]
    il = sj["ilgan"]
    st = sj["strength"]
    print(f"║  ▶ 사주 정보{' ':50}║")
    print(f"║    일간: {il['cheongan']}({il['ohaeng']}) {st['label']:10}"
          f"  용신:{sj['yongsin']} 희신:{sj['heesin']} "
          f"기신:{sj['gisin']} 구신:{sj['gusin']}{' ':4}║")

    dw = p["current_daewoon"]
    sw = p["current_sewoon"]
    if dw:
        print(f"║    현재 대운: {dw['ganji']}({dw['age']:.0f}세~)"
              f"  올해 세운: {sw['ganji'] if sw else '-'}{' ':24}║")

    print("╠" + "═"*62 + "╣")
    print("║  ▶ 마이너 아르카나 (사주 자동 매칭){' ':26}║")
    for m in p["minor_cards"]:
        if m.get("card") is None:
            print(f"║    [{m['pillar']}] 시주 미입력{' ':44}║")
            continue
        print(f"║    [{m['pillar']}·{m['role'][:6]}] "
              f"{m['ganji']} → {m['card_ko']:10} {m['orientation']:4}"
              f" {m['relation']:8}{' ':4}║"[:66] + "║")
        print(f"║      {m['saju_response'][:56]:56}  ║")

    print("╠" + "═"*62 + "╣")
    print("║  ▶ AI 프롬프트 컨텍스트 (2차 답변 생성용){' ':20}║")
    for line in p["prompt_context"].split("\n")[:8]:
        print(f"║    {line[:58]:58}  ║")
    print("╚" + "═"*62 + "╝")

