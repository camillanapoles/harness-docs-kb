


----
# KFS — `knowledge.framework.sandbox`
## Documento 1/3 — Arquitetura e Categorização

> **Fonte:** `Meta-fundation-sandbox-bootstrap-parte1.md`, `...-parte2.md`, `...-PARTE3.1.md`
> **Status:** diagnóstico de leitura (não é implementação)
> **Escopo:** traduzir o plano dos anexos em (a) um mapa de categorias estáveis, (b) os contratos de fronteira entre elas e (c) as lacunas que precisam de decisão antes do código.
>
> Documentos irmãos: [`01-requisitos.md`](01-requisitos.md) · [`02-roadmap-topificado.md`](02-roadmap-topificado.md)

---

## 1. O que os anexos especificam (leitura sintética)

Os três anexos não são três projetos: são **três estágios de refinamento do mesmo artefato**.

| Anexo | Conteúdo | Papel no plano | O que vira norma |
|---|---|---|---|
| **Parte 1** | LayerFS (store/branch/commit/layer/workspace/overlay/sandbox) + harness GARDIAN de isolamento; depois bootstrap em 8 camadas (repo, swarm factory, specs/kanban, CI GitOps, event-driven, Result, DB rígido, doc-render) | Define **onde** o trabalho acontece (mount LayerFS) e **como** o trabalho é julgado (Regras GARDIAN) | Bloco A do `AGENTS.md`; `sandboxed()`; tríade Spec/Kanban/Fases; Camadas 0–8 |
| **Parte 2** | Repetição expandida da Parte 1 com código: `AgentFactory`, `Guardian`, `Inspector`, FastAPI CRUD, `render(tipo, id)`, `Base(id, FK)`, `ci.yml`; e o **DEV Agent** (dono exclusivo da fundação, gate via metaclasse) | Fixa **quem pode escrever o quê** e o **formato do código** (factory-first, Result, query/tool-action) | Matriz de permissão; `FoundationMeta`; `DevPlatformService`; fitness functions |
| **Parte 3.1** | Consolidação em **P0→P9** com contratos de entrada/saída por parte e tabela de retro-complementaridade | Fixa **a topologia do programa**: partes autônomas que só conhecem a interface da vizinha | O grafo P0→P9; `AGENTS.md` unificado (A+B+C); laço fim-a-fim |

**Núcleo do sistema.** O anexo descreve um *meta-framework* — não um app. Ele produz e governa outros softwares. Três subsistemas acoplados por **quatro invariantes**:

1. **Isolamento físico** — nenhuma ação fora de um `mount` LayerFS.
2. **Isolamento de contexto** — produção nunca lê o interior do core; só `contract_spec` + SDK.
3. **Monopólio de escrita** — só o DEV escreve `FOUNDATION_CORE`.
4. **Documento é função do dado** — `doc = render(template[TIPO], objeto[ID])`.

Todo o resto (factory, eventos, Result, Kanban, CI) existe para tornar esses quatro **mecanicamente verdadeiros**, não apenas declarados.

---

## 2. Diagrama de camadas

