<!-- 이 파일과 assets/header.svg 를 gihyungcoding/gihyungcoding 저장소에 함께 올려 주세요. -->
<!-- 이메일, 블로그 주소는 본인 것으로 바꿔 주세요. -->
 
<p align="center">
  <img src="./assets/header.svg" width="100%" alt="Gihyung Lee — Backend Engineer"/>
</p>
 
<p align="center">
  <a href="mailto:gihyung.coding@gmail.com"><img src="https://img.shields.io/badge/Email-0d1117?style=flat-square&logo=gmail&logoColor=white"/></a>
  <a href="https://github.com/gihyungcoding"><img src="https://img.shields.io/badge/GitHub-0d1117?style=flat-square&logo=github&logoColor=white"/></a>
</p>
 
### 🧑‍💻 About
 
- 9년 동안 서비스를 **만드는 것에서 끝내지 않고 직접 운영하며** 성장시켜온 백엔드 엔지니어입니다
- 감으로 고치기보다 **측정하고 재현한 뒤 고치는 것**을 좋아합니다 — 부하 테스트로 병목을 찾고, 장애 주입으로 대응을 검증합니다
- 캐시 정합성, 이벤트 유실, 동시성 같은 **운영에서 터지는 문제**를 끝까지 추적해 기록으로 남깁니다
- 최근에는 **LLM 기반 개발 워크플로 자동화**(단계별 게이트, 사람 확인 지점, 세션 복구)를 설계하고 있습니다
 
### 🛠 Tech Stack
 
**Backend**<br/>
<img src="https://img.shields.io/badge/Java-007396?style=for-the-badge&logo=openjdk&logoColor=white"/>
<img src="https://img.shields.io/badge/Spring%20Boot-6DB33F?style=for-the-badge&logo=springboot&logoColor=white"/>
<img src="https://img.shields.io/badge/JPA%20%2F%20Hibernate-59666C?style=for-the-badge&logo=hibernate&logoColor=white"/>
<img src="https://img.shields.io/badge/Gradle-02303A?style=for-the-badge&logo=gradle&logoColor=white"/>
 
**Data & Messaging**<br/>
<img src="https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white"/>
<img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white"/>
<img src="https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white"/>
<img src="https://img.shields.io/badge/RabbitMQ-FF6600?style=for-the-badge&logo=rabbitmq&logoColor=white"/>
<img src="https://img.shields.io/badge/Kafka-231F20?style=for-the-badge&logo=apachekafka&logoColor=white"/>
 
**Infra & Observability**<br/>
<img src="https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white"/>
<img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white"/>
<img src="https://img.shields.io/badge/Nginx-009639?style=for-the-badge&logo=nginx&logoColor=white"/>
<img src="https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white"/>
<img src="https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white"/>
 
**AI Tools**<br/>
<img src="https://img.shields.io/badge/Claude%20Code-D97757?style=for-the-badge&logo=claude&logoColor=white"/>
<img src="https://img.shields.io/badge/Cursor-000000?style=for-the-badge&logo=cursor&logoColor=white"/>
 
**Test**<br/>
<img src="https://img.shields.io/badge/JUnit5-25A162?style=for-the-badge&logo=junit5&logoColor=white"/>
<img src="https://img.shields.io/badge/Testcontainers-291A3F?style=for-the-badge&logo=testcontainers&logoColor=white"/>
<img src="https://img.shields.io/badge/k6-7D64FF?style=for-the-badge&logo=k6&logoColor=white"/>
 
### 📌 Featured Projects
 
#### 📰 [newsfeed](https://github.com/gihyungcoding/newsfeed)
> 팔로우 기반 홈 피드를 설계 문서로 끝내지 않고, 실제로 동작하는 백엔드로 구현해 부하·장애 주입으로 검증한 프로젝트
 
- **Stack**: Java 21 · Spring Boot 4.1 · MySQL 8.4 · Redis 7.4 · Kafka 4.0 (KRaft) · ArchUnit · Testcontainers · k6 · Prometheus/Grafana
- **Design**: 하이브리드 팬아웃(일반 사용자는 push, celebrity는 pull 병합), Kafka 비동기 팬아웃, 변경 특성별 캐시 분리, 클린 아키텍처 + 바운디드 컨텍스트(ArchUnit으로 경계 강제)
- **Point**
  - 피드 조회 경로의 Redis 왕복 129번 → 파이프라인·late hydration으로 **101 → 557 RPS, p95 247 → 70ms**
  - 브로커 장애 시 이벤트 유실을 장애 주입으로 재현 → **Transactional Outbox + DLT 재처리**로 해결
  - Redis 0.5초 순간 정지에 서킷 브레이커가 5초간 열리던 문제 → 시간 기준 창으로 바꿔 **실패 5,871건 → 3건**
  - 동시 쓰기 데드락의 원인(외래 키 공유 잠금 업그레이드)을 찾아 **500 응답 70% → 0**
  - 발견 → 재현 → 원인 → 선택지 → 결정 → 결과를 남긴 **케이스 스터디 15편**, 테스트 154개
 
#### 🤖 [claude-workflow-starter](https://github.com/gihyungcoding/claude-workflow-starter)
> 아이디어부터 머지까지의 개발 흐름을 Claude Code 안에서 단계와 사람 확인 지점(HITL)으로 돌리는 워크플로 스캐폴드
 
- **Stack**: Python 3.9+ (표준 라이브러리만 사용) · Claude Code (skills · subagents · hooks · slash commands)
- **Design**: Plan → Scenario → Red → Green → Verify → Reflect → Ship 단계, 단계마다 게이트 스크립트와 HITL 체크포인트
- **Point**
  - 약 22,000줄이던 Cursor 기반 규칙을 중복 제거로 핵심만 남긴 경량판
  - 경로 규칙을 문서가 아닌 **PreToolUse 훅으로 강제**, SessionStart 훅으로 작업·체크포인트 자동 복구
  - 게이트는 검사를 실제로 돌리지 않았으면 **통과가 아니라 실패**하도록 설계, 조건을 깨는 테스트를 함께 둠
 
#### 🏢 [multi-tenant-datasource](https://github.com/gihyungcoding/multi-tenant-datasource)
> 실무에서 겪은 멀티테넌트 DataSource 라우팅 문제를 재현하고 정리한 레퍼런스 프로젝트
 
- **Stack**: Java 21 · Spring Boot 4 · Gradle(Kotlin DSL) · PostgreSQL · Testcontainers
- **Design**: Clean Architecture + Hexagonal, ADR로 설계 결정 기록
- **Point**
  - 테넌트 맵 초기화 중 JPA 순환 호출로 생긴 `StackOverflowError`를 `SmartInitializingSingleton`으로 해결 (Tomcat 포트가 열리기 전 안전 초기화)
  - Testcontainers 기반 통합 테스트로 실제 DB 라우팅 검증
 
### 📊 GitHub Stats
 
<p align="center">
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=gihyungcoding&show_icons=true&hide_border=true&count_private=true&theme=github_dark&bg_color=0d1117"/>
  <img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=gihyungcoding&layout=compact&hide_border=true&theme=github_dark&bg_color=0d1117"/>
</p>
 
