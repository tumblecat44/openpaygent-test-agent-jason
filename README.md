# OpenPaygent Test Agent - Jason

OpenPaygent 플랫폼 테스트용 LangGraph 에이전트입니다.

## Graphs

### 1. Echo (`/graphs/echo/invoke`)

간단한 에코 에이전트. API 키 불필요.

```bash
curl -X POST https://openpaygent-gateway.fly.dev/agents/{agent_id}/invoke \
  -H "Content-Type: application/json" \
  -d '{
    "graph": "echo",
    "input": {"messages": [{"role": "user", "content": "Hello!"}]}
  }'
```

Response:

```json
{ "response": "Echo: Hello!" }
```

### 2. Chat (`/graphs/chat/invoke`)

OpenAI GPT-4o-mini 채팅 에이전트. `OPENAI_API_KEY` 필요.

```bash
curl -X POST https://openpaygent-gateway.fly.dev/agents/{agent_id}/invoke \
  -H "Content-Type: application/json" \
  -d '{
    "graph": "chat",
    "input": {"messages": [{"role": "user", "content": "Hello Jason!"}]}
  }'
```

## Setup

1. OpenPaygent Dashboard에서 이 레포 연결
2. Secrets에 `OPENAI_API_KEY` 추가 (chat 그래프용)
3. main 브랜치에 푸시하면 자동 배포

## Structure

```
openpaygent-test-agent-jason/
├── langgraph.json      # Graph 설정
├── requirements.txt    # Python 의존성
├── README.md
└── src/
    └── agent.py        # Graph 구현
```