```
┌──────────────────────────────────────────────────────────────────────────────┐
│ C7 PLANEJAMENTO            spec.yaml → kanban (gitificado) → fases           │
│                            "nenhuma branch sem spec aprovada"                │
└───────────────────────────────┬──────────────────────────────────────────────┘
                                │ demanda (SPC-xxx)
┌───────────────────────────────▼──────────────────────────────────────────────┐
│ C0 CONTRATOS & INVARIANTES   glossário · INV-1..4 · ADRs · AGENTS.md A+B+C    │
│                              "a lei que as outras 9 categorias obedecem"     │
└───┬──────────────────┬───────────────────┬───────────────────┬───────────────┘
    │                  │                   │                   │
┌───▼─────────┐ ┌──────▼────────┐ ┌────────▼────────┐ ┌────────▼──────────────┐
│ C1 EXECUÇÃO │ │ C6 GOVERNANÇA │ │ C2 KERNEL       │ │ C8 ENTREGA            │
│ LayerFS     │ │ GUARDIAN      │ │ Result          │ │ CI · fitness fns      │
│ create →    │ │ INSPECTOR     │ │ Factory/Meta    │ │ GitOps · canário      │
│ mount →     │ │ DEV Agent     │ │ Registry        │ │ promoção · rollback   │
│ exec →      │ │ handoffs      │ │ DomainEvent     │ │                       │
│ commit →    │ │ matriz perm.  │ │ Gates           │ │                       │
│ unmount     │ │               │ │                 │ │                       │
└───┬─────────┘ └──────┬────────┘ └────────┬────────┘ └────────┬──────────────┘
    │                  │                   │                   │
    │            ┌─────▼───────────────────▼───────────────────▼──────────────┐
    │            │ C3 DADOS & AUDITORIA                                       │
    │            │ Base(id, created_at) · FK+índice · repo · transação        │
    │            │ outbox/event_store · cache invalidável · idempotência      │
    │            └─────┬──────────────────────────────────────────────────────┘
    │                  │ repositório é a única porta de DB
    │            ┌─────▼──────────────────────────────────────────────────────┐
    │            │ C4 API & CONTRATO        FastAPI                           │
    │            │ QUERY (GET) · TOOL-ACTION (POST/PUT/DELETE)                │
    │            │ erros padronizados · contract_spec.json (OpenAPI, semver)  │
    │            └─────┬──────────────────────────────────────────────────────┘
    │                  │ contract_spec = única ponte
    │            ┌─────▼──────────────────────────────────────────────────────┐
    │            │ C5 PRODUÇÃO & CONTEXT ISOLATION                            │
    │            │ src/api-client (SDK gerado) · src/app · src/bff            │
    │            │ sem ORM, sem tabela, sem regra duplicada                   │
    │            └─────┬──────────────────────────────────────────────────────┘
    │                  │ objetos publicados
    │            ┌─────▼──────────────────────────────────────────────────────┐
    └───────────▶│ C9 DOCUMENTAÇÃO AGÊNTICA                                   │
                 │ render(template[TIPO], objeto[ID]) → docs/generated        │
                 │ índice, grafo, páginas de gate/entidade/evento             │
                 └────────────────────────────────────────────────────────────┘
```

Leitura do diagrama: **C0 governa**, **C1 contém fisicamente**, **C2 fornece as primitivas**, **C3 persiste**, **C4 expõe**, **C5 consome sem ver**, **C6 julga**, **C7 encomenda**, **C8 prova**, **C9 publica**. Nenhuma seta aponta de C5 para C3/C4 — essa ausência é o invariante #2.

---

## 3. Catálogo de categorias

| ID | Categoria | Escopo | Artefatos principais | Dono | Contrato de saída |
|---|---|---|---|---|---|
| **C0** | Contratos & Invariantes | glossário, invariantes, ADRs, `AGENTS.md` | `AGENTS.md`, `docs/adr/ADR-00x.md`, `contracts/GLOSSARY.md` | humano + GUARDIAN | texto-de-sistema que precede todo prompt; nenhuma implementação o contradiz |
| **C1** | Execução física (LayerFS) | sandbox, branch, mount, exec, commit, unmount | `scripts/sandboxed.mjs`, `swarm/runtime/layerfs.py` | Ops/Infra | `sandboxed(cmd) → Result` com unmount garantido em `finally` |
| **C2** | Kernel de objetos | Result, metaclasse, registry, eventos, gates | `foundation/primitives/meta.py`, `foundation/factory.py`, `foundation/events/`, `foundation/gates/` | DEV | toda primitiva nasce registrada + versionada + testada |
| **C3** | Dados & auditoria | modelo rígido, repositório, transação, outbox, cache | `foundation/db/base.py`, `foundation/db/models/`, `migrations/`, `foundation/db/repo.py` | DEV | `alembic check` limpo; evento e estado atômicos |
| **C4** | API & contrato | FastAPI, queries/tool-actions, erros, OpenAPI, SDK | `backend/api/`, `contracts/contract_spec.json`, `src/api-client/` | DEV (API) / Ops (SDK build) | contrato versionado, SDK reproduzível por hash |
| **C5** | Produção & context isolation | app, BFF, consumo de gates | `src/app/`, `src/bff/` | Coder/Planner | zero dependência de `db|models|infrastructure` |
| **C6** | Governança & agentes | Guardian, Inspector, DEV, swarm factory, handoffs | `swarm/agents/`, `swarm/governance/`, `foundation/dev/service.py` | Guardian (regras) / DEV (fundação) | `ValidationResult` auditável + `UsageInstruction` |
| **C7** | Planejamento | spec, kanban, fases, priorização | `kanban/specs/SPC-xxx/spec.yaml`, `kanban/kanban.md`, `kanban/flow.yaml` | Planner | spec aprovada → branch permitida |
| **C8** | Entrega | CI, fitness functions, GitOps, canário | `.github/workflows/ci.yml`, `architecture-gates.yml`, `deploy/` | Ops | merge/deploy só com todos os gates verdes |
| **C9** | Documentação agêntica | templates por tipo, render, índice, drift | `docs/templates/*.j2`, `docs/generator.py`, `docs/generated/` | Doc agent | toda página rastreável a um objeto com ID |

