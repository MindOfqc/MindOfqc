<h1 align="center">你好，我是 MindOfqc</h1>

<p align="center">
  <strong>计算机专业在读 · 前后端分离全栈开发 · AI 应用工程</strong><br />
  Java / Python 后端 · Vue / React / Next.js 前端
</p>

## <img src="https://github.com/MindOfqc/MindOfqc/raw/refs/heads/main/assets/icons/about.svg" width="36" height="36" align="absmiddle" alt="" /> 关于我

我主要开发前后端分离的 Web 应用，使用 **Java / Spring Boot、Python / FastAPI** 构建后端，使用 **Vue 3 / TypeScript** 以及 React、Next.js 开发前端。

同时关注 AI Agent 的工程实现：从模型接入、工具调用与权限控制，到上下文工程、分层记忆、RAG 检索和多 Agent 协作，把模型能力做成可交互、可追踪、可持续迭代的应用。项目覆盖 AI 内容创作、Coding Agent、研发协作、教育学习、知识检索和个人效率工具。

## <img src="https://github.com/MindOfqc/MindOfqc/raw/refs/heads/main/assets/icons/fullstack.svg" width="36" height="36" align="absmiddle" alt="" /> 前后端业务开发

- **后端与接口**：使用 Java / Spring Boot、Python / FastAPI 开发 RESTful API，组织服务与数据访问层，处理参数校验、接口鉴权、统一异常和接口文档；能用 FastAPI 封装模型调用与 RAG 检索接口。
- **数据与持久化**：使用 MySQL、PostgreSQL、SQLite 与 MyBatis-Flex、SQLAlchemy，设计唯一索引和联合索引，完成动态查询、筛选分页与事务管理。
- **Redis 与会话**：使用 Redis 缓存业务数据、管理过期与失效，基于 RedisTemplate 与 Spring Session 维护登录会话；用 Redis Lua 保证操作原子性，用 Pulsar 削峰。
- **异步与高并发**：使用 @Async、专用线程池与 CompletableFuture 处理异步任务，结合 Redis Lua 与消息队列处理高并发场景下的原子操作和异步批量持久化。
- **前端与实时交互**：使用 Vue 3 / TypeScript、Vue Router、Pinia、Axios 和 Ant Design Vue 开发表单、数据表格与管理页面，完成前后端接口联调；用 SseEmitter 与 EventSource 实现流式推送与断线重连。
- **部署与运维**：使用 Dockerfile 多阶段构建、Docker Compose 与 Nginx 完成服务部署、反向代理和 SSE 配置；使用 Prometheus、Grafana 和阿里云 ARMS 配置告警与 JVM 诊断大盘。
- **测试与协作**：使用 JUnit 与 pytest 验证关键逻辑和接口行为，熟悉 Git 分支协作与 Pull Request 工作流。

## <img src="https://github.com/MindOfqc/MindOfqc/raw/refs/heads/main/assets/icons/agent.svg" width="36" height="36" align="absmiddle" alt="" /> AI 应用工程

