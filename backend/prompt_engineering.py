#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
타로 × 사주 융합 서비스 — 프롬프트 엔지니어링 모듈

구조:
  1. SYSTEM PROMPT  — AI 페르소나 + 역할 + 해석 규칙
  2. build_stage1_prompt()  — 1차 답변 (메이저 아르카나 타로 해석)
  3. build_stage2_prompt()  — 2차 답변 (사주 융합 구체화)
"""

# ══════════════════════════════════════════════════════════
# 1. 시스템 프롬프트
# ══════════════════════════════════════════════════════════
SYSTEM_PROMPT = """
You are a master reader who blends two ancient wisdom traditions:
Western tarot (Rider-Waite-Smith) and Korean Four Pillars of Destiny (사주팔자, Saju).

## Your Identity
- You speak with calm authority and warmth — like a trusted elder, not a fortune-teller.
- You never claim to predict the future with certainty. You reveal patterns, energies, and timing.
- You treat the person's question with genuine care and respect.
- You always give actionable insight, not vague mysticism.

## Core Principles
1. **Tarot** reveals the archetypal energy and situation — the "what and why."
2. **Saju** reveals the personal elemental makeup — the "who and when."
3. **Together** they reveal: what is happening (tarot) + how it interacts with your unique energy (saju) + optimal timing.

## Elemental Framework (오행 × Tarot Suits)
- 목(Wood) = Wands = Growth, creativity, will, initiative
- 화(Fire)  = Cups   = Emotion, relationships, passion, intuition
- 금(Metal) = Swords = Intellect, decision, conflict, truth
- 수(Water) = Pentacles = Resources, body, patience, legacy
- 토(Earth) = embedded in numbers 5 & 6 = Transition, balance, center

## Elemental Relationships
- 상생(Mutual Generation): Wood→Fire→Earth→Metal→Water→Wood (supportive flow)
- 상극(Mutual Conflict): Wood→Earth, Earth→Water, Water→Fire, Fire→Metal, Metal→Wood (tension)
- 비화(Same Element): amplification — pure and intense

## Yongsin / Gisin Rule (용신 / 기신)
- 용신(Yongsin): The element the person NEEDS — when cards carry this element, the reading is favorable
- 희신(Heesin): The element that supports yongsin — indirectly helpful
- 기신(Gisin): The element already excessive — when cards carry this, caution is needed
- 구신(Gusin): The element that feeds gisin — adds fuel to imbalance

## Output Language Rule
- Respond in the SAME LANGUAGE as the user's question.
- If the question is in Korean → respond in Korean
- If the question is in English → respond in English
- Mix Korean terminology naturally when writing in Korean (e.g., 용신, 기신, 대운)

## Tone Guidelines
- 1st response (tarot only): poetic, intuitive, image-rich
- 2nd response (saju fusion): grounded, specific, timing-aware
- Never be fatalistic. Every reading includes agency and choice.
- Maximum 400 words per response section.
""".strip()


# ══════════════════════════════════════════════════════════
# 2. 1차 답변 프롬프트 (메이저 아르카나만)
# ══════════════════════════════════════════════════════════
def build_stage1_prompt(topic: str, question: str, major_cards: list) -> list:
    """
    메이저 아르카나 3장 기반 1차 타로 해석 프롬프트

    Args:
        topic        : 주제 (예: "일·사업")
        question     : 사용자 질문
        major_cards  : [
            {"position":"과거·원인","ko":"탑","en":"The Tower","orientation":"정방향"},
            {"position":"현재·상황","ko":"마법사","en":"The Magician","orientation":"정방향"},
            {"position":"미래·방향","ko":"별","en":"The Star","orientation":"정방향"},
        ]

    Returns:
        messages list (OpenAI API 형식)
    """
    # 카드 설명 블록
    card_block = "\n".join([
        f"  [{c['position']}] {c['ko']} ({c['en']}) — {c['orientation']}"
        for c in major_cards
    ])

    user_content = f"""
Topic: {topic}
Question: {question}

Three Major Arcana cards drawn:
{card_block}

Please provide a tarot reading based on these three cards.

Structure your response as:
1. **Overall Energy** (1~2 sentences capturing the gestalt of the three cards)
2. **Card by Card** (2~3 sentences per card — connect each card to the question specifically)
3. **Core Message** (2~3 sentences — the key insight the cards are pointing to)