### 3.1 Regra de dependência (uma direção só)

```
C0 ← todas
C7 → C1 → C2 → C3 → C4 → C5
                 ↑
             C6 (transversal: lê tudo, escreve só C2/C3 via DEV)
C8 valida C2..C5 e publica
C9 lê C2..C5 e publica
```

Proibido: `C5 → C3`, `C5 → C4` (import direto), `C4 → C5`, `C9 → C5`, e qualquer `C* → C1` que não seja via `sandboxed()`.

---

## 4. Grafo de dependências e caminho de uma mudança

```
                    ┌──────────┐
                    │  SPC-xxx │  (C7: spec aprovada, estado=queued)
                    └────┬─────┘
                         │
                    ┌────▼─────────────────────────────────────────────┐
                    │ branch.fork() no LayerFS  (C1)                   │
                    └────┬─────────────────────────────────────────────┘
                         │ mount
        ┌────────────────▼──────────────────┐
        │ Coder precisa de gate inexistente │
        │ → "BLOQUEIO DE CONTRATO"          │
        └────────────────┬──────────────────┘
                         │ PrimitiveRequest
        ┌────────────────▼──────────────────────────────────────────────┐
        │ DEV (C6) — único escritor de C2/C3/C4                         │
        │   existe no contract_spec?                                    │
        │     sim → UsageInstruction (nada é escrito)                    │
        │     não → FactoryGateBuilder → metaclass → registry            │
        │           + teste gerado + contrato + evento                   │
        └────────────────┬──────────────────────────────────────────────┘
                         │ UsageInstruction (endpoint, payload, erros)
        ┌────────────────▼──────────────────────────────────────────────┐
        │ C5 consome via SDK tipado  →  422/403 = gate, não contornar    │
        └────────────────┬──────────────────────────────────────────────┘
                         │
   ┌─────────────────────▼──────────────────────────────────────────────┐
   │ C6 GUARDIAN valida cada passagem   │  C6 INSPECTOR vigia riscos     │
   └─────────────────────┬──────────────────────────────────────────────┘
                         │
   ┌─────────────────────▼──────────────────────────────────────────────┐
   │ C8: guardian → test → verify-db → contract → arch-gates → build    │
   │     → staging → canário → produção (aprovação)                     │
   └─────────────────────┬──────────────────────────────────────────────┘
                         │ merge
   ┌─────────────────────▼──────────────────────────────────────────────┐
   │ C9 render(tipo, id) publica doc   │  C7 move card para deployed     │
   └────────────────────────────────────────────────────────────────────┘
```

Esse é o **laço fechado** prometido no anexo (P0→P9). O ponto crítico: o retorno do DEV é **instrução**, não código copiado — é isso que impede a produção de virar uma segunda implementação do core.

---

## 5. Fronteiras de escrita (matriz executável)

| Papel | Pode escrever | Pode ler | Nunca vê | Guarda |
|---|---|---|---|---|
| **DEV** | `foundation/`, `backend/`, `migrations/`, `contracts/` | tudo | — | GARDIAN |
| **Planner / Coder / QA / Doc / Ops** | `src/app/`, `src/bff/`, `docs/generated/` | `contract_spec`, SDK, specs | `foundation/`, `backend/`, `migrations/` | GARDIAN |
| **GUARDIAN** | nada | registros, diffs, eventos | — | self |
| **INSPECTOR** | nada (só telemetria/eventos) | métricas, fila, drift | — | — |
| **Humano** | tudo, via PR | tudo | — | CI + revisão |

Implementação: `ALLOWED_PATHS[role]` aplicado por **dois** mecanismos independentes — wrapper de runtime (C6) e fitness function no CI (C8). Um sozinho é contornável; os dois juntos não são.

---

## 6. Diagramas de estado

### 6.1 Ciclo de vida da spec / card

```
backlog ──aprovada──▶ queued ──branch──▶ in_progress ──PR──▶ in_review
   ▲                     │                    │                  │
   │                     │                    │            gates verdes
   │                     │                    │                  ▼
   │                     │                    └──────────▶  deployed
   │                     │                                       │
   └─────rejeitada───────┴───────────────rollback────────────────┘
                                                               done
```

Transições válidas são **dados** (`kanban/flow.yaml`), não convenção. CI valida `from → to` e exige `spec_id` + `pr_url` + `gates[]`.

