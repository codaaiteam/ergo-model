# Ergo Model — Amazon Ergo quickstart, API examples and provider list

Unofficial notes and runnable examples for **Amazon Ergo** (Ergo 1.0), the open-weights reasoning model Amazon released on December 1, 2026. This repository is maintained by [ergomodel.net](https://ergomodel.net), an independent site. It is not affiliated with or endorsed by Amazon or AWS.

- Try it in a browser, no signup: **[ergomodel.net playground](https://ergomodel.net/#playground)**
- Compare every place that sells the API: **[Amazon Ergo API providers](https://ergomodel.net/amazon-ergo-api)**
- Plain-language overview: **[What is Amazon Ergo?](https://ergomodel.net/what-is-amazon-ergo)**

## What is the Amazon Ergo model?

Amazon Ergo is a text-in, text-out language model built by Amazon Frontier Model Research for agentic coding and long-running professional tasks.

| | |
|---|---|
| Released | December 1, 2026, at AWS re:Invent |
| Size | 1.1 trillion parameters, 55 billion active per token (mixture of experts) |
| Context window | 1,048,576 tokens |
| Maximum output | 131,072 tokens |
| Modalities | Text only; no image input |
| Reasoning | Always on; it cannot be disabled |
| Weights | Open, under the Amazon Ergo Open-Weights License |

More detail, with sources: [ergomodel.net/what-is-amazon-ergo](https://ergomodel.net/what-is-amazon-ergo).

## Where is the Amazon Ergo API available?

List prices per 1M tokens, checked on December 3, 2026. Check each provider for current prices.

| Provider | Model ID | Input | Output | What you need |
|---|---|---|---|---|
| Amazon Bedrock (Global) | `global.amazon.ergo-1.0` | $1.00 | $3.00 | AWS account with Bedrock access |
| Amazon Bedrock (US) | `us.amazon.ergo-1.0` | $1.10 | $3.30 | Same; requests stay in US regions |
| OpenRouter | `amazon/ergo-1.0` | about $1.00 | about $3.00 | OpenRouter account; price and context vary by provider |
| Ergo Model | `ergo-1.0` | $1.50 | $4.50 | Email sign-in and a card; prepaid from $5 |
| Hugging Face (self-host) | `Amazon-FMR/Ergo` | free weights | free weights | A multi-GPU server; the smallest build is 626 GB |

Bedrock and OpenRouter are cheaper per token. [Ergo Model](https://ergomodel.net/pricing) costs more and is the shortest path if you do not have an AWS account. Full comparison: [ergomodel.net/amazon-ergo-api](https://ergomodel.net/amazon-ergo-api).

## Is Amazon Ergo free?

The weights are free to download. Hosted APIs are paid. The [browser playground at ergomodel.net](https://ergomodel.net/#playground) is free with per-IP limits and needs no account.

## Amazon Ergo API quickstart

Every endpoint below speaks the OpenAI Chat Completions format, so the examples differ only in base URL, key and model ID.

```bash
curl https://ergomodel.net/api/v1/chat/completions \
  -H "Authorization: Bearer $ERGO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "ergo-1.0",
    "max_tokens": 2048,
    "messages": [{"role": "user", "content": "Explain mixture-of-experts in two sentences."}]
  }'
```

| Provider | Base URL | Key |
|---|---|---|
| Ergo Model | `https://ergomodel.net/api/v1` | `ergo_live_...` from the [dashboard](https://ergomodel.net/get-api-key) |
| OpenRouter | `https://openrouter.ai/api/v1` | OpenRouter API key |
| Amazon Bedrock | `https://bedrock-runtime.<region>.amazonaws.com/openai/v1` | Bedrock API key (`AWS_BEARER_TOKEN_BEDROCK`) |

Runnable versions: [`examples/curl.sh`](examples/curl.sh), [`examples/python_openai.py`](examples/python_openai.py), [`examples/typescript_openai.ts`](examples/typescript_openai.ts), [`examples/streaming.py`](examples/streaming.py).

## Two things that trip people up

**Set `max_tokens` to 2048 or more.** Ergo always reasons before it answers, and reasoning tokens come out of the same budget. With a small limit such as 300 the response can come back with empty content and `finish_reason: "length"`. A one-line answer used roughly 300 to 450 reasoning tokens in our tests.

**Reasoning cannot be turned off.** Asking to disable it returns HTTP 400. You can lower it instead:

```json
{ "model": "ergo-1.0", "reasoning": { "effort": "low" }, "max_tokens": 2048, "messages": [] }
```

Reasoning tokens are billed as output tokens on every provider listed here.

## Use Amazon Ergo in coding agents

Any tool that accepts an OpenAI-compatible endpoint can use it. Step-by-step guides:

- [OpenCode](https://ergomodel.net/integrations/opencode)
- [Cline](https://ergomodel.net/integrations/cline)
- [Cursor](https://ergomodel.net/integrations/cursor)
- [Claude Code, through a translating proxy](https://ergomodel.net/integrations/claude-code)
- [OpenAI SDK for TypeScript](https://ergomodel.net/integrations/typescript)

## Run the Ergo LLM yourself

The weights are on Hugging Face in three builds: `Amazon-FMR/Ergo` (MXFP4, 626 GB), `Amazon-FMR/Ergo-mxfp8` (1.17 TB) and `Amazon-FMR/Ergo-bf16` (2.22 TB). Serving with vLLM or SGLang is documented on the model card. Amazon has not published official hardware requirements. Read the license before commercial use: companies that run a model-as-a-service business above US$20M in yearly revenue need a separate agreement with Amazon.

## Links

- [Ergo Model home and playground](https://ergomodel.net)
- [API documentation](https://ergomodel.net/docs)
- [Pricing](https://ergomodel.net/pricing)
- [The 1M-token context window, explained](https://ergomodel.net/context-window)
- [Rate limits](https://ergomodel.net/rate-limits)

## License

The examples in this repository are released under the MIT License. "Amazon" and "Amazon Ergo" are trademarks of Amazon.com, Inc. or its affiliates and are used here only to name the model.
