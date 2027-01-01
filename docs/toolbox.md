# Toolbox

Every tool used across the portfolio repositories, grouped by stage of work.
Visual, interactive version (map, one CI run step by step, repo matrix, RU/EN): [`docs/toolbox.html`](https://nailkarimov.github.io/api-test-automation/toolbox.html).

Repositories: [api-test-automation](https://github.com/NailKarimov/api-test-automation), [contract-testing-lab](https://github.com/NailKarimov/contract-testing-lab), [microservices-testing](https://github.com/NailKarimov/microservices-testing), [ledger-api-testing](https://github.com/NailKarimov/ledger-api-testing), [api-protocols-testing](https://github.com/NailKarimov/api-protocols-testing), [ai-api-testing](https://github.com/NailKarimov/ai-api-testing), [ui-e2e-testing](https://github.com/NailKarimov/ui-e2e-testing), [python-testing](https://github.com/NailKarimov/python-testing), [go-testing](https://github.com/NailKarimov/go-testing), [java-testing](https://github.com/NailKarimov/java-testing), [dotnet-testing](https://github.com/NailKarimov/dotnet-testing), [android-testing](https://github.com/NailKarimov/android-testing), [web-quality-audit](https://github.com/NailKarimov/web-quality-audit), [qa-project-template](https://github.com/NailKarimov/qa-project-template), [solar-inverter-testing](https://github.com/NailKarimov/solar-inverter-testing), [ev-charging-testing](https://github.com/NailKarimov/ev-charging-testing), [solar-surplus-charging](https://github.com/NailKarimov/solar-surplus-charging), [battery-can-testing](https://github.com/NailKarimov/battery-can-testing), [verified-modbus-codec](https://github.com/NailKarimov/verified-modbus-codec), [bench-signal-testing](https://github.com/NailKarimov/bench-signal-testing).

## Overview

| Tool                                    | Stage                | Kind                            | api-test-automation | contract-testing-lab | microservices-testing | ledger-api-testing | api-protocols-testing | ai-api-testing | ui-e2e-testing | python-testing | go-testing | java-testing | dotnet-testing | android-testing | web-quality-audit | qa-project-template | solar-inverter-testing | ev-charging-testing | solar-surplus-charging | battery-can-testing | verified-modbus-codec | bench-signal-testing |
| --------------------------------------- | -------------------- | ------------------------------- | ------------------- | -------------------- | --------------------- | ------------------ | --------------------- | -------------- | -------------- | -------------- | ---------- | ------------ | -------------- | --------------- | ----------------- | ------------------- | ---------------------- | ------------------- | ---------------------- | ------------------- | --------------------- | -------------------- |
| TypeScript                              | Write tests          | language                        | ✓                   | ✓                    | ✓                     | ✓                  | ✓                     | ✓              | ✓              |                |            |              |                |                 | ✓                 | ✓                   |                        |                     |                        |                     |                       |                      |
| Node.js 22 + npm                        | Write tests          | runtime                         | ✓                   | ✓                    | ✓                     | ✓                  | ✓                     | ✓              | ✓              |                |            |              |                |                 | ✓                 | ✓                   |                        |                     |                        |                     |                       |                      |
| Playwright Test                         | Write tests          | framework                       | ✓                   | ✓                    | ✓                     | ✓                  | ✓                     | ✓              | ✓              |                |            |              |                |                 | ✓                 | ✓                   |                        |                     |                        |                     |                       |                      |
| zod                                     | Write tests          | library                         | ✓                   |                      | ✓                     |                    | ✓                     | ✓              |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Faker                                   | Write tests          | library                         |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   | ✓                   |                        |                     |                        |                     |                       |                      |
| dotenv + GitHub Secrets                 | Write tests          | config                          | ✓                   |                      |                       |                    |                       |                | ✓              |                |            |              |                |                 |                   | ✓                   |                        |                     |                        |                     |                       |                      |
| ESLint                                  | Keep code clean      | linter                          | ✓                   | ✓                    | ✓                     | ✓                  | ✓                     | ✓              | ✓              |                |            |              |                |                 |                   | ✓                   |                        |                     |                        |                     |                       |                      |
| Prettier                                | Keep code clean      | formatter                       | ✓                   | ✓                    | ✓                     | ✓                  | ✓                     | ✓              | ✓              |                |            |              |                |                 |                   | ✓                   |                        |                     |                        |                     |                       |                      |
| Husky + lint-staged                     | Keep code clean      | git hooks                       | ✓                   | ✓                    | ✓                     | ✓                  | ✓                     | ✓              | ✓              |                |            |              |                |                 |                   | ✓                   |                        |                     |                        |                     |                       |                      |
| axe-core                                | Special test types   | accessibility                   |                     |                      |                       |                    |                       |                | ✓              |                |            |              |                |                 | ✓                 |                     |                        |                     |                        |                     |                       |                      |
| Pa11y CI                                | Special test types   | accessibility                   |                     |                      |                       |                    |                       |                | ✓              |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Playwright toHaveScreenshot             | Special test types   | visual regression               |                     |                      |                       |                    |                       |                | ✓              |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Navigation Timing (Performance API)     | Special test types   | front-end performance           |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 | ✓                 |                     |                        |                     |                        |                     |                       |                      |
| k6                                      | Special test types   | load testing                    |                     |                      | ✓                     |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Lighthouse CI                           | Special test types   | web performance                 |                     |                      |                       |                    |                       |                | ✓              |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Prometheus                              | Read the results     | metrics storage                 |                     |                      | ✓                     |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Grafana                                 | Read the results     | dashboards                      |                     |                      | ✓                     |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Schemathesis                            | Special test types   | property-based / fuzzing        |                     | ✓                    |                       |                    |                       |                |                | ✓              |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| oasdiff                                 | Special test types   | contract drift                  |                     | ✓                    |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Pact                                    | Special test types   | consumer-driven contracts       |                     | ✓                    |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Bruno                                   | Write tests          | api client                      | ✓                   |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| GraphQL (graphql-js)                    | Special test types   | GraphQL API testing             | ✓                   |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| GraphQL Inspector                       | Special test types   | GraphQL schema drift            | ✓                   |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Claude API + evals                      | Special test types   | LLM endpoint testing            |                     |                      |                       |                    |                       | ✓              |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| amqplib (RabbitMQ)                      | Special test types   | event-driven                    |                     |                      | ✓                     |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Docker + Docker Compose                 | Run the system       | containers                      | ✓                   | ✓                    | ✓                     | ✓                  |                       |                | ✓              |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Sock Shop                               | Run the system       | system under test               |                     |                      | ✓                     |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| OWASP Juice Shop                        | Run the system       | system under test               |                     |                      |                       |                    |                       |                | ✓              |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Testcontainers                          | Run the system       | throw-away dependencies         |                     |                      |                       | ✓                  |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| PostgreSQL + pg                         | Run the system       | database                        |                     |                      |                       | ✓                  |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Ledger API (Fastify)                    | Run the system       | own system under test           |                     |                      |                       | ✓                  |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| OAuth 2.0 + JWT (jose)                  | Special test types   | authorization testing           |                     |                      |                       | ✓                  |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| gRPC (grpc-js)                          | Special test types   | RPC over HTTP/2                 |                     |                      |                       |                    | ✓                     |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| WebSocket + SSE (ws)                    | Special test types   | live data push                  |                     |                      |                       |                    | ✓                     |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Model Context Protocol (SDK)            | Special test types   | AI tool server                  |                     |                      |                       |                    |                       | ✓              |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| MCP Inspector                           | Special test types   | MCP client and debugger         |                     |                      |                       |                    |                       | ✓              |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| buf                                     | Keep code clean      | proto lint and breaking changes |                     |                      |                       |                    | ✓                     |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| xvfb                                    | Run the system       | virtual display                 |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 | ✓                 |                     |                        |                     |                        |                     |                       |                      |
| pytest                                  | Write tests          | framework                       |                     |                      |                       |                    |                       |                |                | ✓              |            |              |                |                 |                   |                     | ✓                      | ✓                   | ✓                      | ✓                   | ✓                     |                      |
| Hypothesis                              | Special test types   | property-based                  |                     |                      |                       |                    |                       |                |                | ✓              |            |              |                |                 |                   |                     | ✓                      | ✓                   | ✓                      | ✓                   | ✓                     |                      |
| Locust                                  | Special test types   | load                            |                     |                      |                       |                    |                       |                |                | ✓              |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| ruff + mypy                             | Keep code clean      | linter                          |                     |                      |                       |                    |                       |                |                | ✓              |            |              |                |                 |                   |                     | ✓                      | ✓                   | ✓                      | ✓                   |                       |                      |
| go test + httptest + -race              | Write tests          | framework                       |                     |                      |                       |                    |                       |                |                |                | ✓          |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| go test -fuzz                           | Special test types   | fuzzing                         |                     |                      |                       |                    |                       |                |                |                | ✓          |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| chaos.Proxy                             | Special test types   | chaos                           |                     |                      |                       |                    |                       |                |                |                | ✓          |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| golangci-lint                           | Keep code clean      | linter                          |                     |                      |                       |                    |                       |                |                |                | ✓          |              |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| REST Assured + JUnit 5                  | Write tests          | framework                       |                     |                      |                       |                    |                       |                |                |                |            | ✓            |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| WireMock                                | Run the system       | mock                            |                     |                      |                       |                    |                       |                |                |                |            | ✓            |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Cucumber                                | Special test types   | bdd                             |                     |                      |                       |                    |                       |                |                |                |            | ✓            |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Pact JVM                                | Special test types   | contract                        |                     |                      |                       |                    |                       |                |                |                |            | ✓            |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| JaCoCo                                  | Read the results     | coverage                        |                     |                      |                       |                    |                       |                |                |                |            | ✓            |                |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| NUnit + WebApplicationFactory           | Write tests          | framework                       |                     |                      |                       |                    |                       |                |                |                |            |              | ✓              |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Reqnroll                                | Special test types   | bdd                             |                     |                      |                       |                    |                       |                |                |                |            |              | ✓              |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Playwright .NET                         | Write tests          | ui                              |                     |                      |                       |                    |                       |                |                |                |            |              | ✓              |                 |                   |                     |                        |                     |                        |                     |                       |                      |
| Espresso                                | Write tests          | mobile                          |                     |                      |                       |                    |                       |                |                |                |            |              |                | ✓               |                   |                     |                        |                     |                        |                     |                       |                      |
| Appium 3 + UiAutomator2                 | Write tests          | mobile                          |                     |                      |                       |                    |                       |                |                | ✓              |            |              |                | ✓               |                   |                     |                        |                     |                        |                     |                       |                      |
| Android emulator in CI                  | Run the system       | device                          |                     |                      |                       |                    |                       |                |                |                |            |              |                | ✓               |                   |                     |                        |                     |                        |                     |                       |                      |
| Allure Report                           | Read the results     | reporting                       | ✓                   | ✓                    | ✓                     | ✓                  | ✓                     | ✓              | ✓              | ✓              |            | ✓            | ✓              | ✓               | ✓                 | ✓                   | ✓                      | ✓                   | ✓                      | ✓                   | ✓                     |                      |
| Playwright HTML report + trace          | Read the results     | debugging                       | ✓                   | ✓                    | ✓                     | ✓                  | ✓                     | ✓              | ✓              |                |            |              |                |                 | ✓                 | ✓                   |                        |                     |                        |                     |                       |                      |
| GitHub Actions                          | Automate and publish | CI/CD                           | ✓                   | ✓                    | ✓                     | ✓                  | ✓                     | ✓              | ✓              | ✓              | ✓          | ✓            | ✓              | ✓               | ✓                 | ✓                   | ✓                      | ✓                   | ✓                      |                     | ✓                     |                      |
| GitHub Pages                            | Automate and publish | hosting                         | ✓                   | ✓                    | ✓                     | ✓                  | ✓                     | ✓              | ✓              | ✓              | ✓          | ✓            | ✓              | ✓               | ✓                 | ✓                   | ✓                      | ✓                   | ✓                      |                     | ✓                     |                      |
| Git + GitHub                            | Automate and publish | version control                 | ✓                   | ✓                    | ✓                     | ✓                  | ✓                     | ✓              | ✓              | ✓              | ✓          | ✓            | ✓              | ✓               | ✓                 | ✓                   | ✓                      | ✓                   | ✓                      |                     |                       |                      |
| VS Code                                 | Automate and publish | editor                          | ✓                   | ✓                    | ✓                     | ✓                  | ✓                     | ✓              | ✓              | ✓              | ✓          | ✓            | ✓              | ✓               | ✓                 | ✓                   | ✓                      | ✓                   | ✓                      |                     |                       |                      |
| Playwright for Python                   | Write tests          | browser tests                   |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     | ✓                      | ✓                   | ✓                      | ✓                   |                       |                      |
| pymodbus                                | Special test types   | modbus client                   |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     | ✓                      |                     | ✓                      |                     | ✓                     |                      |
| AnTT (Rattle proof assistant)           | Special test types   | formal verification             |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     | ✓                     |                      |
| pysunspec2                              | Special test types   | SunSpec client                  |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     | ✓                      |                     |                        |                     |                       |                      |
| socat + pyserial                        | Run the system       | virtual serial line             |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     | ✓                      |                     |                        |                     |                       |                      |
| websockets (Python)                     | Special test types   | WebSocket transport             |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        | ✓                   | ✓                      |                     |                       |                      |
| jsonschema + the standard's own schemas | Special test types   | conformance oracle              |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        | ✓                   |                        |                     |                       |                      |
| ocpp (the reference library)            | Special test types   | reference counterparty          |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        | ✓                   |                        |                     |                       |                      |
| Mutation check (own script)             | Keep code clean      | test quality                    |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     | ✓                      | ✓                   | ✓                      | ✓                   | ✓                     |                      |
| JavaScript twin check                   | Special test types   | cross-implementation            |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     | ✓                      | ✓                   | ✓                      | ✓                   |                       |                      |
| python-can                              | Run the system       | can bus library                 |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        | ✓                   |                       |                      |
| cantools                                | Special test types   | dbc / signal decoding           |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        | ✓                   |                       |                      |
| SocketCAN (vcan)                        | Run the system       | kernel interface                |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        | ✓                   |                       |                      |
| cocotb                                  | Special test types   | HDL testbench in Python         |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       | ✓                    |
| Icarus Verilog                          | Run the system       | simulator                       |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       | ✓                    |
| GHDL                                    | Run the system       | simulator                       |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       | ✓                    |
| Unity (ThrowTheSwitch)                  | Write tests          | C test framework                |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       | ✓                    |
| gcc sanitizers (ASan, UBSan)            | Keep code clean      | compiler instrumentation        |                     |                      |                       |                    |                       |                |                |                |            |              |                |                 |                   |                     |                        |                     |                        |                     |                       | ✓                    |

## Write tests

### TypeScript

JavaScript with types. The language all tests and helpers are written in.

- **Why here:** A misspelt field or a wrong argument shows up in the editor, before anything runs. Playwright and most modern frameworks are written in it.
- **Where:** `tsconfig.json, src/, tests/`
- **Command:** `npm run typecheck`
- **Repositories:** api-test-automation, contract-testing-lab, microservices-testing, ledger-api-testing, web-quality-audit, qa-project-template, api-protocols-testing, ai-api-testing, ui-e2e-testing
- **Alternatives:** JavaScript, Python, Java, C#
- **Interview question:** Why types in tests if a test fails at runtime anyway?

### Node.js 22 + npm

The runtime that executes TypeScript/JavaScript outside the browser, plus the npm package manager.

- **Why here:** npm installs every library from package-lock.json in one command, so your machine, CI and an interviewer get the same versions.
- **Where:** `package.json, package-lock.json`
- **Command:** `npm ci`
- **Repositories:** api-test-automation, contract-testing-lab, microservices-testing, ledger-api-testing, web-quality-audit, qa-project-template, api-protocols-testing, ai-api-testing, ui-e2e-testing
- **Alternatives:** pnpm, Yarn, Bun
- **Interview question:** How is npm ci different from npm install?

### Playwright Test

Microsoft's test framework: browser UI tests and API calls (APIRequestContext) in one tool.

- **Why here:** Auto-waiting, parallel runs, retries, projects, fixtures, trace viewer. One framework for UI and API.
- **Where:** `playwright.config.ts, tests/`
- **Command:** `npx playwright test --project=petstore`
- **Repositories:** api-test-automation, contract-testing-lab, microservices-testing, ledger-api-testing, web-quality-audit, qa-project-template, api-protocols-testing, ai-api-testing, ui-e2e-testing
- **Alternatives:** Cypress, Selenium/WebDriver, REST Assured, pytest + requests
- **Interview question:** How do you log in once and reuse it across Playwright tests?

### zod

A schema library: describe what an API response must look like and validate it in one line.

- **Why here:** Contract checks on every response: field types, required fields, enums, ranges. The same schema gives TypeScript its type.
- **Where:** `src/*/schemas.ts, src/support/schema.ts`
- **Command:** `expectSchema(petSchema, res.body)`
- **Repositories:** api-test-automation, microservices-testing, api-protocols-testing, ai-api-testing
- **Alternatives:** JSON Schema + Ajv, Joi, Pydantic
- **Interview question:** How does schema validation differ from checking exact values?

### Faker

A generator of realistic test data: names, emails, text, numbers.

- **Why here:** Each test creates its own unique data, so tests do not collide or depend on fixtures.
- **Where:** `qa-project-template/src`
- **Command:** `faker.lorem.sentence()`
- **Repositories:** qa-project-template
- **Alternatives:** Chance.js, a custom data factory
- **Interview question:** How do you isolate test data in parallel runs?

### dotenv + GitHub Secrets

Secrets and settings come from a local .env file and from GitHub Secrets in CI, never from code.

- **Why here:** The OpenWeather key never reaches the repository and is masked in reports.
- **Where:** `.env.example, config/env.ts`
- **Command:** `OPENWEATHER_API_KEY=… npm test`
- **Repositories:** api-test-automation, qa-project-template, ui-e2e-testing
- **Alternatives:** Vault, 1Password CLI, Doppler
- **Interview question:** How do you store tokens and keys for automated tests?

### Bruno

An API client like Postman: a collection is a folder of plain-text .bru files in git.

- **Why here:** Living Petstore examples for the whole team; bru run in CI keeps the collection from going stale, JUnit goes to Allure.
- **Where:** `collections/petstore/`
- **Command:** `npm run test:bruno`
- **Repositories:** api-test-automation
- **Alternatives:** Postman + newman, Insomnia
- **Interview question:** What does a collection in git give you over a cloud workspace?

### pytest

The Python test framework. Where the system under test speaks HTTP, httpx is the client; where it speaks Modbus or OCPP, a driver of its own is. pytest-xdist runs tests in several processes.

- **Why here:** Scoped fixtures: one server per worker, a server of its own for a test that changes stock, a customer factory.
- **Where:** `tests/`
- **Command:** `pytest -n 4`
- **Repositories:** python-testing, solar-inverter-testing, ev-charging-testing, solar-surplus-charging, battery-can-testing, verified-modbus-codec
- **Alternatives:** unittest, requests
- **Interview question:** How does a session-scoped fixture differ from a function-scoped one?

### go test + httptest + -race

Go's built-in testing: table cases with t.Run, httptest for servers, the -race detector, benchmarks.

- **Why here:** Three real HTTP servers per test in milliseconds; a missing mutex is caught only by -race.
- **Where:** `orders/resilience_test.go`
- **Command:** `go test -race ./...`
- **Repositories:** go-testing
- **Alternatives:** testify, ginkgo
- **Interview question:** What is a data race and how do you find one?

### REST Assured + JUnit 5

A Java DSL for HTTP tests (given/when/then) with JUnit 5 parameterized tests and JSON Schema.

- **Why here:** The fine boundary table (8 points) is checked over HTTP and against the rule in code; 20 members race for 5 copies.
- **Where:** `src/test/java/.../api/`
- **Command:** `mvn test`
- **Repositories:** java-testing
- **Alternatives:** Karate, Retrofit + AssertJ
- **Interview question:** Why check a point both through the API and against the rule in code?

### NUnit + WebApplicationFactory

The whole ASP.NET Core app in memory: no port, services swapped through DI.

- **Why here:** 36 API tests in seconds; a fake TimeProvider decides what "yesterday" is.
- **Where:** `tests/BookingApp.Tests/Api/`
- **Command:** `dotnet test --filter Category=api`
- **Repositories:** dotnet-testing
- **Alternatives:** xUnit, Alba
- **Interview question:** Why run tests in Production, not Development?

### Playwright .NET

Playwright in C# with NUnit (PageTest), traces of failed tests.

- **Why here:** UI on real Kestrel; role and label locators exposed wrong form labels.
- **Where:** `tests/BookingApp.Tests/Ui/`
- **Command:** `dotnet test`
- **Repositories:** dotnet-testing
- **Alternatives:** Selenium WebDriver
- **Interview question:** Why do UI tests need Kestrel, not TestServer?

### Espresso

Android UI tests inside the app process; they wait for an idle UI thread.

- **Why here:** 7 tests on an emulator in CI, including recreate(), which is what a rotation does.
- **Where:** `app/src/androidTest/`
- **Command:** `gradle connectedDebugAndroidTest`
- **Repositories:** android-testing
- **Alternatives:** UI Automator, Compose testing
- **Interview question:** How is Espresso different from Appium?

### Appium 3 + UiAutomator2

Drives the installed APK from outside over WebDriver; a Python client.

- **Why here:** Sees what accessibility services see; found the answer below the fold in landscape.
- **Where:** `appium/`
- **Command:** `pytest appium -v`
- **Repositories:** android-testing, python-testing
- **Alternatives:** Maestro, Detox
- **Interview question:** Why could Appium not find an element that is there in portrait?

### Playwright for Python

The same Playwright, driven from pytest: it opens the built visual page in Chromium and checks it.

- **Why here:** The page is part of the product, not decoration: it is built from the run, so it is tested like everything else. Planting a bug in the live house and watching the matching check go red is a test too.
- **Where:** `tests/test_pages.py`
- **Command:** `pytest -m pages`
- **Repositories:** solar-inverter-testing, ev-charging-testing, solar-surplus-charging, battery-can-testing
- **Alternatives:** Selenium, Cypress, no test at all
- **Interview question:** How do you test a page that draws itself from the data of the last run?

### Unity (ThrowTheSwitch)

A small C unit-test framework: three files you drop into the project.

- **Why here:** The usual choice for embedded code: it builds with the same compiler as the firmware and drags no runtime or dependency onto the target board.
- **Where:** `tests/unit/test_tdc.c, third_party/unity/`
- **Command:** `make strict`
- **Repositories:** bench-signal-testing
- **Alternatives:** Ceedling, CMock, Google Test (C++), Check
- **Interview question:** Why does the logic in firmware/src know nothing about ESP-IDF?

## Keep code clean

### ESLint

A static code analyser. With eslint-plugin-playwright it knows the usual mistakes in tests.

- **Why here:** Catches a forgotten await, test.only, skipped tests and suspicious code before review.
- **Where:** `eslint.config.mjs`
- **Command:** `npm run lint`
- **Repositories:** api-test-automation, contract-testing-lab, microservices-testing, ledger-api-testing, qa-project-template, api-protocols-testing, ai-api-testing, ui-e2e-testing
- **Alternatives:** Biome, oxlint
- **Interview question:** Why is a forgotten await in a test dangerous?

### Prettier

Automatic formatting of code, Markdown, YAML and JSON by one set of rules.

- **Why here:** No whitespace arguments in review; a diff shows only real changes.
- **Where:** `.prettierrc.json`
- **Command:** `npm run format:check`
- **Repositories:** api-test-automation, contract-testing-lab, microservices-testing, ledger-api-testing, qa-project-template, api-protocols-testing, ai-api-testing, ui-e2e-testing
- **Alternatives:** Biome, dprint
- **Interview question:** What is the difference between a linter and a formatter?

### Husky + lint-staged

A pre-commit git hook that runs ESLint and Prettier on the changed files only.

- **Why here:** Unformatted code never gets committed, so CI does not fail on trivia.
- **Where:** `.husky/pre-commit, package.json → lint-staged`
- **Command:** `git commit (runs automatically)`
- **Repositories:** api-test-automation, contract-testing-lab, microservices-testing, ledger-api-testing, qa-project-template, api-protocols-testing, ai-api-testing, ui-e2e-testing
- **Alternatives:** pre-commit (Python), lefthook
- **Interview question:** What belongs in pre-commit and what in CI?

### buf

A tool for .proto files: lint against style rules, and breaking, which compares the contract with its last version.

- **Why here:** In CI and on every PR. On day one lint found RPCs sharing messages, so none could change alone. Self-test: 8 breaking edits caught, adding a field passes.
- **Where:** `buf.yaml, contracts/quotes.v1.binpb, tests/contract`
- **Command:** `npm run proto:lint`
- **Repositories:** api-protocols-testing
- **Alternatives:** protolint, api-linter (Google), manual review
- **Interview question:** Why does renaming a field break JSON clients but not binary ones?

### ruff + mypy

ruff is the linter and formatter, mypy checks types in strict mode.

- **Why here:** They catch bugs before the tests run; strict mypy requires types on every function.
- **Where:** `pyproject.toml`
- **Command:** `ruff check . && mypy services tests`
- **Repositories:** python-testing, solar-inverter-testing, ev-charging-testing, solar-surplus-charging, battery-can-testing
- **Alternatives:** flake8, black, pyright
- **Interview question:** Why static typing in test code?

### golangci-lint

A bundle of Go linters: errcheck, staticcheck, bodyclose, errorlint, noctx.

- **Why here:** In CI it flagged unchecked resp.Body.Close errors.
- **Where:** `.golangci.yml`
- **Command:** `golangci-lint run`
- **Repositories:** go-testing
- **Alternatives:** go vet, staticcheck
- **Interview question:** Why a linter if the code compiles?

### Mutation check (own script)

A script plants one bug at a time in a copy of the source — 38, 41 and 38 of them — runs the whole suite, and records which tests went red.

- **Why here:** A green run says nothing about whether the tests would notice a real defect. This is the only number in the project that answers 'are the tests any good?'. Twice it found a design problem rather than a test gap: a bug that cannot be caught, because two places in the code do the same thing.
- **Where:** `scripts/mutants.py`
- **Command:** `python scripts/mutants.py`
- **Repositories:** solar-inverter-testing, ev-charging-testing, solar-surplus-charging, battery-can-testing, verified-modbus-codec
- **Alternatives:** mutmut, Cosmic Ray, Stryker, Pitest
- **Interview question:** What do you do with a mutant that no test catches and none could?

### gcc sanitizers (ASan, UBSan)

A build with -fsanitize=address,undefined: the compiler inserts checks for memory access and undefined behaviour.

- **Why here:** A C suite can be green while reading past an array or overflowing a signed number. The same tests run a second time under the sanitizers, and that is the build that notices.
- **Where:** `Makefile, .github/workflows/tests.yml`
- **Command:** `make sanitized`
- **Repositories:** bench-signal-testing
- **Alternatives:** Valgrind, clang-tidy, static analysis
- **Interview question:** What do -Wconversion and -Wsign-conversion catch that the sanitizers do not?

## Special test types

### axe-core

Deque's automated accessibility engine, used through @axe-core/playwright.

- **Why here:** Checks a page against WCAG 2.2 AA rules: contrast, labels, roles, structure. Finds roughly a third of issues; the rest needs manual and keyboard testing.
- **Where:** `web-quality-audit/tests/a11y, ui-e2e-testing/tests/a11y`
- **Command:** `npm run test:a11y`
- **Repositories:** web-quality-audit, ui-e2e-testing
- **Alternatives:** Pa11y, Lighthouse, WAVE
- **Interview question:** Can accessibility testing be fully automated?

### Pa11y CI

Command-line accessibility checks for a list of pages; HTML_CodeSniffer by default, independent of axe.

- **Why here:** A second opinion next to axe: where engines agree a finding is solid; each difference is reviewed once and recorded as a known defect or a false positive.
- **Where:** `.pa11yci.js, scripts/pa11y-summary.mjs`
- **Command:** `npm run a11y:pa11y`
- **Repositories:** ui-e2e-testing
- **Alternatives:** axe CLI, Lighthouse accessibility, WAVE
- **Interview question:** Why do two accessibility tools report different things, and which do you trust?

### Playwright toHaveScreenshot

Compares a page or element screenshot with an approved baseline pixel by pixel, with masks and a tolerance.

- **Why here:** Catches what functional tests can't see: a shifted button, a changed colour, a missing icon. Baselines are made in Playwright's Docker image so fonts match.
- **Where:** `tests/visual, tests/__screenshots__, playwright.config.ts`
- **Command:** `npm run test:visual`
- **Repositories:** ui-e2e-testing
- **Alternatives:** Percy, Chromatic, Applitools, BackstopJS
- **Interview question:** How do you keep screenshot tests stable without missing small changes?

### Navigation Timing (Performance API)

TTFB and DOMContentLoaded measured in the browser through the Performance API, plus the time to open a product page.

- **Why here:** A quick speed check on every run without a separate tool. A test fails when the site answers slower than the threshold.
- **Where:** `web-quality-audit/tests/performance`
- **Command:** `npx playwright test tests/performance`
- **Repositories:** web-quality-audit
- **Alternatives:** Lighthouse CI, WebPageTest, sitespeed.io
- **Interview question:** What is TTFB and what are its thresholds?

### k6

Grafana's load testing tool. Scenarios in JavaScript, run in the grafana/k6 container.

- **Why here:** Smoke, load and stress profiles for Sock Shop. p95 and error-rate thresholds act as SLOs: exceed them and the run fails.
- **Where:** `loadtests/, scripts/run-k6.mjs, loadtest.yml`
- **Command:** `npm run loadtest:load`
- **Repositories:** microservices-testing
- **Alternatives:** JMeter, Gatling, Locust, Artillery
- **Interview question:** Why p95 and not the average response time?

### Lighthouse CI

Lighthouse in CI: several runs per page, the median, assertions on LCP, CLS, TBT and resource sizes; a user flow for INP.

- **Why here:** Catches front-end speed regressions on every push. Two limits: the Core Web Vitals target (a warning) and a ceiling from today's value (fails the build).
- **Where:** `lighthouserc.cjs, scripts/lh-flow.mjs, scripts/perf-summary.mjs`
- **Command:** `npm run perf:lhci`
- **Repositories:** ui-e2e-testing
- **Alternatives:** WebPageTest, sitespeed.io, Calibre, SpeedCurve
- **Interview question:** How do lab metrics differ from field metrics, and why can't a normal Lighthouse run measure INP?

### Schemathesis

Generates thousands of requests from an OpenAPI spec and checks the server conforms to it.

- **Why here:** Found 83 spec violations in Petstore (FZ-1 … FZ-8). The baseline separates known defects from new ones.
- **Where:** `fuzz/, fuzz.yml, docs/schemathesis.md`
- **Command:** `npm run fuzz`
- **Repositories:** contract-testing-lab, python-testing
- **Alternatives:** RESTler, Dredd, EvoMaster
- **Interview question:** How is a property-based test different from a regular one?

### oasdiff

Compares two versions of an OpenAPI spec and sorts every difference: error breaks clients, warning may, info is safe.

- **Why here:** The approved Petstore contract is checked against what the container serves and against the public sandbox. Found CD-1: the image serves the old 1.0.17 spec, 7 operations lost their 200 response.
- **Where:** `contracts/, contract.yml, docs/contract-drift.md`
- **Command:** `npm run contract:check`
- **Repositories:** contract-testing-lab
- **Alternatives:** openapi-diff, Optic, Bump.sh, Spectral (linting)
- **Interview question:** Which API changes are backward incompatible?

### Pact

The client's tests record which requests it sends and which fields it reads. The resulting pact file is replayed against the real provider.

- **Why here:** Pet Adoption Web → Petstore: 5 interactions, provider verification 5/5 against the container. A self-test proves an impossible contract is rejected.
- **Where:** `src/consumers/, tests/contract-*, docs/pact.md`
- **Command:** `npm run test:contract`
- **Repositories:** contract-testing-lab
- **Alternatives:** Spring Cloud Contract, Specmatic, PactFlow (broker)
- **Interview question:** How is a contract test different from an integration test?

### GraphQL (graphql-js)

Tests for a GraphQL API: one /graphql endpoint, the client picks the fields, errors arrive in an errors array. The graphql library parses and builds schemas.

- **Why here:** 34 tests against the Rick and Morty API: queries, pagination, errors, security (depth limit, aliases), a REST-twin oracle. Found GQL-2: no query cost limit.
- **Where:** `src/graphql/, tests/graphql, docs/graphql.md`
- **Command:** `npm run test:graphql`
- **Repositories:** api-test-automation
- **Alternatives:** Apollo Client, graphql-request, Karate, Postman GraphQL
- **Interview question:** Why is the HTTP status not enough when testing GraphQL?

### GraphQL Inspector

Compares two GraphQL schemas and sorts changes into breaking, dangerous and safe: oasdiff for GraphQL.

- **Why here:** Live schema via introspection vs the approved one from the source: 0 breaking, 11 safe (Apollo Server's own types).
- **Where:** `contracts/rickandmorty/, tests/graphql/schema-drift.spec.ts`
- **Command:** `npx playwright test tests/graphql/schema-drift.spec.ts`
- **Repositories:** api-test-automation
- **Alternatives:** Apollo Rover (schema checks), graphql-schema-diff
- **Interview question:** What counts as a breaking change in a GraphQL schema?

### Claude API + evals

The Claude API (Messages, tool use, structured outputs) through the official TypeScript SDK; evals check the model's behaviour on a set of examples as a share of passing runs.

- **Why here:** fx-assistant on claude-haiku-5-5. The code around the model is tested against a fake Messages API (free, deterministic, 10/10 planted bugs caught); the model with 13 evals × 3 runs: correctness, no invention, prompt injection with a canary, latency and cost budgets.
- **Where:** `services/fx-assistant, src/llm, tests/llm, evals, tests/evals`
- **Command:** `npm run test:llm`
- **Repositories:** ai-api-testing
- **Alternatives:** promptfoo, DeepEval, OpenAI Evals, LangSmith
- **Interview question:** How do you test a system that gives a different answer to the same question?

### amqplib (RabbitMQ)

A client for the RabbitMQ message broker. Tests read the shipping-task queue directly.

- **Why here:** Verifies the asynchronous side effect of an order: exactly one message, and no silent loss when the broker is down (SS-17, SS-18).
- **Where:** `src/sockshop/queue.ts, tests/sockshop-events`
- **Command:** `npm run test:sockshop`
- **Repositories:** microservices-testing
- **Alternatives:** Kafka clients, Testcontainers modules
- **Interview question:** How do you test asynchronous behaviour without sleep?

### OAuth 2.0 + JWT (jose)

OAuth 2.0 is the protocol for granting access with a token; a JWT is a signed token the API verifies on its own. The jose library signs and verifies tokens and reads the public keys (JWKS).

- **Why here:** Our own authorization server issues tokens for the Ledger API, and the tests forge them (alg: none, a foreign key, expired, wrong aud), check PKCE, refresh-token theft and access to other people's accounts (BOLA). 13 planted bugs caught.
- **Where:** `services/auth-server, tests/auth`
- **Command:** `npm run test:auth`
- **Repositories:** ledger-api-testing
- **Alternatives:** Keycloak or Auth0 in a container, mock-oauth2-server, jsonwebtoken
- **Interview question:** What is the difference between 401 and 403, and what is BOLA?

### gRPC (grpc-js)

A way to call another service's functions over HTTP/2. The API is a .proto file, messages are binary, and a call can stream either way.

- **Why here:** Our own quote service with unary, server, client and bidirectional streaming. The tests check status codes, deadlines (the server drops the work), streams without seq gaps, health and reflection. 12 planted bugs caught.
- **Where:** `proto/quotes/v1, services/quotes, tests/grpc`
- **Command:** `npm run test:grpc`
- **Repositories:** api-protocols-testing
- **Alternatives:** grpcurl, Postman gRPC, ghz or k6 for load, Connect
- **Interview question:** How is a gRPC deadline different from an HTTP client timeout?

### WebSocket + SSE (ws)

Two ways a server pushes data itself: WebSocket, a lasting two-way connection, and SSE, an endless HTTP response of events. The ws library for the server and the test client.

- **Why here:** The same quote feed as gRPC. The tests cut the connection and check resume without gaps (since, Last-Event-ID), the heartbeat that finds dead clients, close codes 1001/1002/1008/1009, leaked subscriptions. 14 planted bugs caught.
- **Where:** `services/quotes/src/realtime.ts, src/realtime, tests/realtime`
- **Command:** `npm run test:realtime`
- **Repositories:** api-protocols-testing
- **Alternatives:** Socket.IO, k6 WebSocket module, Playwright page.routeWebSocket, EventSource
- **Interview question:** How does a client know it missed a message, and what does the server do with a half-open connection?

### Model Context Protocol (SDK)

The standard by which AI assistants reach tools and data: tools, resources and prompts over JSON-RPC via stdio or Streamable HTTP. The official TypeScript SDK for the server and the test client.

- **Why here:** Our own currency MCP server. One suite runs over both transports and checks schemas, errors for the model (isError) vs protocol errors, progress and cancellation, scoped tokens, Origin, and tool-poisoning guards. It found a race in the SDK client. 13 of 14 planted bugs caught, the 14th is equivalent.
- **Where:** `services/fx-mcp, src/mcp, tests/mcp, tests/mcp-http`
- **Command:** `npm run test:mcp`
- **Repositories:** ai-api-testing
- **Alternatives:** MCP Inspector by hand, FastMCP (Python), mcp-go
- **Interview question:** How does a tool error (isError) differ from a JSON-RPC error, and why does it matter to a model?

### MCP Inspector

The official MCP debugger: a web UI, a TUI and a CLI that connect to any MCP server.

- **Why here:** An independent client on SDK v2 (spec 2026-07-28) against our v1 server: a compatibility check. It found a pitfall: the CLI turns amount=100 into a number.
- **Where:** `tests/inspector`
- **Command:** `npx mcp-inspector`
- **Repositories:** ai-api-testing
- **Alternatives:** Claude Desktop as a client, custom scripts
- **Interview question:** Why also test the server with someone else's client?

### Hypothesis

Property-based testing: the test states a rule, the library generates thousands of examples and shrinks a failure.

- **Why here:** It alone caught banker's rounding (M1) by comparing totals with an independent oracle.
- **Where:** `tests/property/`
- **Command:** `pytest tests/property`
- **Repositories:** python-testing, solar-inverter-testing, ev-charging-testing, solar-surplus-charging, battery-can-testing, verified-modbus-codec
- **Alternatives:** fast-check (JS), jqwik (Java)
- **Interview question:** What is a test oracle?

### Locust

Load scenarios as Python classes: browsers and buyers weighted 4:1.

- **Why here:** It found 0.3 % of 500s from a shared SQLite connection that no functional test saw; a script checks p95 budgets.
- **Where:** `load/locustfile.py`
- **Command:** `locust -f load/locustfile.py --headless -u 30 -t 45s`
- **Repositories:** python-testing
- **Alternatives:** k6, JMeter
- **Interview question:** Why don't functional tests find threading bugs?

### go test -fuzz

Go's built-in fuzzing: random inputs to the parser; a failing one is saved to testdata/fuzz.

- **Why here:** Checks that the parser never panics, accepts only valid input and loses nothing in a round trip.
- **Where:** `inventory/fuzz_test.go`
- **Command:** `go test ./inventory -fuzz FuzzParseReservation -fuzztime 30s`
- **Repositories:** go-testing
- **Alternatives:** go-fuzz, Schemathesis
- **Interview question:** How does fuzzing differ from property-based testing?

### chaos.Proxy

Our own proxy between the services: latency, 500s, dropped connections, a black hole, an outage.

- **Why here:** Checks timeouts, retries with an idempotency key and the circuit breaker, and that inventory never reserves twice.
- **Where:** `chaos/chaos.go`
- **Command:** `go test -race ./orders`
- **Repositories:** go-testing
- **Alternatives:** Toxiproxy, Chaos Mesh
- **Interview question:** Why is a retry after a timeout dangerous and how do you fix it?

### Cucumber

BDD: scenarios in Gherkin, steps in Java, Scenario Outline with an examples table.

- **Why here:** The lending rules read like a document; reports in Allure and Cucumber HTML.
- **Where:** `src/test/resources/features/`
- **Command:** `mvn test -Dtest=RunCucumberTest`
- **Repositories:** java-testing
- **Alternatives:** Reqnroll (.NET), behave (Python)
- **Interview question:** Who writes BDD scenarios, and when do they hurt?

### Pact JVM

Pact for Java: the consumer records interactions, the provider replays them with @State.

- **Why here:** A fresh library per interaction, so "member 1" really is the first member.
- **Where:** `src/test/java/.../contract/`
- **Command:** `mvn test -Dtest=*Pact*`
- **Repositories:** java-testing
- **Alternatives:** Spring Cloud Contract
- **Interview question:** What is a provider state?

### Reqnroll

BDD for .NET (SpecFlow's successor): Gherkin with C# steps.

- **Why here:** The booking rules read like a document; a trap: steps without ^…$ are read as Cucumber expressions.
- **Where:** `tests/BookingApp.Tests/Features/`
- **Command:** `dotnet test`
- **Repositories:** dotnet-testing
- **Alternatives:** Cucumber (Java), SpecFlow
- **Interview question:** How does a Cucumber expression differ from a regular expression?

### pymodbus

The mature Python Modbus library: an RTU and TCP client that does what industrial software does.

- **Why here:** A second, independent client against my own simulator: if my hand-built frames and pymodbus disagree, the simulator is wrong, not the test. That checks conformance rather than my code agreeing with itself.
- **Where:** `tests/test_clients.py`
- **Command:** `pytest tests/test_clients.py`
- **Repositories:** solar-inverter-testing, solar-surplus-charging, verified-modbus-codec
- **Alternatives:** libmodbus, QModMaster, hand-built frames only
- **Interview question:** Why run the same tests through someone else's client when your own already passes?

### AnTT (Rattle proof assistant)

The proof assistant of Anthropic's Rattle language: a program and statements about it are written in one language, and the checker admits a statement only if its proof is correct.

- **Why here:** A test checks examples; a proof covers every input: CRC-16/MODBUS and the RTU frame are proved for any bytes. A proof cannot tell whether the specification itself is right, so known-answer tests and pymodbus stay alongside.
- **Where:** `src/*.antt, antt-project.json, docs/proofs.md`
- **Command:** `antt check --no-cache src`
- **Repositories:** verified-modbus-codec
- **Alternatives:** Lean 4, Coq/Rocq, Isabelle, Dafny, F*
- **Interview question:** If the code is proved correct, why does it still need tests?

### pysunspec2

The SunSpec Alliance's own client: it reads an inverter's model map the way real monitoring software does.

- **Why here:** An oracle I did not write. It finds the things my own tests cannot see in a register map: a wrong model length, a forgotten scale factor, models in the wrong order.
- **Where:** `tests/test_sunspec.py`
- **Command:** `pytest tests/test_sunspec.py`
- **Repositories:** solar-inverter-testing
- **Alternatives:** SunSpec Dashboard, reading the spec by hand
- **Interview question:** What is a SunSpec scale factor, and why do people get it wrong?

### websockets (Python)

A WebSocket client and server with subprotocol support — the very `ocpp1.6` that a station and a back office agree on.

- **Why here:** OCPP lives on a WebSocket, and the tests go through a real one rather than around it: losing the network mid-charge is not an exception in the code, it is a closed connection and a queue of events to be sorted out afterwards.
- **Where:** `src/*/drivers/ocpp.py, tests/test_interop.py`
- **Command:** `DRIVER=ocpp pytest`
- **Repositories:** ev-charging-testing, solar-surplus-charging
- **Alternatives:** aiohttp, autobahn, a fake transport
- **Interview question:** What should happen to a transaction if the network drops in the middle of a charge?

### jsonschema + the standard's own schemas

Every message, both ways, judged by the JSON schemas published with the OCPP standard: 78 files for 1.6 and 128 for 2.0.1.

- **Why here:** The oracle is not my code. A committee wrote the schemas, and they catch what I would not have thought of: an extra field, a string where a number belongs, an identifier that is too long. A test that checks my code against my own idea of the standard proves nothing.
- **Where:** `tests/support/schemas.py`
- **Command:** `pytest tests/test_envelope.py`
- **Repositories:** ev-charging-testing
- **Alternatives:** reading the specification by hand, a hand-written validator
- **Interview question:** Why take the validation schema from the standard rather than write your own?

### ocpp (the reference library)

The open reference implementation of OCPP in Python. In the interop tests it stands at the other end of a real socket, once as the station and once as the back office.

- **Why here:** Somebody else's implementation at the far end of the wire is the most honest interoperability check available without somebody else's hardware. It also ships the standard's official schemas.
- **Where:** `tests/test_interop.py`
- **Command:** `pytest tests/test_interop.py`
- **Repositories:** ev-charging-testing
- **Alternatives:** CitrineOS, EVerest, SteVe in Docker
- **Interview question:** How is interoperability with another implementation different from validating against a schema?

### JavaScript twin check

The visual page lives in a browser, so the model and the controller are written a second time in JavaScript. Node replays the recorded days through the twin and compares every decision with Python — 88 560 of them across 20 days — and in the charging project the Modbus frames and OCPP messages too, byte for byte.

- **Why here:** A picture that is not the system under test is worse than no picture, because it is convincing. A difference fails the build and the page does not ship.
- **Where:** `site/test/twin.test.mjs`
- **Command:** `node site/test/twin.test.mjs`
- **Repositories:** solar-inverter-testing, ev-charging-testing, solar-surplus-charging, battery-can-testing
- **Alternatives:** trusting the page, screenshots of the real run
- **Interview question:** How do you prove an interactive demo behaves like the real system?

### cantools

Reads a DBC file and encodes or decodes a frame's signals according to it.

- **Why here:** A second opinion on the bit layout. The project's own encoder lays the bytes out by hand and cantools reads the same DBC independently: agreement proves the layout rather than one library's habit.
- **Where:** `battery-can-testing/dbc/battery.dbc, tests/test_signals.py`
- **Command:** `pytest tests/test_signals.py`
- **Repositories:** battery-can-testing
- **Alternatives:** canmatrix, Vector CANdb++, Kvaser Database
- **Interview question:** Why can't you encode and verify with the same library?

### cocotb

A library for writing a testbench for Verilog and VHDL in Python: coroutines wait on a clock edge and read or drive the module's ports.

- **Why here:** One testbench drives both the Verilog and the VHDL and compares each against the Python reference model — the same code, instead of writing the oracle twice in two hardware languages.
- **Where:** `tests/sim/tdc_testbench.py, tests/sim/test_simulation.py`
- **Command:** `pytest tests/sim -q`
- **Repositories:** bench-signal-testing
- **Alternatives:** UVM (SystemVerilog), VUnit, a testbench written in the HDL itself
- **Interview question:** Why does the testbench read only the two output lines and never the position counter?

## Run the system

### Docker + Docker Compose

Containers: the system under test starts with one command and behaves the same everywhere. Compose describes several services at once.

- **Why here:** A private Petstore for the functional tests, Pact and fuzzing; 13 Sock Shop containers with MongoDB, MySQL and RabbitMQ; PostgreSQL from Testcontainers. Chaos tests stop containers mid-test.
- **Where:** `infra/petstore, infra/sock-shop, src/ledger/fixtures.ts`
- **Command:** `npm run stack:up`
- **Repositories:** api-test-automation, contract-testing-lab, microservices-testing, ledger-api-testing, ui-e2e-testing
- **Alternatives:** Podman, Kubernetes (kind), Testcontainers
- **Interview question:** Why does a tester need Docker?

### Sock Shop

Weaveworks' microservices demo shop: catalogue, cart, users, orders, payment, shipping.

- **Why here:** A realistic microservices system for end-to-end, load, chaos and event tests. 18 defects found, SS-1 … SS-18.
- **Where:** `infra/sock-shop/docker-compose.yml`
- **Command:** `npm run stack:up`
- **Repositories:** microservices-testing
- **Alternatives:** Online Boutique, eShopOnContainers
- **Interview question:** What changes in testing when moving from a monolith to microservices?

### OWASP Juice Shop

OWASP's training web shop on Angular + Material, deliberately insecure; runs from one Docker image.

- **Why here:** A real SPA with registration, basket, checkout and a mobile layout: a full customer journey for UI e2e. 8 UI defects found, including a DOM XSS and nameless buttons.
- **Where:** `.github/workflows/tests.yml (service container), npm run shop:up`
- **Command:** `npm run shop:up && npm test`
- **Repositories:** ui-e2e-testing
- **Alternatives:** Sauce Demo, Conduit (RealWorld), your own app in Docker
- **Interview question:** How do you keep UI tests independent when they share one database?

### Testcontainers

A library that starts a real dependency (PostgreSQL here) in a throw-away Docker container from test code and removes it afterwards.

- **Why here:** Every Playwright worker gets its own clean, freshly migrated database, so the Ledger API tests can assert exact row counts and balances.
- **Where:** `src/ledger/fixtures.ts`
- **Command:** `npm run test:ledger`
- **Repositories:** ledger-api-testing
- **Alternatives:** docker compose, embedded databases, H2 (Java), shared test DB
- **Interview question:** Why not mock the database in integration tests?

### PostgreSQL + pg

The relational database and the pg Node.js client the tests use to read tables directly.

- **Why here:** Checks the API cannot offer: balance = sum of entries, every movement = two entries summing to zero, the schema refuses bad data (CHECK, FK).
- **Where:** `services/ledger-api/migrations, src/ledger/Db.ts`
- **Command:** `SELECT … FROM ledger_entries`
- **Repositories:** ledger-api-testing
- **Alternatives:** MySQL, SQL Server, Oracle; Knex, Prisma
- **Interview question:** How do you verify that an operation is atomic?

### Ledger API (Fastify)

Our own small wallets-and-transfers service on Fastify: idempotent transfers, double-entry ledger, row locks.

- **Why here:** Public APIs never open their database. Here 47 tests compare answers with the tables; all five planted bugs were caught.
- **Where:** `services/ledger-api, tests/ledger, docs/ledger-api.md`
- **Command:** `npm run ledger:dev`
- **Repositories:** ledger-api-testing
- **Alternatives:** Express, NestJS, Spring Boot
- **Interview question:** How do you test protection against double charging?

### xvfb

A virtual display on Linux: the browser believes it has a screen.

- **Why here:** The Practice Software Testing shop sits behind Cloudflare, which blocks headless browsers, so CI runs headed Chrome inside xvfb.
- **Where:** `web-quality-audit/.github/workflows/tests.yml`
- **Command:** `xvfb-run -a npm test`
- **Repositories:** web-quality-audit
- **Alternatives:** headless mode, cloud browsers (BrowserStack)
- **Interview question:** Headless vs headed: when does it matter?

### WireMock

An HTTP stand-in for an external service: responses, delays, faults, stateful scenarios.

- **Why here:** The catalogue answers 404, 500, stalls, resets, sends HTML; each test checks the answer and the number of calls.
- **Where:** `src/test/java/.../mock/`
- **Command:** `mvn test -Dtest=CatalogueFaultsTest`
- **Repositories:** java-testing
- **Alternatives:** MockServer, Hoverfly, Mockoon
- **Interview question:** How is a mock different from a stub?

### Android emulator in CI

An API 30 emulator in GitHub Actions (android-emulator-runner, KVM).

- **Why here:** Espresso and Appium on every push without a device farm.
- **Where:** `.github/workflows/tests.yml`
- **Command:** `reactivecircus/android-emulator-runner`
- **Repositories:** android-testing
- **Alternatives:** Firebase Test Lab, BrowserStack
- **Interview question:** Emulator or a real device: when which?

### socat + pyserial

socat makes a pair of linked virtual serial ports and pyserial talks down them. The same tests run in memory, through socat, and over a real USB-RS485 adapter.

- **Why here:** Between 'the function returned bytes' and 'the bytes arrived down a wire' lives a whole class of bug: timing, buffering, timeouts. Three links catch them before any hardware exists.
- **Where:** `tests/conftest.py, bench/`
- **Command:** `LINK=socat pytest`
- **Repositories:** solar-inverter-testing
- **Alternatives:** com0com, a real adapter only, mocking the port
- **Interview question:** Which bugs show up over socat that do not show up in memory?

### python-can

The CAN bus library for Python: one interface to hardware, to a virtual bus and to the Linux kernel's SocketCAN.

- **Why here:** The same suite runs over three links: a bus in memory, python-can's virtual bus and a real vcan0. The difference between them is exactly what breaks when a bench moves into a vehicle.
- **Where:** `battery-can-testing/src/battery_lab/bus.py`
- **Command:** `LINK=virtual pytest`
- **Repositories:** battery-can-testing
- **Alternatives:** SocketCAN raw sockets, canlib, Vector XL
- **Interview question:** How is a virtual bus different from the kernel's vcan, and when does the difference show?

### SocketCAN (vcan)

The CAN network stack in the Linux kernel. vcan is a virtual interface that behaves like a real adapter.

- **Why here:** Frames take the same path through the kernel as they would through a USB adapter. CI brings the interface up in two commands and the whole suite runs over it.
- **Where:** `.github/workflows/tests.yml, tests/support/can_tools.py`
- **Command:** `sudo ip link add dev vcan0 type vcan && sudo ip link set up vcan0`
- **Repositories:** battery-can-testing
- **Alternatives:** a real USB-CAN adapter, Vector VN, PCAN
- **Interview question:** What does a run over vcan give you that an in-memory bus does not?

### Icarus Verilog

A free Verilog simulator: it builds the circuit description and plays it out cycle by cycle.

- **Why here:** One apt command to install and it runs in GitHub Actions. A turn at 6 rpm is 800 million cycles of the real 80 MHz clock, so the clock is a build parameter and the simulation runs scaled down.
- **Where:** `hdl/verilog/tdc_generator.v, tests/sim/test_simulation.py`
- **Command:** `apt-get install -y iverilog`
- **Repositories:** bench-signal-testing
- **Alternatives:** Verilator, ModelSim, Vivado Simulator
- **Interview question:** What sets the timescale in the build, and why do all the clock edges land on top of each other without it?

### GHDL

A free VHDL simulator. Its mcode backend builds and runs without any vendor library.

- **Why here:** The VHDL and the Verilog are checked by the same cocotb testbench, so the suite cannot tell which language it is talking to and a disagreement is with the specification rather than between two implementations.
- **Where:** `hdl/vhdl/tdc_generator.vhd, tests/sim/test_simulation.py`
- **Command:** `ghdl -r --workdir=build/sim/... tdc_generator`
- **Repositories:** bench-signal-testing
- **Alternatives:** NVC, ModelSim, Riviera-PRO
- **Interview question:** Why does GHDL report 'cannot find entity' when the code is right there?

## Read the results

### Prometheus

A time-series database; here it receives k6 metrics through remote write and stores durations as native histograms.

- **Why here:** Exact percentiles over any window through PromQL instead of averaged p95s. Metrics live over time: you see when latency grew.
- **Where:** `infra/observability/docker-compose.yml`
- **Command:** `npm run obs:up`
- **Repositories:** microservices-testing
- **Alternatives:** InfluxDB, Grafana Cloud k6, Datadog
- **Interview question:** Why can't p95 values from different intervals be averaged?

### Grafana

Dashboards on top of Prometheus; the k6 dashboard is code (a script generates the JSON) and is provisioned on start.

- **Why here:** Shows load over time: VUs, requests/s, p95 per endpoint against the SLO, errors, dropped iterations. Each run's panels are saved as pictures on Pages.
- **Where:** `infra/observability/grafana, scripts/build-dashboard.mjs, scripts/grafana-snapshots.mjs`
- **Command:** `OBSERVE=1 node scripts/run-k6.mjs catalogue-browse load`
- **Repositories:** microservices-testing
- **Alternatives:** k6 web dashboard, Kibana, Chronograf
- **Interview question:** Why can the requests-per-second graph of a closed model mislead about the server's limit?

### JaCoCo

Java line and branch coverage.

- **Why here:** 88 % of lines; the report is on Pages next to Allure.
- **Where:** `pom.xml`
- **Command:** `mvn test → target/site/jacoco`
- **Repositories:** java-testing
- **Alternatives:** IntelliJ coverage
- **Interview question:** Why does 100 % coverage not mean no bugs?

### Allure Report

A run report: test tree, steps, request/response attachments, failure categories, history charts.

- **Why here:** Managers and developers can read it. History across runs exposes flaky tests and the pass-rate trend.
- **Where:** `allure/categories.json, scripts/allure-prepare.mjs`
- **Command:** `npm run allure:generate && npm run allure:open`
- **Repositories:** api-test-automation, contract-testing-lab, microservices-testing, ledger-api-testing, web-quality-audit, qa-project-template, api-protocols-testing, ai-api-testing, ui-e2e-testing, python-testing, java-testing, dotnet-testing, android-testing, solar-inverter-testing, ev-charging-testing, solar-surplus-charging, battery-can-testing, verified-modbus-codec
- **Alternatives:** ReportPortal, Playwright HTML report, TestRail
- **Interview question:** Which report metrics do you show the team?

### Playwright HTML report + trace

Playwright's built-in report; for UI, a trace: a step-by-step recording of actions, DOM, network and console.

- **Why here:** A failed test can be debugged without re-running it: open the trace and see the page at every step.
- **Where:** `playwright-report/ (CI artifact)`
- **Command:** `npx playwright show-report`
- **Repositories:** api-test-automation, contract-testing-lab, microservices-testing, ledger-api-testing, web-quality-audit, qa-project-template, api-protocols-testing, ai-api-testing, ui-e2e-testing
- **Alternatives:** videos and screenshots, Cypress Cloud
- **Interview question:** How do you debug a test that fails only in CI?

## Automate and publish

### GitHub Actions

CI built into GitHub: workflow files say when and how tests run.

- **Why here:** Runs on every push and PR, nightly on a schedule, and manually with a chosen suite. Annotations and a summary show on the run page.
- **Where:** `.github/workflows/*.yml`
- **Command:** `push → Actions`
- **Repositories:** api-test-automation, contract-testing-lab, microservices-testing, ledger-api-testing, web-quality-audit, qa-project-template, api-protocols-testing, ai-api-testing, ui-e2e-testing, python-testing, go-testing, java-testing, dotnet-testing, android-testing, solar-inverter-testing, ev-charging-testing, solar-surplus-charging, verified-modbus-codec
- **Alternatives:** GitLab CI, Jenkins, TeamCity, Azure DevOps
- **Interview question:** Which tests run on a PR and which nightly?

### GitHub Pages

Free static hosting from the gh-pages branch; peaceiris/actions-gh-pages publishes to it.

- **Why here:** The Allure report, the Schemathesis report and the visual guides open from a link, no download needed. Handy in an interview.
- **Where:** `gh-pages branch`
- **Command:** `nailkarimov.github.io/api-test-automation`
- **Repositories:** api-test-automation, contract-testing-lab, microservices-testing, ledger-api-testing, web-quality-audit, qa-project-template, api-protocols-testing, ai-api-testing, ui-e2e-testing, python-testing, go-testing, java-testing, dotnet-testing, android-testing, solar-inverter-testing, ev-charging-testing, solar-surplus-charging, verified-modbus-codec
- **Alternatives:** Netlify, S3, ReportPortal
- **Interview question:** How do you keep Allure history between CI runs?

### Git + GitHub

Version control and repository hosting. SSH key login, 2FA.

- **Why here:** Change history, review, a public portfolio. Every commit triggers CI.
- **Where:** `github.com/NailKarimov`
- **Command:** `git push`
- **Repositories:** api-test-automation, contract-testing-lab, microservices-testing, ledger-api-testing, web-quality-audit, qa-project-template, api-protocols-testing, ai-api-testing, ui-e2e-testing, python-testing, go-testing, java-testing, dotnet-testing, android-testing, solar-inverter-testing, ev-charging-testing, solar-surplus-charging
- **Alternatives:** GitLab, Bitbucket
- **Interview question:** Why is force-pushing a shared branch dangerous?

### VS Code

The editor, with the ESLint, Prettier and Playwright Test extensions.

- **Why here:** Run and debug a single test with a click, record locators, see lint errors as you type.
- **Where:** `local machine`
- **Command:** `Testing → ▶`
- **Repositories:** api-test-automation, contract-testing-lab, microservices-testing, ledger-api-testing, web-quality-audit, qa-project-template, api-protocols-testing, ai-api-testing, ui-e2e-testing, python-testing, go-testing, java-testing, dotnet-testing, android-testing, solar-inverter-testing, ev-charging-testing, solar-surplus-charging
- **Alternatives:** WebStorm, Cursor
- **Interview question:** How do you find a stable locator?

## Standards we test against

- WCAG 2.2 AA / EN 301 549 — web-quality-audit
- OWASP API Security Top 10 — microservices-testing
- ISO/IEC/IEEE 29119-3 — api-test-automation
- OpenAPI 3 — contract-testing-lab
- RFC 9110 (HTTP) — contract-testing-lab
- OAuth 2.0 / RFC 6749, 7636, 9068 — ledger-api-testing
- gRPC status codes, gRPC Health Checking Protocol — api-protocols-testing
- Model Context Protocol 2025-11-25, RFC 9728 — ai-api-testing
- OWASP Top 10 for LLM Applications (prompt injection) — ai-api-testing
- Modbus Application Protocol V1.1b3, Modbus over Serial Line, Modbus TCP — solar-inverter-testing
- SunSpec information model (1, 101, 120, 123) — solar-inverter-testing
- OCPP 1.6 Edition 2 (JSON), OCPP 2.0.1 Edition 3 — ev-charging-testing
- IEC 61851-1 (control-pilot states, the 6 A floor) — ev-charging-testing
- IEC 61851-1 current steps, carried over Modbus TCP and OCPP 1.6J — solar-surplus-charging
- ISO 11898-1 (CAN arbitration, error counters, bus-off) — battery-can-testing
- ISO 14229 (UDS services and negative response codes) — battery-can-testing
- ISO 15765-2 (ISO-TP segmentation) — battery-can-testing
- Modbus over Serial Line V1.02 (CRC-16 and the RTU frame, proved) — verified-modbus-codec
- IEEE 1364-2001 (Verilog) — bench-signal-testing
- IEEE 1076 (VHDL) — bench-signal-testing