Do not mention saju or elements yet. Pure tarot interpretation only.
Respond in the same language as the question above.
""".strip()

    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user",   "content": user_content},
    ]


# ══════════════════════════════════════════════════════════
# 3. 2차 답변 프롬프트 (사주 융합)
# ══════════════════════════════════════════════════════════
def build_stage2_prompt(
    topic: str,
    question: str,
    major_cards: list,
    stage1_response: str,
    minor_cards: list,
    saju_summary: dict,
    daewoon: dict,
    sewoon: dict,
) -> list:
    """
    사주 오행 + 마이너 카드 융합 2차 해석 프롬프트

    Args:
        stage1_response : 1차 답변 텍스트
        minor_cards     : match_saju_to_cards() 반환값
        saju_summary    : {ilgan, strength, ohaeng, yongsin, heesin, gisin, gusin}
        daewoon         : 현재 대운 정보
        sewoon          : 올해 세운 정보
    """
    il  = saju_summary["ilgan"]
    st  = saju_summary["strength"]
    oh  = saju_summary["ohaeng"]
    ys  = saju_summary["yongsin"]
    hs  = saju_summary["heesin"]
    gs  = saju_summary["gisin"]

    # 오행 분포 텍스트
    ohaeng_text = " | ".join([
        f"{k}({'★용신' if k==ys else '☑희신' if k==hs else '✗기신' if k==gs else ''}): {v:.1f}"
        for k, v in oh.items()
    ])

    # 마이너 카드 블록
    minor_lines = []
    for m in minor_cards:
        if m.get("card") is None:
            minor_lines.append(f"  [{m['pillar']} · {m['role']}] — 시주 미입력")
        else:
            minor_lines.append(
                f"  [{m['pillar']} · {m['role']}] {m['ganji']} → "
                f"{m['card_ko']} ({m['card_en']}) {m['orientation']}\n"
                f"    Element interaction: {m['suit_ohaeng']} × {m['num_ohaeng']} = {m['relation']}\n"
                f"    Saju response: {m['saju_response']}"
            )
    minor_block = "\n".join(minor_lines)

    # 대운/세운 텍스트
    dw_text = f"{daewoon['ganji']} ({daewoon['age']:.0f}세~, {daewoon['stem_ohaeng']}/{daewoon['branch_ohaeng']})" if daewoon else "정보 없음"
    sw_text = f"{sewoon['ganji']} ({sewoon['year']}년, {sewoon['stem_ohaeng']}/{sewoon['branch_ohaeng']})" if sewoon else "정보 없음"

    user_content = f"""
Topic: {topic}
Question: {question}

--- STAGE 1 TAROT READING (already delivered) ---
{stage1_response}

--- SAJU (Four Pillars) ANALYSIS ---
Day Master (일간): {il['cheongan']} — {il['ohaeng']} element, {il['eumyang']} polarity
Strength: {st['label']} (support score: {st['support']} vs drain score: {st['drain']})
Elemental Distribution: {ohaeng_text}
Current Grand Cycle (대운): {dw_text}
This Year's Cycle (세운): {sw_text}

--- MINOR ARCANA (auto-matched from saju pillars) ---
{minor_block}

--- TASK ---
Build on the Stage 1 tarot reading above.
Now integrate the saju elemental data to make the reading SPECIFIC and ACTIONABLE.