### 6.2 Ciclo de vida do gate (a primitiva central)

```
[request] → preconditions()
              ├─ Err → ValidationResult(blocked_by, reason)  → 422 + auditoria
              └─ Ok  → apply()
                         ├─ Err → rollback transação → 409/422
                         └─ Ok  → persist + append(evento) + invalidate(cache)
                                    → ToolActionResult
```

Nenhuma transição de estado fora desse trilho. `apply()` que escreve sem `preconditions()` é violação de C2.

---

## 7. Modelo de dados (objetos → tabelas)

```
┌──────────────┐        ┌────────────────────┐       ┌──────────────────┐
│    spec      │1      N│ acceptance_criterion│       │  contract_version│
│ id (uuid)    ├────────│ id, spec_id (FK)    │       │ id, semver, hash │
│ code SPC-xxx │        │ text, verified      │       │ breaking, at     │
│ state        │        └────────────────────┘       └────────┬─────────┘
│ owner        │1                                             │1
│ phase        ├──────┐                              ┌────────▼─────────┐
└──────┬───────┘      │N                             │   gate_primitive │
       │1             ▼                              │ id, key, kind    │
       │      ┌───────────────┐                       │ schema_hash, ver │
       │      │ spec_gate_link│                       │ created_by       │
       │      │ spec_id (FK)  │                       └────────┬─────────┘
       │      │ gate_key (FK) │                                │1
       │      └───────┬───────┘                                │N
       │              │                              ┌─────────▼────────┐
       │              └─────────────────────────────▶│ usage_instruction│
       │                                             │ id, gate_key(FK) │
       │                                             │ requester_agent  │
       │                                             │ payload_schema   │
       │                                             └──────────────────┘
       │1
       ▼N
┌──────────────────┐      ┌──────────────────┐     ┌────────────────────┐
│ documentation_   │      │  domain_event    │     │  guardian_decision │
│ object           │      │ event_id (uuid)  │     │ id, agent, action  │
│ id, tipo, ref_id │      │ aggregate_id     │     │ path, rule, result │
│ payload (jsonb)  │      │ type, schema_ver │     │ reason, at         │
│ version, hash    │      │ payload, trace_id│     └────────────────────┘
└──────────────────┘      │ occurred_at      │
                          └──────────────────┘     ┌────────────────────┐
                                                   │       risk         │
   doc = render(tipo, ref_id)                      │ id, kind, severity │
                                                   │ source, status     │
                                                   │ spec_id (FK, null) │
                                                   └────────────────────┘
```

Regras de rigidez (viram CI em C3/C8):

- Toda tabela tem `id` (UUID) + `created_at`.
- Toda FK tem alvo existente, `nullable` explícito e índice.
- `documentation_object` é polimórfico **por `tipo` + `ref_id`**, com `payload` versionado e `hash` para detectar drift de render.
- `domain_event` é *append-only*: sem `UPDATE`, sem `DELETE` (constraint/role).
- `guardian_decision` é o log de auditoria de bloqueios: toda recusa é um registro, não uma exceção perdida.

---

## 8. Rastreabilidade: anexo → categoria

| Anexo | Parte | Categoria | Observação |
|---|---|---|---|
| P1 — LayerFS | P1 | **C1** | `sandboxed()` só é válido com `finally { unmount }` |
| P1 — bootstrap Camadas 0–8 | — | **C0, C2, C3, C7, C8, C9** | cada camada mapeia 1:1 |
| P2 — AgentFactory/Guardian/Inspector | P2 | **C6** | Guardian hoje valida "record"; precisa de contrato de entrada |
| P2 — DEV Agent | P3 | **C6 + C2** | `DevPlatformService` é o ponto de entrada de C2 |
| P2/P3.1 — DB rígido | P4 | **C3** | `verify-db` é o gate |
| P2/P3.1 — FastAPI CRUD + contrato | P5 | **C4** | query vs tool-action é semântica de rota, não de verbo |
| P3.1 — TARGET_APP + SDK | P6 | **C5** | depende de SDK gerado, não escrito |
| P3.1 — CI/GitOps + fitness | P7 | **C8** | `no-db-in-target` é o invariante #2 em forma de teste |
| P3.1 — doc-render | P8 | **C9** | `TEMPLATE_REGISTRY` precisa de interface única |
| P3.1 — Kanban + AGENTS | P9 | **C7 + C0** | kanban gitificado é fonte de estado, não relatório |

---

## 9. Leitura crítica — lacunas e conflitos a resolver antes do código

