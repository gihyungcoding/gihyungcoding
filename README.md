<h1 align="center">안녕하세요, 백엔드 개발자 이기형입니다 👋</h1>
 
<p align="center">
  <b>멀티테넌트 아키텍처</b>와 <b>운영 가능한 시스템</b>을 고민하는 9년차 백엔드 엔지니어
</p>
 
<p align="center">
  <a href="mailto:you@example.com"><img src="https://img.shields.io/badge/Email-EA4335?style=flat-square&logo=gmail&logoColor=white"/></a>
  <a href="https://your-blog.example.com"><img src="https://img.shields.io/badge/Blog-000000?style=flat-square&logo=velog&logoColor=white"/></a>
  <a href="https://www.linkedin.com/in/USERNAME"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white"/></a>
</p>
 
---
 
### 🧑‍💻 About
 
- 이엠캐스트에서 6년 넘게 e-Learning SaaS **Anchor**의 백엔드를 개발하고 운영하고 있습니다
- 고객사마다 N번 배포하던 모놀리스를 **하나의 애플리케이션 + 동적 DataSource 라우팅** 구조로 통합하는 일을 하고 있습니다
- 장애 원인을 로그·메트릭으로 끝까지 추적하는 걸 좋아합니다 (nginx 로그, CloudWatch, RDS 커넥션 분석)
- 최근에는 **LLM 기반 개발 워크플로 자동화**(프롬프트 체이닝, 상태 머신 롤백, HITL 게이트)를 설계하고 있습니다
 
### 🛠 Tech Stack
 
**Backend**<br/>
<img src="https://img.shields.io/badge/Java-007396?style=for-the-badge&logo=openjdk&logoColor=white"/>
<img src="https://img.shields.io/badge/Spring%20Boot-6DB33F?style=for-the-badge&logo=springboot&logoColor=white"/>
<img src="https://img.shields.io/badge/JPA%20%2F%20Hibernate-59666C?style=for-the-badge&logo=hibernate&logoColor=white"/>
<img src="https://img.shields.io/badge/Gradle-02303A?style=for-the-badge&logo=gradle&logoColor=white"/>
 
**Database**<br/>
<img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white"/>
<img src="https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white"/>
 
**Infra & Ops**<br/>
<img src="https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white"/>
<img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white"/>
<img src="https://img.shields.io/badge/Nginx-009639?style=for-the-badge&logo=nginx&logoColor=white"/>
 
**Test**<br/>
<img src="https://img.shields.io/badge/JUnit5-25A162?style=for-the-badge&logo=junit5&logoColor=white"/>
<img src="https://img.shields.io/badge/Testcontainers-291A3F?style=for-the-badge&logo=testcontainers&logoColor=white"/>
 
### 📌 Featured Project
 
#### [multi-tenant-datasource](https://github.com/USERNAME/multi-tenant-datasource)
> 실무에서 겪은 멀티테넌트 DataSource 라우팅 문제를 재현하고 정리한 레퍼런스 프로젝트
 
- **Stack**: Java 21 · Spring Boot 4 · Gradle(Kotlin DSL) · PostgreSQL · Testcontainers
- **Architecture**: Clean Architecture + Hexagonal, ADR로 설계 결정 기록
- **Point**
  - 테넌트 맵 초기화 중 JPA 순환 호출로 생긴 `StackOverflowError`를 `SmartInitializingSingleton`으로 해결 (Tomcat 포트가 열리기 전 안전 초기화)
  - Testcontainers 기반 통합 테스트로 실제 DB 라우팅 검증
 
### 📊 GitHub Stats
 
<p align="center">
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=USERNAME&show_icons=true&hide_border=true&count_private=true"/>
  <img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=USERNAME&layout=compact&hide_border=true"/>
</p>
 