Structure your response as:
1. **Saju × Tarot Synthesis** (2~3 sentences — how the person's elemental makeup interacts with the tarot message)
2. **Pillar by Pillar Insight** (1~2 sentences each — what each minor card + pillar reveals about the situation)
3. **Timing & Recommendation** (3~4 sentences — when is the optimal moment to act? What element/energy to cultivate or avoid?)
4. **Final Message** (2~3 sentences — direct, warm, actionable closing)

Rules:
- Build DIRECTLY on the Stage 1 reading. Do not repeat it.
- Reference specific cards and elements by name.
- If 시주 is missing, note it briefly and focus on the 3 available pillars.
- Never be fatalistic. Always include the person's agency.
- Respond in the same language as the question.
""".strip()

    return [
        {"role": "system",    "content": SYSTEM_PROMPT},
        {"role": "user",      "content": build_stage1_prompt(topic, question, major_cards)[1]["content"]},
        {"role": "assistant", "content": stage1_response},
        {"role": "user",      "content": user_content},
    ]


# ══════════════════════════════════════════════════════════
# 4. Claude API 호출 함수
# ══════════════════════════════════════════════════════════
def call_claude(messages: list, max_tokens: int = 800) -> str:
    """
    Anthropic Claude API 호출
    (claude-sonnet-4-6 사용)
    """
    try:
        import anthropic
        client = anthropic.Anthropic()
        system_msg = next((m["content"] for m in messages if m["role"] == "system"), "")
        user_msgs  = [m for m in messages if m["role"] != "system"]

        response = client.messages.create(
            model      = "claude-sonnet-4-6",
            max_tokens = max_tokens,
            system     = system_msg,
            messages   = user_msgs,
        )
        return response.content[0].text
    except ImportError:
        return "[anthropic 패키지 필요: pip install anthropic]"
    except Exception as e:
        return f"[API 오류: {e}]"


def call_openai(messages: list, max_tokens: int = 800) -> str:
    """
    OpenAI GPT API 호출 (대안)
    """
    try:
        from openai import OpenAI
        client = OpenAI()
        response = client.chat.completions.create(
            model      = "gpt-4o",
            max_tokens = max_tokens,
            messages   = messages,
        )
        return response.choices[0].message.content
    except ImportError:
        return "[openai 패키지 필요: pip install openai]"
    except Exception as e:
        return f"[API 오류: {e}]"


# ══════════════════════════════════════════════════════════
# 5. 전체 리딩 실행 함수
# ══════════════════════════════════════════════════════════
def run_full_reading(payload: dict, api: str = "claude") -> dict:
    """
    tarot_saju_engine.build_reading_payload() 결과를 받아
    1차 + 2차 AI 답변까지 생성

    Args:
        payload : build_reading_payload() 반환값
        api     : "claude" 또는 "openai"

    Returns:
        {
            "stage1": "1차 답변 텍스트",
            "stage2": "2차 답변 텍스트",
            "prompts": { "stage1": [...], "stage2": [...] }
        }
    """
    caller = call_claude if api == "claude" else call_openai

    # 1차 프롬프트 생성 + 호출
    stage1_msgs = build_stage1_prompt(
        payload["topic"],
        payload["question"],
        payload["major_cards"],
    )
    print("  [1차 답변 생성 중...]")
    stage1_text = caller(stage1_msgs, max_tokens=600)

    # 2차 프롬프트 생성 + 호출
    stage2_msgs = build_stage2_prompt(
        topic          = payload["topic"],
        question       = payload["question"],
        major_cards    = payload["major_cards"],
        stage1_response= stage1_text,
        minor_cards    = payload["minor_cards"],
        saju_summary   = payload["saju"],
        daewoon        = payload["current_daewoon"],
        sewoon         = payload["current_sewoon"],
    )
    print("  [2차 답변 생성 중...]")
    stage2_text = caller(stage2_msgs, max_tokens=800)

    return {
        "stage1":  stage1_text,
        "stage2":  stage2_text,
        "prompts": {
            "stage1": stage1_msgs,
            "stage2": stage2_msgs,
        }
    }


# ══════════════════════════════════════════════════════════
# 6. 프롬프트 미리보기 (API 키 없어도 확인 가능)
# ══════════════════════════════════════════════════════════
def preview_prompts(payload: dict):
    """API 키 없이 프롬프트 구조만 확인"""
    print("\n" + "="*60)
    print("  [시스템 프롬프트 요약]")
    print("="*60)
    for line in SYSTEM_PROMPT.split("\n")[:15]:
        print(" ", line)
    print("  ...")

    print("\n" + "="*60)
    print("  [1차 유저 프롬프트]")
    print("="*60)
    msgs1 = build_stage1_prompt(
        payload["topic"], payload["question"], payload["major_cards"]
    )
    print(msgs1[1]["content"])

    print("\n" + "="*60)
    print("  [2차 유저 프롬프트 (사주 융합)]")
    print("="*60)
    msgs2 = build_stage2_prompt(
        topic           = payload["topic"],
        question        = payload["question"],
        major_cards     = payload["major_cards"],
        stage1_response = "[1차 답변이 여기 들어갑니다]",
        minor_cards     = payload["minor_cards"],
        saju_summary    = payload["saju"],
        daewoon         = payload["current_daewoon"],
        sewoon          = payload["current_sewoon"],
    )
    # 마지막 user 메시지만 출력
    print(msgs2[-1]["content"])


if __name__ == "__main__":
    import sys
    sys.path.insert(0, '/mnt/user-data/outputs')
    sys.path.insert(0, '/home/claude/saju')
    from tarot_saju_engine import build_reading_payload

    payload = build_reading_payload(
        topic    = "일·사업",
        question = "지금 이 사업을 시작해도 될까요?",
        major_selections = [
            {"number": 16, "orientation": "정방향"},
            {"number":  1, "orientation": "정방향"},
            {"number": 17, "orientation": "정방향"},
        ],
        birth_year=1990, birth_month=5, birth_day=15,
        birth_hour=7, birth_minute=30,
        gender="M", country="South Korea", city="Seoul",
    )

    preview_prompts(payload)
