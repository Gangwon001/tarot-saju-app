#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
카드 매칭 로직 — 사주 4기둥 → 마이너 아르카나 4장 자동 선택

천간(天干) → 수트 + 숫자 매핑
  갑(甲)=목·양 → 목수트 Ace
  을(乙)=목·음 → 목수트 2
  병(丙)=화·양 → 화수트 3
  정(丁)=화·음 → 화수트 4
  무(戊)=토·양 → 수트는 지지 오행으로 결정, 숫자 5
  기(己)=토·음 → 수트는 지지 오행으로 결정, 숫자 6
  경(庚)=금·양 → 금수트 7
  신(辛)=금·음 → 금수트 8
  임(壬)=수·양 → 수수트 9
  계(癸)=수·음 → 수수트 10

지지(地支) → 정방향/역방향
  양지(자·인·진·오·신·술) → 정방향
  음지(축·묘·사·미·유·해) → 역방향

토(土) 천간(무·기) 수트 결정 규칙:
  지지 오행이 목→목수트, 화→화수트, 금→금수트, 수→수수트, 토→화수트(기본)
"""

import sys, os
sys.path.insert(0, '/mnt/user-data/outputs')
from saju_complete_v4 import calculate_saju

# ── 78장 카드 전체 데이터 ──────────────────────────────────────────
# 수트: "wands"(목) / "cups"(화) / "swords"(금) / "pentacles"(수)
# 숫자: "ace","2","3","4","5","6","7","8","9","10","page","knight","queen","king"

MINOR_CARDS = {
    # ── 목(木) 수트 — Wands ──────────────────────────────────────
    ("wands","ace"):   {"ko":"첫 붓",       "en":"Ace of Wands",    "suit_ohaeng":"목","num_ohaeng":"목","num_eumyang":"양"},
    ("wands","2"):     {"ko":"원대한 꿈",    "en":"Two of Wands",    "suit_ohaeng":"목","num_ohaeng":"목","num_eumyang":"음"},
    ("wands","3"):     {"ko":"출항",         "en":"Three of Wands",  "suit_ohaeng":"목","num_ohaeng":"화","num_eumyang":"양"},
    ("wands","4"):     {"ko":"잔치마당",     "en":"Four of Wands",   "suit_ohaeng":"목","num_ohaeng":"화","num_eumyang":"음"},
    ("wands","5"):     {"ko":"과거장",       "en":"Five of Wands",   "suit_ohaeng":"목","num_ohaeng":"토","num_eumyang":"양"},
    ("wands","6"):     {"ko":"장원급제",     "en":"Six of Wands",    "suit_ohaeng":"목","num_ohaeng":"토","num_eumyang":"음"},
    ("wands","7"):     {"ko":"필묵 수호",    "en":"Seven of Wands",  "suit_ohaeng":"목","num_ohaeng":"금","num_eumyang":"양"},
    ("wands","8"):     {"ko":"봉화",         "en":"Eight of Wands",  "suit_ohaeng":"목","num_ohaeng":"금","num_eumyang":"음"},
    ("wands","9"):     {"ko":"마지막 보루",  "en":"Nine of Wands",   "suit_ohaeng":"목","num_ohaeng":"수","num_eumyang":"양"},
    ("wands","10"):    {"ko":"짐",           "en":"Ten of Wands",    "suit_ohaeng":"목","num_ohaeng":"수","num_eumyang":"음"},
    ("wands","page"):  {"ko":"백지",         "en":"Page of Wands",   "suit_ohaeng":"목","num_ohaeng":"목","num_eumyang":"양","season":"봄"},
    ("wands","knight"):{"ko":"질풍",         "en":"Knight of Wands", "suit_ohaeng":"목","num_ohaeng":"화","num_eumyang":"양","season":"여름"},
    ("wands","queen"): {"ko":"황진이",       "en":"Queen of Wands",  "suit_ohaeng":"목","num_ohaeng":"금","num_eumyang":"음","season":"가을"},
    ("wands","king"):  {"ko":"규장각",       "en":"King of Wands",   "suit_ohaeng":"목","num_ohaeng":"수","num_eumyang":"음","season":"겨울"},
    # ── 화(火) 수트 — Cups ───────────────────────────────────────
    ("cups","ace"):    {"ko":"달항아리",     "en":"Ace of Cups",     "suit_ohaeng":"화","num_ohaeng":"목","num_eumyang":"양"},
    ("cups","2"):      {"ko":"합근례",       "en":"Two of Cups",     "suit_ohaeng":"화","num_ohaeng":"목","num_eumyang":"음"},
    ("cups","3"):      {"ko":"뱃놀이",       "en":"Three of Cups",   "suit_ohaeng":"화","num_ohaeng":"화","num_eumyang":"양"},
    ("cups","4"):      {"ko":"무심",         "en":"Four of Cups",    "suit_ohaeng":"화","num_ohaeng":"화","num_eumyang":"음"},
    ("cups","5"):      {"ko":"낙화암",       "en":"Five of Cups",    "suit_ohaeng":"화","num_ohaeng":"토","num_eumyang":"양"},
    ("cups","6"):      {"ko":"고향",         "en":"Six of Cups",     "suit_ohaeng":"화","num_ohaeng":"토","num_eumyang":"음"},
    ("cups","7"):      {"ko":"도깨비 등불",  "en":"Seven of Cups",   "suit_ohaeng":"화","num_ohaeng":"금","num_eumyang":"양"},
    ("cups","8"):      {"ko":"출가",         "en":"Eight of Cups",   "suit_ohaeng":"화","num_ohaeng":"금","num_eumyang":"음"},
    ("cups","9"):      {"ko":"잔칫상",       "en":"Nine of Cups",    "suit_ohaeng":"화","num_ohaeng":"수","num_eumyang":"양"},
    ("cups","10"):     {"ko":"추석",         "en":"Ten of Cups",     "suit_ohaeng":"화","num_ohaeng":"수","num_eumyang":"음"},
    ("cups","page"):   {"ko":"물고기 말",    "en":"Page of Cups",    "suit_ohaeng":"화","num_ohaeng":"목","num_eumyang":"양","season":"봄"},
    ("cups","knight"): {"ko":"연서",         "en":"Knight of Cups",  "suit_ohaeng":"화","num_ohaeng":"화","num_eumyang":"양","season":"여름"},
    ("cups","queen"):  {"ko":"신사임당",     "en":"Queen of Cups",   "suit_ohaeng":"화","num_ohaeng":"금","num_eumyang":"음","season":"가을"},
    ("cups","king"):   {"ko":"율곡",         "en":"King of Cups",    "suit_ohaeng":"화","num_ohaeng":"수","num_eumyang":"음","season":"겨울"},
    # ── 금(金) 수트 — Swords ────────────────────────────────────
    ("swords","ace"):  {"ko":"일검",         "en":"Ace of Swords",   "suit_ohaeng":"금","num_ohaeng":"목","num_eumyang":"양"},
    ("swords","2"):    {"ko":"기로",         "en":"Two of Swords",   "suit_ohaeng":"금","num_ohaeng":"목","num_eumyang":"음"},
    ("swords","3"):    {"ko":"이별비",       "en":"Three of Swords", "suit_ohaeng":"금","num_ohaeng":"화","num_eumyang":"양"},
    ("swords","4"):    {"ko":"쉬어감",       "en":"Four of Swords",  "suit_ohaeng":"금","num_ohaeng":"화","num_eumyang":"음"},
    ("swords","5"):    {"ko":"빈 승리",      "en":"Five of Swords",  "suit_ohaeng":"금","num_ohaeng":"토","num_eumyang":"양"},
    ("swords","6"):    {"ko":"귀양길",       "en":"Six of Swords",   "suit_ohaeng":"금","num_ohaeng":"토","num_eumyang":"음"},
    ("swords","7"):    {"ko":"야반도주",     "en":"Seven of Swords", "suit_ohaeng":"금","num_ohaeng":"금","num_eumyang":"양"},
    ("swords","8"):    {"ko":"스스로 만든 울타리","en":"Eight of Swords","suit_ohaeng":"금","num_ohaeng":"금","num_eumyang":"음"},
    ("swords","9"):    {"ko":"한밤",         "en":"Nine of Swords",  "suit_ohaeng":"금","num_ohaeng":"수","num_eumyang":"양"},
    ("swords","10"):   {"ko":"낙조",         "en":"Ten of Swords",   "suit_ohaeng":"금","num_ohaeng":"수","num_eumyang":"음"},
    ("swords","page"): {"ko":"의심의 눈",    "en":"Page of Swords",  "suit_ohaeng":"금","num_ohaeng":"목","num_eumyang":"양","season":"봄"},
    ("swords","knight"):{"ko":"질풍검",      "en":"Knight of Swords","suit_ohaeng":"금","num_ohaeng":"화","num_eumyang":"양","season":"여름"},
    ("swords","queen"):{"ko":"허난설헌",     "en":"Queen of Swords", "suit_ohaeng":"금","num_ohaeng":"금","num_eumyang":"음","season":"가을"},
    ("swords","king"): {"ko":"이성계",       "en":"King of Swords",  "suit_ohaeng":"금","num_오haeng":"수","num_eumyang":"음","season":"겨울"},
    # ── 수(水) 수트 — Pentacles ──────────────────────────────────
    ("pentacles","ace"):  {"ko":"씨앗",      "en":"Ace of Pentacles",   "suit_ohaeng":"수","num_ohaeng":"목","num_eumyang":"양"},
    ("pentacles","2"):    {"ko":"장터춤",    "en":"Two of Pentacles",   "suit_ohaeng":"수","num_ohaeng":"목","num_eumyang":"음"},
    ("pentacles","3"):    {"ko":"도편수",    "en":"Three of Pentacles", "suit_ohaeng":"수","num_ohaeng":"화","num_eumyang":"양"},
    ("pentacles","4"):    {"ko":"수전노",    "en":"Four of Pentacles",  "suit_ohaeng":"수","num_ohaeng":"화","num_eumyang":"음"},
    ("pentacles","5"):    {"ko":"열린 문",   "en":"Five of Pentacles",  "suit_ohaeng":"수","num_ohaeng":"토","num_eumyang":"양"},
    ("pentacles","6"):    {"ko":"환곡",      "en":"Six of Pentacles",   "suit_ohaeng":"수","num_ohaeng":"토","num_eumyang":"음"},
    ("pentacles","7"):    {"ko":"기다림",    "en":"Seven of Pentacles", "suit_ohaeng":"수","num_ohaeng":"금","num_eumyang":"양"},
    ("pentacles","8"):    {"ko":"도공",      "en":"Eight of Pentacles", "suit_ohaeng":"수","num_ohaeng":"금","num_eumyang":"음"},
    ("pentacles","9"):    {"ko":"후원",      "en":"Nine of Pentacles",  "suit_ohaeng":"수","num_ohaeng":"수","num_eumyang":"양"},
    ("pentacles","10"):   {"ko":"종갓집",    "en":"Ten of Pentacles",   "suit_ohaeng":"수","num_ohaeng":"수","num_eumyang":"음"},
    ("pentacles","page"): {"ko":"엿보기",    "en":"Page of Pentacles",  "suit_ohaeng":"수","num_ohaeng":"목","num_eumyang":"양","season":"봄"},
    ("pentacles","knight"):{"ko":"우보",     "en":"Knight of Pentacles","suit_ohaeng":"수","num_ohaeng":"화","num_eumyang":"양","season":"여름"},
    ("pentacles","queen"):{"ko":"살림꾼",    "en":"Queen of Pentacles", "suit_ohaeng":"수","num_ohaeng":"금","num_eumyang":"음","season":"가을"},
    ("pentacles","king"): {"ko":"최부자",    "en":"King of Pentacles",  "suit_ohaeng":"수","num_오haeng":"수","num_eumyang":"음","season":"겨울"},
}

# 오행 관계
SANGSAENG = {"목":"화","화":"토","토":"금","금":"수","수":"목"}
SANGGEUK  = {"목":"토","토":"수","수":"화","화":"금","금":"목"}

# 천간 인덱스 → (수트, 숫자, 오행)
STEM_TO_CARD = {
    0: ("wands",    "ace", "목", "양"),   # 갑
    1: ("wands",    "2",   "목", "음"),   # 을
    2: ("cups",     "3",   "화", "양"),   # 병
    3: ("cups",     "4",   "화", "음"),   # 정
    4: (None,       "5",   "토", "양"),   # 무 — 수트는 지지로 결정
    5: (None,       "6",   "토", "음"),   # 기 — 수트는 지지로 결정
    6: ("swords",   "7",   "금", "양"),   # 경
    7: ("swords",   "8",   "금", "음"),   # 신
    8: ("pentacles","9",   "수", "양"),   # 임
    9: ("pentacles","10",  "수", "음"),   # 계
}

# 코트 카드 계절 → (page/knight/queen/king)
SEASON_COURT = {
    "봄": "page",     # 인묘진
    "여름": "knight", # 사오미
    "가을": "queen",  # 신유술
    "겨울": "king",   # 해자축
}
BRANCH_SEASON = {
    2:"봄", 3:"봄", 4:"봄",     # 인묘진
    5:"여름", 6:"여름", 7:"여름",# 사오미
    8:"가을", 9:"가을", 10:"가을",# 신유술
    11:"겨울", 0:"겨울", 1:"겨울",# 해자축
}

# 지지 오행 (토 천간의 수트 결정용)
JJ_OHAENG = ["수","토","목","목","토","화","화","토","금","금","토","수"]
# 토 지지일 때 오행 매핑 → 수트
TO_SUIT_MAP = {"목":"wands","화":"cups","금":"swords","수":"pentacles","토":"cups"}

def ohaeng_to_suit(ohaeng):
    return {"목":"wands","화":"cups","금":"swords","수":"pentacles","토":"cups"}[ohaeng]

def calc_relation(suit_oh, num_oh):
    """수트 오행 × 숫자 오행 관계 계산"""
    if suit_oh == num_oh:
        return "비화(比和)", "동일 오행 에너지 강화 — 순수하고 강렬하게 증폭"
    if SANGSAENG.get(suit_oh) == num_oh:
        return "상생(相生)", f"{suit_oh}이 {num_oh}를 생한다 — 자연스러운 흐름, 조화로운 에너지"
    if SANGSAENG.get(num_oh) == suit_oh:
        return "상생(相生)", f"{num_oh}이 {suit_oh}를 생한다 — 내면의 지원, 받쳐주는 힘"
    if SANGGEUK.get(suit_oh) == num_oh:
        return "상극(相克)", f"{suit_oh}이 {num_oh}를 극한다 — 억압, 긴장, 돌파가 필요한 시점"
    if SANGGEUK.get(num_oh) == suit_oh:
        return "상극(相克)", f"{num_oh}이 {suit_oh}를 극한다 — 외부 압박, 저항을 받는 상황"
    return "중립", "간접적 영향"

def match_pillar_to_card(pillar, pillar_label):
    """
    사주 기둥 1개 → 마이너 카드 1장 매칭

    Returns:
        dict — 카드 정보 + 오행 관계 + 사주 해석 레이어
    """
    if pillar is None or pillar.get("ganji") is None:
        return {"pillar": pillar_label, "card": None, "note": "시주 미입력"}

    stem_idx   = pillar["stem_index"]    # 0=갑 ~ 9=계
    branch_idx = pillar["branch_index"]  # 0=자 ~ 11=해
    is_yang    = pillar["is_yang_branch"]# 양지=정방향, 음지=역방향

    suit_base, num, num_oh, num_ey = STEM_TO_CARD[stem_idx]

    # 토 천간(무=4, 기=5)이면 지지 오행으로 수트 결정
    if suit_base is None:
        jj_oh   = JJ_OHAENG[branch_idx]
        suit    = TO_SUIT_MAP[jj_oh]
    else:
        suit    = suit_base

    orientation = "정방향" if is_yang else "역방향"
    card_key    = (suit, num)
    card_data   = MINOR_CARDS.get(card_key, {})

    suit_oh = card_data.get("suit_ohaeng", "?")
    relation_label, relation_desc = calc_relation(suit_oh, num_oh)

    return {
        "card":         True,           # 카드 매칭 성공 플래그
        "pillar":       pillar_label,
        "ganji":        pillar["ganji"],
        "card_suit":    suit,
        "card_num":     num,
        "card_ko":      card_data.get("ko", "?"),
        "card_en":      card_data.get("en", "?"),
        "orientation":  orientation,
        "suit_ohaeng":  suit_oh,
        "num_ohaeng":   num_oh,
        "relation":     relation_label,
        "relation_desc":relation_desc,
        "tarot_label":  f"{card_data.get('ko','?')} ({card_data.get('en','?')}) — {orientation}",
    }

def match_saju_to_cards(saju_result):
    """
    사주 4기둥 → 마이너 카드 4장 매칭 (메인 함수)

    Args:
        saju_result: calculate_saju() 반환값

    Returns:
        list of 4 dicts — 년주/월주/일주/시주 각각의 카드 매칭 결과
    """
    pillars = saju_result["pillars"]
    yongsin = saju_result["yongsin"]
    heesin  = saju_result["heesin"]
    gisin   = saju_result["gisin"]

    labels = [
        ("year",  "년주", "장기 운세·큰 흐름"),
        ("month", "월주", "현재 환경·월운"),
        ("day",   "일주", "나 자신·일간"),
        ("hour",  "시주", "잠재 에너지·내면"),
    ]

    matched = []
    for key, label, role in labels:
        pillar = pillars[key]
        # 시주 미입력 또는 ganji 없는 경우
        if pillar is None or pillar.get("ganji") is None:
            matched.append({"pillar": label, "card": None,
                            "role": role, "note": "시주 미입력"})
            continue

        result = match_pillar_to_card(pillar, label)
        result["role"] = role

        # 사주 용신·기신과 카드 오행 대조
        card_ohaengs = [result["suit_ohaeng"], result["num_ohaeng"]]
        if yongsin in card_ohaengs:
            saju_response = f"✅ 용신({yongsin}) 에너지 — 이 기둥이 당신에게 필요한 흐름"
        elif heesin in card_ohaengs:
            saju_response = f"☑️ 희신({heesin}) 에너지 — 간접적으로 도움이 되는 흐름"
        elif gisin in card_ohaengs:
            saju_response = f"⚠️ 기신({gisin}) 에너지 — 과잉 주의, 절제가 필요한 흐름"
        else:
            saju_response = f"중립 에너지 — 직접적 영향은 적음"

        result["saju_response"] = saju_response
        matched.append(result)

    return matched

def full_reading(saju_result, major_cards=None, question=None):
    """
    전체 리딩 결과 생성

    Args:
        saju_result : calculate_saju() 반환값
        major_cards : 사용자가 선택한 메이저 카드 3장
                      [{"name":"마법사","position":"현재","orientation":"정방향"}, ...]
        question    : 사용자 질문 문자열

    Returns:
        dict — 전체 리딩 데이터 (API 응답 or 프롬프트 입력용)
    """
    minor_matched = match_saju_to_cards(saju_result)

    return {
        "question":     question,
        "major_cards":  major_cards or [],
        "minor_cards":  minor_matched,
        "saju_summary": {
            "ilgan":    saju_result["ilgan"],
            "strength": saju_result["strength"],
            "ohaeng":   saju_result["ohaeng"],
            "yongsin":  saju_result["yongsin"],
            "heesin":   saju_result["heesin"],
            "gisin":    saju_result["gisin"],
            "gusin":    saju_result["gusin"],
        },
        "daewoon_current": next(
            (d for d in saju_result["daewoon"]["list"]
             if d["age"] <= 50), None
        ),
        "sewoon_current": saju_result["sewoon"][0] if saju_result["sewoon"] else None,
    }

# ── 출력 헬퍼 ─────────────────────────────────────────────────────
def print_card_matching(matched_cards):
    print()
    print("┌" + "─"*60 + "┐")
    print("│  마이너 아르카나 카드 매칭 결과 (사주 기반)          │")
    print("├" + "─"*60 + "┤")
    for m in matched_cards:
        if m.get("card") is None:
            print(f"│  [{m['pillar']}] — {m.get('note','없음'):45}│")
            continue
        print(f"│  [{m['pillar']}] {m['ganji']}  {m['role']:18}         │")
        print(f"│    카드: {m['tarot_label']:47}│"[:64] + "│")
        print(f"│    오행: {m['suit_ohaeng']}수트 × {m['num_ohaeng']}{m['num_ohaeng']} → {m['relation']:20}│"[:64] + "│")
        print(f"│    {m['saju_response']:56}│"[:64] + "│")
        print("├" + "─"*60 + "┤")
    print("└" + "─"*60 + "┘")

