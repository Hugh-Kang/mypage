# 2026 서울 야간경제 해커톤 (Dopamine Seoul 24) 준비 자료

- **[PROBLEM_DEFINITION.md](PROBLEM_DEFINITION.md)**: 문제 정의 리서치(이해관계자 5그룹, 문제 15개 점수화, 상위 5개). 핵심: "밤 수요가 21시 이후 골목으로 이어지지 않는다". 외국인 야간 분포(OA-14993), 업종 순감(OA-15577) 신규 분석 포함
- **[TOPIC_PROPOSAL.md](TOPIC_PROPOSAL.md)**: 데이터 기반 주제 우선순위 제안서 (1순위: 주제 01 "애프터쇼 서울")
- **[FOREIGNER_NIGHT_BARRIERS.md](FOREIGNER_NIGHT_BARRIERS.md)**: 외국인 관광객 야간 장벽 검증(장벽 6가지 판정). 기존 "밤=숙소" 주장 정정: 밤이 "짧고 좁다"(22시 잔존 0.42, 상위 5개 동 집중 51%). 핵심 장벽은 정보·결제, 안전은 대체로 기각
- **[FOREIGNER_NIGHT_PAINPOINTS.md](FOREIGNER_NIGHT_PAINPOINTS.md)**: 외국인 관광객이 밤에만 겪는(또는 밤에 심해지는) 문제 6가지(낮에도 겪는 4개는 제외 사유와 함께 정리)와 근거, 연결 데이터, MVP 해결 가능성
- **[prompts/ENCORE_MAP_SOCRATIC_PROMPT.md](prompts/ENCORE_MAP_SOCRATIC_PROMPT.md)**: Encore Map 문제 정의용 소크라틱 질문법 메타프롬프트(역할, 맥락, 진행 방식, 금지 규칙)
- **[prompts/RUNNER_STORAGE_SOCRATIC_PROMPT.md](prompts/RUNNER_STORAGE_SOCRATIC_PROMPT.md)**: 러너 짐 보관(Run & Dine) 문제 정의용 소크라틱 질문법 메타프롬프트(역할, 맥락, 8단계 진행, 금지 규칙, 정리 형식)
- **[ENCORE_MAP_EVIDENCE.md](ENCORE_MAP_EVIDENCE.md)**: Encore Map 근거 조사. KSPO돔 공연일 12일과 외국인 야간 급증 일치, 공연 뒤 주변 상권 유입은 10% 미만, 자정 전 숙소 지역으로 분산
- [ENCORE_MAP_PROBLEM_STATEMENT.md](ENCORE_MAP_PROBLEM_STATEMENT.md): Encore Map 문제 정의 최종 정리(문제 진술, 7가지 항목, 검증 과제, 충돌 지점)
- [ENCORE_MAP_MEETING_BRIEF.md](ENCORE_MAP_MEETING_BRIEF.md): 팀 미팅용 1장 브리프(한 줄 요약, 배경, 문제 정의, 목적 3, 해결방안 예시 3) · 프롬프트: prompts/MEETING_BRIEF_PROMPT.md
- [meetings/2026-12-05_천주용_주제논의_정리.md](meetings/2026-12-05_천주용_주제논의_정리.md): 천주용과의 주제 논의 정리(아이디어 5개 구조화, 장단점, 문제 정의)
- [IDEA_B_LUGGAGE_EVIDENCE.md](IDEA_B_LUGGAGE_EVIDENCE.md): 아이디어 B(가게 짐 보관) 근거 조사(지하철 보관함 vs 저녁 하차, 기존 서비스)
- [RUN_AND_DINE_PROBLEM.md](RUN_AND_DINE_PROBLEM.md): Run & Dine 문제 정의 고도화와 고리별 근거(러닝 인구, 퇴근 후 러닝, 짐 장벽, 대안 한계, 소비 연결)
- **[RUN_AND_DINE_SOCRATIC_SUMMARY.md](RUN_AND_DINE_SOCRATIC_SUMMARY.md)**: 소크라틱 세션 결과 정리(요약, 주제, 배경, 문제 정의, 8항목, 근거와 출처, 반론과 답, 놓친 것, 바뀐 점)
- [RUN_AND_DINE_SERVICE_REVIEW.md](RUN_AND_DINE_SERVICE_REVIEW.md): 서비스 검토(전문가 프레임, 의견 갈림, 약한 가정에 대한 Claude 의견과 결론·기준·확인할 데이터)
- **[proposal/SEC3_problem_policy.md](proposal/SEC3_problem_policy.md)**: 예선 기획안 3장 초안(3-1 문제와 기존 한계 10줄, 3-2 서울시 정책 연계 표, 출처) · 프롬프트: prompts/PROPOSAL_SEC3_PROMPT.md
- **[proposal/SEC1_4_5_intro_service_data.md](proposal/SEC1_4_5_intro_service_data.md)**: 한 줄 소개·서비스 요약·대표 이미지(구조도·흐름도 PNG), 4장 서비스 내용(4-1~4-4), 5장 열린데이터 활용 계획 · 프롬프트: prompts/PROPOSAL_SEC1_5_PROMPT.md
- **[proposal/FULL_PROPOSAL_DRAFT.md](proposal/FULL_PROPOSAL_DRAFT.md)**: 예선 기획안 서식 1~10장 전체 초안(PDF 미리보기 proposal/FULL_PROPOSAL_DRAFT.pdf, A4 6쪽, 11pt 기준 7쪽 · 크루안 확정, 확장 단계 반영) · 프롬프트: prompts/PROPOSAL_FULL_PROMPT.md · 렌더링: scripts/render_proposal.py · 시장 규모: scripts/an_runhub_market.py
- **[proposal/final_docx/골목러너스_맡기고런_예선기획안.docx](proposal/final_docx/)**: **제출용 최종본(docx·PDF)**. 팀이 직접 고친 docx(맡기고런_예선기획안_팀최종.docx)에 구조도 교체(img/structure_final), 4-2 시나리오 그림(img/scenario_final), 7-1 짐 보관 시장 규모 표, 8장 성과 지표 퍼널(100팀→60팀→24팀·120건) 반영. 생성: `python3 scripts/apply_docx_final.py proposal/final_docx/spec_final.json <out.docx>` · 프롬프트 prompts/FINAL_DOCX_REVISION_PROMPT.md · 검토 proposal/review/R2_*.md
- **[proposal/DEV_HANDOFF.md](proposal/DEV_HANDOFF.md)**: 개발 전달 메모(본선 MVP 기능, 단계 요금표·짐 칸 기준) · [proposal/SOURCE_CHECKLIST.md](proposal/SOURCE_CHECKLIST.md): 제출 전 원문 확인 링크
- **[proposal/FINAL_PROPOSAL_v3.md](proposal/FINAL_PROPOSAL_v3.md)**: 기획안 v3(장별 하위 세션 S1~S7 검토 병합). 서비스명 **맡기고런**, 팀명 **골목러너스**. 3-1 자정 마감·384명, 3-2 정책 4행, 7-1 시장 표(12개 역 골목상권 65곳), 단계 요금은 본선 MVP부터, 출처 보강. PDF A4 7쪽(11pt 8쪽), 제출 파일명 proposal/골목러너스_맡기고런_예선기획안.pdf · 공유용 proposal/FINAL_PROPOSAL_v3_share.html · 장별 검토 proposal/review/S1~S7 · 병합 scripts/merge_v3.py · 검토 프롬프트 prompts/SECTION_REVIEW_PROMPT.md
- **[proposal/FINAL_PROPOSAL_v2.md](proposal/FINAL_PROPOSAL_v2.md)**: 최종 기획안 v2(2026-12-05 팀 합의 반영, 한 줄 소개 "그 가게에서의 소비를 이끄는 예약 웹앱": 러너 일행 2명 이상·1인 가능, 선결제·QR/코드 쿠폰·관리자 가게 등록·메뉴판을 MVP로, 7-2 술집 프랜차이즈, 7-3 관광지·24시간). PDF proposal/FINAL_PROPOSAL_v2.pdf A4 7쪽(11pt도 7쪽), 구조도·흐름도 v2(proposal/img/run_and_dine_diagrams_v2.html, 렌더링 scripts/render_diagrams.py) · 프롬프트: prompts/PROPOSAL_V2_PROMPT.md
- **[proposal/FINAL_PROPOSAL_v2_share.html](proposal/FINAL_PROPOSAL_v2_share.html)**: 기획안 v2 공유용 단일 HTML(복사 버튼)
- **[meetings/2026-12-05_팀합의_정리.md](meetings/2026-12-05_팀합의_정리.md)**: 팀 회의 합의 구조화(장별 합의, 확인할 것, v1과 부딪히는 점과 v2 처리)
- **[proposal/FINAL_PROPOSAL_v1_share.html](proposal/FINAL_PROPOSAL_v1_share.html)**: 최종 기획안 v1 공유용 단일 HTML(이미지 내장, 전체·장별·텍스트 복사 버튼) · 생성: scripts/build_share_html.py
- **[proposal/FINAL_PROPOSAL_v1.md](proposal/FINAL_PROPOSAL_v1.md)**: 최종 기획안 초안 v1(서식 1~10장, PDF proposal/FINAL_PROPOSAL_v1.pdf A4 7쪽, 11pt 기준 7쪽). 팀 결정안·핵심 기능 3개·CU 현황·최신 펀스테이션 수치 반영, 구조도·흐름도 v1(proposal/img/run_and_dine_diagrams_v1.html) · 렌더링: `python3 scripts/render_proposal.py proposal/FINAL_PROPOSAL_v1.md [--pt 11]`
- **[proposal/FINAL_PROPOSAL_v1_REVIEW.md](proposal/FINAL_PROPOSAL_v1_REVIEW.md)**: v1 검토 메모(일관성·분량 점검표, 자체 채점, [확인] 목록, v0 대비 바뀐 점)
- **[proposal/TARGET_COMPARISON.md](proposal/TARGET_COMPARISON.md)**: 주 이용 대상 비교(퇴근 후 러닝·저녁 약속 시민 vs 러닝 크루) 장단점·평가 기준별 판단·추천
- **[proposal/TARGET_FEATURE_SCOPE.md](proposal/TARGET_FEATURE_SCOPE.md)**: 대상별(시민 vs 러닝 크루) 주요 기능 범위의 공통·차이, MVP 목록, 확장 단계
- **[proposal/REVENUE_MODEL.md](proposal/REVENUE_MODEL.md)**: 수익 모델(수익원 5종, 단위 경제)과 "짐 담보 소비" 검토 → 팀 결정안(예약 1건 1만 원 → 플랫폼 5천 원 + 가게 5천 원, 가게 몫은 10시간 당일 할인 쿠폰), 참고안: 보관료 보증금 · 프롬프트: prompts/REVENUE_MODEL_PROMPT.md
- **[proposal/ALLEY_CORE_FEATURES.md](proposal/ALLEY_CORE_FEATURES.md)**: 골목 연결 핵심 기능 3개(팀 결정안 기준: 런베이스 당일 쿠폰, 단체석·골목 분산 배정, 사장님 크루 슬롯·골목 리포트), 성과 정의·누수 진단·후보 12개 평가, 4-3·4-4·6-2 반영안, 심사 예상 질문 · 프롬프트: prompts/ALLEY_FEATURE_PROMPT.md · 분석: scripts/an_runhub_alley_spread.py
- [meetings/2026-12-05_천주용_통화2_정리.md](meetings/2026-12-05_천주용_통화2_정리.md): 천주용 2차 통화 정리(주제 01 확정, 메인 시나리오 러너, 결정·미결 사항, 고도화 우선순위)
- **[DATA_BY_TOPIC.md](DATA_BY_TOPIC.md)**: 대회 데이터 탭의 주제별 구분에 따른 데이터셋 분석과 활용안 검증
- `data_analysis/`: 데이터셋별 분석 리포트 (개요, 품질, 인사이트, 활용 방안)