- **模型接入与输出**：使用 Spring AI 接入模型、编写 Prompt 并解析 JSON 输出，熟悉 Anthropic 与 OpenAI 的流式接口。
- **Agent 工作流**：使用 Spring AI Alibaba StateGraph 和 LangGraph 编排流程、传递共享状态并接入人工确认；在[沅笺](https://github.com/MindOfqc/yuanjian-studio)中组织标题、大纲、正文与配图的创作阶段。
- **工具调用与扩展**：理解工具调用循环与参数 Schema，接入 MCP 并支持按需加载工具定义，实现 Agent Skills 热更新与 Hooks。
- **Agent 权限控制**：按权限模式、命令与路径规则拦截工具执行，支持用户确认授权与 Plan Mode 先确认方案再执行。
- **上下文与记忆**：按上下文预算裁剪工具输出、分级压缩并摘要历史，支持 JSONL 落盘恢复会话；按工作上下文、近期判分记录与长期偏好分层管理记忆。
- **RAG 检索增强**：完成文档解析、分块、Embedding、Qdrant 向量召回与重排，按访问范围过滤候选文档；在[清砚学苑](https://github.com/MindOfqc/qingyan-xueyuan)中按课程资料与公共资料分桶检索，并用 RRF 融合证据。
- **多 Agent 协作**：为子 Agent 分配独立上下文、通过任务消息回传结果，使用 Git Worktree 隔离工作区；理解按输入、权限与预算划分角色的多 Agent RAG 编排。
- **运行监测与排障**：通过 Spring AOP 记录 Agent 节点状态、耗时和异常，按任务 ID 定位失败节点。

## <img src="https://github.com/MindOfqc/MindOfqc/raw/refs/heads/main/assets/icons/projects.svg" width="36" height="36" align="absmiddle" alt="" /> 精选项目

| 项目 | 项目说明 | 技术方向 |
| --- | --- | --- |
| [AI Passage Creator · 沅笺](https://github.com/MindOfqc/yuanjian-studio) | AI 图文创作平台，以状态图组织标题、大纲、正文与配图生成，支持阶段确认、编辑和 SSE 流式反馈。 | Java · Spring Boot · Spring AI Alibaba · Vue 3 |
| [CodePaw](https://github.com/MindOfqc/codepaw) | 终端 AI 编程代理的复现与学习项目，涵盖 Agent Loop、分层权限决策、上下文管理、MCP 扩展与多 Agent 协作。 | Java 21 · Coding Agent · MCP |
| [ForgePilot](https://github.com/MindOfqc/ForgePilot) | GitHub 研发协作 AI 工作台，围绕 Issue、PR 和 CI 组织 Agent 工作流，并结合项目知识检索与可追溯的执行过程。 | Python · FastAPI · LangChain / LangGraph · Next.js |

## <img src="https://github.com/MindOfqc/MindOfqc/raw/refs/heads/main/assets/icons/contributions.svg" width="36" height="36" align="absmiddle" alt="" /> 开源贡献

<!-- CONTRIBUTIONS:START -->

我在 **31 个公开仓库**中提交了 [**439 个 PR**](https://github.com/search?q=is%3Apr+is%3Apublic+author%3AMindOfqc+-user%3AMindOfqc&type=pullrequests)，其中 [**192 个已合并**](https://github.com/search?q=is%3Apr+is%3Apublic+is%3Amerged+author%3AMindOfqc+-user%3AMindOfqc&type=pullrequests)。下表展示按 Stars 排名前 10 的仓库；单仓 PR 数包含开启、已合并和未合并关闭的 PR。

| 开源仓库 | Stars | PR 数 | 已合并 | 最近 PR |
| --- | ---: | ---: | ---: | --- |
| [langgenius/dify](https://github.com/langgenius/dify) | 163,264 | [264](https://github.com/langgenius/dify/pulls?q=is%3Apr+author%3AMindOfqc) | [124](https://github.com/langgenius/dify/pulls?q=is%3Apr+is%3Amerged+author%3AMindOfqc) | [2026-12-18](https://github.com/langgenius/dify/pull/48821) |
| [langflow-ai/langflow](https://github.com/langflow-ai/langflow) | 157,369 | [17](https://github.com/langflow-ai/langflow/pulls?q=is%3Apr+author%3AMindOfqc) | [1](https://github.com/langflow-ai/langflow/pulls?q=is%3Apr+is%3Amerged+author%3AMindOfqc) | [2026-12-18](https://github.com/langflow-ai/langflow/pull/17137) |
| [ant-design/ant-design](https://github.com/ant-design/ant-design) | 100,647 | [4](https://github.com/ant-design/ant-design/pulls?q=is%3Apr+author%3AMindOfqc) | [1](https://github.com/ant-design/ant-design/pulls?q=is%3Apr+is%3Amerged+author%3AMindOfqc) | [2026-11-04](https://github.com/ant-design/ant-design/pull/59791) |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 95,810 | [8](https://github.com/OpenHands/OpenHands/pulls?q=is%3Apr+author%3AMindOfqc) | [3](https://github.com/OpenHands/OpenHands/pulls?q=is%3Apr+is%3Amerged+author%3AMindOfqc) | [2026-12-09](https://github.com/OpenHands/OpenHands/pull/20503) |
| [AstrBotDevs/AstrBot](https://github.com/AstrBotDevs/AstrBot) | 48,550 | [13](https://github.com/AstrBotDevs/AstrBot/pulls?q=is%3Apr+author%3AMindOfqc) | [6](https://github.com/AstrBotDevs/AstrBot/pulls?q=is%3Apr+is%3Amerged+author%3AMindOfqc) | [2026-12-09](https://github.com/AstrBotDevs/AstrBot/pull/11772) |
| [trpc/trpc](https://github.com/trpc/trpc) | 40,976 | [6](https://github.com/trpc/trpc/pulls?q=is%3Apr+author%3AMindOfqc) | [5](https://github.com/trpc/trpc/pulls?q=is%3Apr+is%3Amerged+author%3AMindOfqc) | [2026-11-10](https://github.com/trpc/trpc/pull/8034) |
| [solidjs/solid](https://github.com/solidjs/solid) | 37,122 | [2](https://github.com/solidjs/solid/pulls?q=is%3Apr+author%3AMindOfqc) | [1](https://github.com/solidjs/solid/pulls?q=is%3Apr+is%3Amerged+author%3AMindOfqc) | [2026-12-07](https://github.com/solidjs/solid/pull/5354) |
| [vbenjs/vue-vben-admin](https://github.com/vbenjs/vue-vben-admin) | 33,956 | [31](https://github.com/vbenjs/vue-vben-admin/pulls?q=is%3Apr+author%3AMindOfqc) | [31](https://github.com/vbenjs/vue-vben-admin/pulls?q=is%3Apr+is%3Amerged+author%3AMindOfqc) | [2026-12-18](https://github.com/vbenjs/vue-vben-admin/pull/8584) |
| [element-plus/element-plus](https://github.com/element-plus/element-plus) | 27,900 | [6](https://github.com/element-plus/element-plus/pulls?q=is%3Apr+author%3AMindOfqc) | [4](https://github.com/element-plus/element-plus/pulls?q=is%3Apr+is%3Amerged+author%3AMindOfqc) | [2026-11-01](https://github.com/element-plus/element-plus/pull/25040) |
| [dataease/dataease](https://github.com/dataease/dataease) | 24,794 | [14](https://github.com/dataease/dataease/pulls?q=is%3Apr+author%3AMindOfqc) | [10](https://github.com/dataease/dataease/pulls?q=is%3Apr+is%3Amerged+author%3AMindOfqc) | [2026-12-14](https://github.com/dataease/dataease/pull/20283) |

<sub>数据来自 GitHub 公开 PR，不含本人仓库；最近 PR 按创建时间计算，每周自动更新。更新于 2026-12-18（北京时间）。</sub>

<!-- CONTRIBUTIONS:END -->

## <img src="https://github.com/MindOfqc/MindOfqc/raw/refs/heads/main/assets/icons/skills.svg" width="36" height="36" align="absmiddle" alt="" /> 技术方向

<p align="center">
  <img src="https://skillicons.dev/icons?i=java,python,spring,vue,react,nextjs,ts,git,docker,nginx&perline=10" alt="Java, Python, Spring Boot, Vue, React, Next.js, TypeScript, Git, Docker, Nginx" />
</p>

- **后端**：Java · Spring Boot · MyBatis-Flex · Python · FastAPI · SQLAlchemy
- **前端**：Vue 3 · Vue Router · Pinia · React · Next.js · TypeScript
- **数据库与缓存**：MySQL · PostgreSQL · SQLite · Redis · Qdrant
- **AI 应用**：Spring AI / Spring AI Alibaba · LangChain / LangGraph · Agent / 多智能体 · MCP · RAG · 上下文工程 · 分层记忆
- **工程实践**：前后端分离 · API 设计 · 测试与 CI · Docker · Nginx · 云端部署

[查看全部公开项目 →](https://github.com/MindOfqc?tab=repositories)

---

<p align="center">
  持续学习，也持续交付能被真实体验的作品。
</p>