Os anexos são fortes em intenção e fracos em alguns contratos. Estes são os pontos que, se não forem fechados, fazem a implementação divergir do plano.

| # | Achado | Onde | Impacto | Decisão necessária |
|---|---|---|---|---|
| **D1** | `TEMPLATE_REGISTRY` é um `dict` de lambdas em um trecho e é chamado como `TEMPLATE_REGISTRY.create(tipo)` em outro | P2/P3.1 §8 | Quebra o padrão factory que o próprio documento exige | Uma única interface: `TemplateFactory.create(tipo) → DocTemplate` |
| **D2** | `Result` aparece com `ok/value/error`, mas também com `bind_and_apply`, `ok_or`, `finalize_if_passed` | P1/P2/P3.1 | Cada parte inventa um `Result` diferente | Fixar API mínima do `Result` (ver RF-KRN-01) |
| **D3** | `FoundationRegistry.register` faz `getattr(cls, kind.upper())` — recebe a classe e não o registry | P2 §4 | Bug imediato na primeira primitiva | `getattr(FoundationRegistry, kind.upper())` + teste |
| **D4** | `FoundationMeta` registra também classes base e abstratas | P2/P3.1 §3 | Registry poluído; `create("gates", ...)` ambíguo | `__abstract__ = True` + registro só de concretas |
| **D5** | Guardian retorna `ValidationResult`, Inspector retorna `Result` | P2/P3.1 §2 | Dois vocabulários de erro no mesmo laço | `ValidationResult` é especialização de `Result`; um só tipo público |
| **D6** | "commit + evento" descrito como sequencial, sem garantia de atomicidade | P1 §6, P2 §6 | Estado e auditoria divergem em falha parcial | **Transactional outbox** (evento na mesma transação; dispatcher depois) |
| **D7** | Cache "invalidado por evento" sem ordem/entrega garantida | P1 §6, P3.1 P4 | Leitura suja após escrita | Invalidação pós-commit + `version` no cache key + TTL de segurança |
| **D8** | Doc: às vezes gerada como arquivo, às vezes renderizada no GET | P1 §7 vs P3.1 §8 | Drift entre arquivo e objeto | Render sob demanda é a verdade; artefato estático é *snapshot* com hash verificado |
| **D9** | Kanban "movido por CI" sem máquina de estados formal | P1 §3, P2 §6 | Cards em estado impossível | `flow.yaml` + validador de transição (RF-PLN-02) |
| **D10** | `contract_spec` "versionado" sem regra de compatibilidade | P3.1 P5/P7 | Breaking change silencioso quebra C5 | SemVer de contrato + ADR obrigatório em major |
| **D11** | Ausência de idempotência em writes e de concorrência otimista | P2/P3.1 P4 | Duplo clique = duplo pedido | `idempotency_key` + `version`/`If-Match` |
| **D12** | Timeout de `exec` (110s) citado como exemplo, sem política | P1 | Comando longo morre no meio da escrita | Política de timeout + comando assíncrono com job id |
| **D13** | "100% garantido" é afirmação retórica; não há métrica | todos | Não é falsificável | Converter em gates medíveis (ver `02-roadmap` §7) |
| **D14** | Nenhuma menção a autenticação/autorização de API, tenancy ou segredos | todos | Sistema não implantável fora de localhost | Fora do escopo inicial declarado — registrar como decisão explícita, não como esquecimento |

> **Regra de leitura:** os anexos definem *o que* deve ser verdadeiro. Eles não definem, em vários pontos, *como provar* que é verdadeiro. O Documento 2 fecha os enunciados; o Documento 3 fecha as provas.

---

## 10. Resumo de uma página

```
C0  lei ............ 4 invariantes + AGENTS.md + ADRs
C1  cela ........... LayerFS: create→mount→try→commit→finally unmount
C2  átomos ......... Result · Factory+metaclass · Registry · DomainEvent · Gate
C3  memória ........ Base(id,FK) · repo · transação · outbox · cache versionado
C4  boca ........... FastAPI: QUERY (GET) / TOOL-ACTION (POST) · OpenAPI semver
C5  corpo .......... app+BFF consumindo só o SDK — proibido ORM/tabela/regra
C6  juiz ........... GUARDIAN bloqueia · INSPECTOR antecipa · DEV é a única porta
C7  pauta .......... spec.yaml → kanban (máquina de estados) → fases
C8  prova .......... guardian → test → verify-db → contract → arch-gates → deploy
C9  vitrine ........ render(template[TIPO], objeto[ID]) — doc é função do dado
```