| 파일 | 데이터셋 |
|---|---|
| OA-23016_생활인구.md | [내국인] 행정동별 서울 생활인구(250m) |
| OA-15572_상권추정매출.md | 상권분석서비스 추정매출 (+ 영역 OA-15560) |
| OA-15486_문화행사.md | 서울시 문화행사 정보 |
| OA-21285_실시간도시데이터.md | 실시간 도시데이터 + 121개 장소 정적 분석 |
| OA-15492_지하철첫막차.md | 지하철 호선별 첫차·막차 |
| OA-12252_지하철승하차.md | 지하철 역별 시간대별 승하차 |
| OA-15334_정류소별첫막차.md | 정류소별 노선 첫차·막차 (TOPIS API) |
| OA-12913_버스승하차.md | 버스 정류장별 시간대별 승하차 |
| OA-15493_따릉이.md | 따릉이 실시간 대여정보 (+ 대여소 OA-13252) |
| OA-15069_가로휴지통.md | 가로휴지통 설치정보 |
| OA-15473_도로교통소음.md | 도로교통 소음 측정정보 |
| OA-22579_야경명소.md | 야경명소 정보 |
| OA-22714_실시간도시데이터_영문.md | 실시간 도시데이터(영문) |

- `data_analysis/charts/`: 기획안용 차트(PNG, 출처 표기 포함)
- `data_analysis/derived/`: 가공 지표 CSV (MVP에서 바로 쓸 수 있는 정적 데이터)
- `scripts/`: 분석 재현 스크립트. 원본 데이터는 용량과 이용조건 때문에 저장소에 넣지 않았다. 생활인구 원본은 재배포가 금지되어 있다.

출처 표기: 서울 열린데이터광장 / 생활인구는 "출처: 서울특별시·KT, 서울시 통신데이터"
