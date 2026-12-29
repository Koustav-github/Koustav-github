<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/name-dark.svg" />
  <img src="./assets/name-light.svg" width="440" alt="Koustav Manna" />
</picture>

I train and ship deep learning models. Most of my work is on AI agents: what they are allowed to do, how to test them, and how to catch them when they go wrong.

I'm in my third year of mechanical engineering at Jadavpur University, Kolkata, and an AI intern at mastyf.ai.

[koustav-manna.dev](https://koustav-manna.dev) · [LinkedIn](https://linkedin.com/in/koustav-m) · [X](https://x.com/KoustavMan51112) · [Email](mailto:koustaviitjee@gmail.com)

## Now

- At mastyf.ai I work on MCP agent security, swarm analysis, red-teaming and the backend re-architecture. I built Protocol X, a 421M-parameter encoder that screens every agent tool call in production ([how it was tested](https://koustav-manna.dev/ai-ml/protocol-x)).
- Fine-tuning a tool-use LLM against checks that can be verified: supervised fine-tuning, then rejection sampling, then GRPO.
- Building Codevid, a GitHub App that turns a repo into an explainer video.

## Projects

**[mastyf.ai](https://github.com/Koustav-github/mastyf.ai)** is an open-source firewall that checks every AI agent tool call before it runs. Its policy rules blocked all 287 attacks in its test corpus, a rule check takes about 1.5 ms, and a blocked call never reaches the tool. It runs locally. TypeScript, AGPL-3.0.

**[Verity](https://github.com/Koustav-github/Verity)** detects hallucinations by combining embedding similarity, NLI and RAGAS into one probability. It ships with a monitored deployment pipeline (Prometheus, Grafana, Evidently). PyTorch, Hugging Face.

**[FreshlyFishy](https://github.com/Koustav-github/Fish-Freshness)** tells whether a fish is fresh from a photo. YOLOv8 first checks that there is a fish at all, then EfficientNetV2-S, trained on 22,000 images, makes the call and shows what it looked at: 93.8 mAP@50, 94.4% accuracy, 10× faster, served with ONNX on AWS Lambda. Finalist at Hackforge.

Older: [Penny](https://github.com/Koustav-github/Penny), a stateful financial agent on LangGraph, and [Sieve](https://github.com/Koustav-github/sieve), a need-to-know message router built for the Caspian Buildathon.

## Open source

More than 50 pull requests merged. Three I'd point to:

- [mlflow/mlflow #25135](https://github.com/mlflow/mlflow/pull/25135): auto-tracing was silently switched off during `mlflow.evaluate` for about 30 integrated libraries. The cause was a late-binding closure and state that leaked at teardown.
- [confident-ai/deepeval #3049](https://github.com/confident-ai/deepeval/pull/3049): CSV datasets were corrupted on load without an error, which skewed RAG metrics.
- [future-agi/future-agi #2793](https://github.com/future-agi/future-agi/pull/2793): a `FieldError` broke the cell lookup in auto-annotation. I also reported a way around the PII redaction in their OpenTelemetry instrumentation, privately.

## Tools I use

PyTorch, TensorFlow and Keras, Hugging Face, scikit-learn, XGBoost, OpenCV and YOLOv8 for models. LangGraph, MCP, DeepEval, RAGAS, Evidently and OpenTelemetry for agents and evals. MLflow, TensorBoard, ONNX, FastAPI, AWS, Prometheus and Grafana to ship them. Also C and C++, Next.js, Linux and Git.

## Competitions

- Finalist at Hackforge, Double Slash, Snap Syntax and Epochalypse
- Amazon ML Challenge 2026, Flipkart GRiD 8.0 (AI Engineering), Smart India Hackathon
- GirlScript Summer of Code 2026
