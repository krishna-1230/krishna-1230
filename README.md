<!-- artwork: scripts/build_assets.py · activity panel: scripts/stats.py · board: scripts/tictactoe.py -->

<p align="center">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/hero-dark-narrow.svg"/>
    <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/hero-light-narrow.svg"/>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"/>
    <img src="assets/hero-light.svg" width="100%" alt="Krishna Gopal V.S, Full-Stack AI Engineer"/>
  </picture>
</p>

<p align="center">
  <a href="https://krishspyk123.vercel.app"><img src="https://img.shields.io/badge/Portfolio-302b63?style=flat-square&logo=vercel&logoColor=white" alt="Portfolio"/></a>
  <a href="https://www.linkedin.com/in/krishna-gopal-v-s-/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0id2hpdGUiIGQ9Ik0yMC40NSAyMC40NWgtMy41NnYtNS41N2MwLTEuMzMtLjAyLTMuMDQtMS44NS0zLjA0LTEuODUgMC0yLjEzIDEuNDUtMi4xMyAyLjk0djUuNjdIOS4zNVY5aDMuNDF2MS41NmguMDVjLjQ4LS45IDEuNjQtMS44NSAzLjM3LTEuODUgMy42IDAgNC4yNyAyLjM3IDQuMjcgNS40NnY2LjI4ek01LjM0IDcuNDNhMi4wNiAyLjA2IDAgMSAxIDAtNC4xMiAyLjA2IDIuMDYgMCAwIDEgMCA0LjEyek03LjEyIDIwLjQ1SDMuNTZWOWgzLjU2djExLjQ1ek0yMi4yMiAwSDEuNzdDLjc5IDAgMCAuNzcgMCAxLjcydjIwLjU2QzAgMjMuMjMuNzkgMjQgMS43NyAyNGgyMC40NWMuOTggMCAxLjc4LS43NyAxLjc4LTEuNzJWMS43MkMyNCAuNzcgMjMuMiAwIDIyLjIyIDB6Ii8+PC9zdmc+" alt="LinkedIn"/></a>
  <a href="mailto:krishspyk1230@gmail.com"><img src="https://img.shields.io/badge/Email-EA4335?style=flat-square&logo=gmail&logoColor=white" alt="Email"/></a>
  <a href="https://leetcode.com/u/krish_spyk/"><img src="https://img.shields.io/badge/LeetCode-B36B00?style=flat-square&logo=leetcode&logoColor=white" alt="LeetCode"/></a>
</p>

I build **agentic systems** and the full stack around them: multi-agent orchestration in **LangGraph**, retrieval that gives a model something real to cite, live tools over **MCP**, and the **Python**, **Go** and **React** that put it all in front of people. Lately I've also been on the other side of the table, writing benchmarks that measure how well coding agents really work.

## `$ neofetch`

<table>
  <tr><td><b>role</b></td><td>Full-Stack AI Engineer</td></tr>
  <tr><td><b>host</b></td><td>Coimbatore, India</td></tr>
  <tr><td><b>latest</b></td><td>AI Evaluation Engineer, freelance</td></tr>
  <tr><td><b>before that</b></td><td>AI Developer at Novintix</td></tr>
  <tr><td><b>education</b></td><td>B.Tech Information Technology, SNS College of Technology, 2022 – 2026 (8.5 CGPA)</td></tr>
  <tr><td><b>certs</b></td><td>Azure AI Fundamentals (AI-900) · OCI 2025 AI Foundations Associate · OCI 2025 Generative AI Professional</td></tr>
  <tr><td><b>ask me about</b></td><td>LangGraph, RAG pipelines, MCP, agent evals, local LLMs</td></tr>
  <tr><td><b>fuel</b></td><td>chai, coffee, and a well-placed <code>print()</code></td></tr>
</table>

## `$ ./how-i-build-agents`

<p align="center">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/agents-dark-narrow.svg"/>
    <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/agents-light-narrow.svg"/>
    <source media="(prefers-color-scheme: dark)" srcset="assets/agents-dark.svg"/>
    <img src="assets/agents-light.svg" width="100%" alt="Animated diagram. A prompt enters a LangGraph router, which picks a text, image, audio, video or docs agent. The result lands in checkpointed graph state backed by RAG memory and MCP tools, passes a human approval gate, and ships. Failed runs go back to the router for a retry."/>
  </picture>
</p>

<p align="center"><sub>Watch the video agent: it fails, goes back to the router, and gets retried. Nothing ships without passing the human gate.</sub></p>

## `$ git log --career`

**AI Evaluation Engineer** · Freelance, remote · `Jul – Aug 2026`
- Built command-line benchmarks for how AI coding agents explore a codebase and work through multi-step problems
- Shipped each task as a reproducible Docker image with its own instructions and automated verifier
- Scored runs with pytest from what the agent left on disk, never from what it printed

**AI Developer** · Novintix · `Jan – Jun 2026`
- Built event-driven multi-agent workflows in LangGraph with conditional routing, retries and failure handling
- Wired up MCP toolchains so agents pull real-time context
- Added human-in-the-loop validation to keep production decisions auditable

**Data Science Intern** · Nxtlogic Software Solutions · `Jun 2025`
- Built a detector for suspicious e-commerce reviews from NLP signals, reviewer behaviour and graph heuristics
- Kept it interpretable, so every flag arrives with its reason

**AI Intern** · Ether Infotech · `Jul 2024`
- Curated a Linux tech-support dataset from scratch and fine-tuned a Llama model on it

## `$ ls ~/projects`

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/cards/orchestrator-dark.svg"/>
    <img src="assets/cards/orchestrator-light.svg" width="400" alt="MultiModal AI Orchestrator (private repo): routes each prompt to a text, image, audio or video workflow, with RAG as memory. LangGraph, MCP, n8n, Next.js."/>
  </picture>
  <a href="https://github.com/krishna-1230/email_ai">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/cards/email-dark.svg"/>
      <img src="assets/cards/email-light.svg" width="400" alt="Contextual Email Assistant: reads the whole Gmail thread, then drafts in your voice from replies you really sent. Gemini, LangChain, Streamlit."/>
    </picture>
  </a>
  <a href="https://github.com/krishna-1230/ai_personal_tutor">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/cards/tutor-dark.svg"/>
      <img src="assets/cards/tutor-light.svg" width="400" alt="Multi-Modal Personal Tutor: type, speak or photograph a maths or physics problem and hear the working read back. Gemini, Whisper, TTS, Streamlit."/>
    </picture>
  </a>
  <a href="https://github.com/krishna-1230/fake_review_ecomm">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/cards/reviews-dark.svg"/>
      <img src="assets/cards/reviews-light.svg" width="400" alt="Fake Review Detector: weighs wording against behaviour, finds review rings, and gives a reason per flag. scikit-learn, NetworkX, Dash."/>
    </picture>
  </a>
  <a href="https://github.com/krishna-1230/fraud_detection_sys">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/cards/fraud-dark.svg"/>
      <img src="assets/cards/fraud-light.svg" width="400" alt="Fraud Insight Dashboard: rules plus boosted trees over synthetic card data, with exact Shapley values. scikit-learn, pandas, Plotly Dash."/>
    </picture>
  </a>
  <a href="https://github.com/krishna-1230/e-comm-shopping">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/cards/store-dark.svg"/>
      <img src="assets/cards/store-light.svg" width="400" alt="StyleSpace E-Commerce: full storefront with search, cart, wishlist, orders and JWT auth over a Go REST API. Next.js, Redux Toolkit, Go Fiber."/>
    </picture>
  </a>
</p>

<details>
<summary><b>The numbers, and what they don't prove</b></summary>
<br/>

| Project | Result | Read it with this in mind |
|:--|:--|:--|
| [Fake Review Detector](https://github.com/krishna-1230/fake_review_ecomm) | Text model: 0.966 average precision on 8,080 held-out reviews | Those fakes were machine-written. On fakes written by people it does no better than chance |
| [Fraud Insight Dashboard](https://github.com/krishna-1230/fraud_detection_sys) | Boosted trees: 0.876 average precision on the latest 20% of transactions | All transactions are synthetic, so real data would score lower |
| [AI Chatbot](https://github.com/krishna-1230/ai_chatbot) | 1,248 intents, and it says so when it doesn't understand | It picks a written reply; it doesn't generate text |

</details>

**More in the drawer**

<table>
  <tr><td><a href="https://github.com/krishna-1230/llama_tune">llama_tune</a></td><td>TinyLlama fine-tuned with QLoRA to ask a clarifying question instead of guessing</td></tr>
  <tr><td><a href="https://github.com/krishna-1230/causal_impact">causal_impact</a></td><td>Did the campaign actually work? Bayesian time-series analysis of sales</td></tr>
  <tr><td><a href="https://github.com/Escanor244/hr-analytics-engine-mvp">hr-analytics-engine</a></td><td>Attrition and burnout risk, with the factors behind each prediction</td></tr>
  <tr><td><a href="https://github.com/krishna-1230/fam-tree">fam-tree</a></td><td>Family tree explorer with 2D and 3D force graphs: Next.js, three.js, Go, MongoDB</td></tr>
  <tr><td><a href="https://github.com/krishna-1230/ai_chatbot">ai_chatbot</a></td><td>Flask chatbot on a small Keras intent model</td></tr>
  <tr><td><a href="https://github.com/krishna-1230/resume_parser">resume_parser</a></td><td>Ranks a stack of PDF résumés against the skills a role needs</td></tr>
</table>

## `$ pip list`

<p align="center">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/stack-dark-narrow.svg"/>
    <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/stack-light-narrow.svg"/>
    <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg"/>
    <img src="assets/stack-light.svg" width="100%" alt="Agents: LangGraph, LangChain, MCP, n8n, Ollama, Claude Code, OpenClaw. Models and RAG: Gemini, Hugging Face, Whisper, PageIndex, ComfyUI. ML and data: PyTorch, TensorFlow, scikit-learn, XGBoost, pandas, NetworkX. Languages: Python, TypeScript, JavaScript, Go, SQL. Web: React, Next.js, Node.js, Flask, Streamlit, Plotly. Stores: PostgreSQL, MySQL, MongoDB, Redis, ChromaDB, Pinecone. Shipping: AWS, Docker, Linux, Git, pytest, Postman."/>
  </picture>
</p>

## `$ git activity --since="1 year"`

<p align="center">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/krishna-1230/krishna-1230/output/activity-dark-narrow.svg"/>
    <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/krishna-1230/krishna-1230/output/activity-light-narrow.svg"/>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/krishna-1230/krishna-1230/output/activity-dark.svg"/>
    <img src="https://raw.githubusercontent.com/krishna-1230/krishna-1230/output/activity-light.svg" width="100%" alt="Contributions over the last year, per week, and public code by language. Redrawn twice a day."/>
  </picture>
</p>

## `$ ./arcade --insert-coin`

<p align="center">
  <b>Two real games where the level is my contribution graph.</b><br/>
  Mouse, keyboard or touch. Then load <b>your own</b> username and play your year.
</p>

<p align="center">
  <a href="https://krishna-1230.github.io/krishna-1230/"><img src="https://img.shields.io/badge/%E2%96%B6%20PLAY-Breakout-39d353?style=for-the-badge&labelColor=0d1117" alt="Play Contribution Breakout"/></a>
  <a href="https://krishna-1230.github.io/krishna-1230/snake.html"><img src="https://img.shields.io/badge/%E2%96%B6%20PLAY-Snake-24c6dc?style=for-the-badge&labelColor=0d1117" alt="Play Contribution Snake"/></a>
</p>

<p align="center">
  <a href="https://krishna-1230.github.io/krishna-1230/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/krishna-1230/krishna-1230/output/breakout-contribution-graph-dark.svg"/>
    <img src="https://raw.githubusercontent.com/krishna-1230/krishna-1230/output/breakout-contribution-graph.svg" width="100%" alt="Breakout playing itself on my contribution graph"/>
  </picture>
  </a>
</p>

<details>
<summary><b>Attract mode: three more that play themselves</b></summary>
<br/>

<p align="center"><b>PAC-MAN</b></p>
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/krishna-1230/krishna-1230/output/pacman-contribution-graph-dark.svg"/>
    <img src="https://raw.githubusercontent.com/krishna-1230/krishna-1230/output/pacman-contribution-graph.svg" width="100%" alt="Pac-Man eating my contribution graph"/>
  </picture>
</p>

<p align="center"><b>GALAGA</b></p>
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/krishna-1230/krishna-1230/output/galaga-contribution-graph-dark.svg"/>
    <img src="https://raw.githubusercontent.com/krishna-1230/krishna-1230/output/galaga-contribution-graph.svg" width="100%" alt="Galaga shooting my contribution graph"/>
  </picture>
</p>

<p align="center"><b>SNAKE</b></p>
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/krishna-1230/krishna-1230/output/github-snake-dark.svg"/>
    <img src="https://raw.githubusercontent.com/krishna-1230/krishna-1230/output/github-snake.svg" width="100%" alt="A snake eating my contribution graph"/>
  </picture>
</p>

</details>

## `$ ./tictactoe --vs-ai`

<p align="center">
  <b>Play me right here, through GitHub issues.</b><br/>
  Click a square, press <b>Create</b> on the issue that opens, and a GitHub Action plays your move.<br/>
  The minimax AI answers and this board updates in about a minute. It slips up now and then, so you can win.
</p>

<!-- TTT:START -->
<p align="center"><b>Game 1</b> · you are X, my AI is O · click a numbered square</p>
<p align="center">
  <a href="https://github.com/krishna-1230/krishna-1230/issues/new?title=ttt%7Cmove%7C1&body=Just%20press%20%2A%2ACreate%2A%2A%20%E2%80%94%20no%20need%20to%20change%20anything.%20The%20bot%20plays%20your%20move%20and%20answers%20in%20about%20a%20minute."><img src="assets/ttt/1.svg" width="88" alt="Play square 1"/></a>
  <a href="https://github.com/krishna-1230/krishna-1230/issues/new?title=ttt%7Cmove%7C2&body=Just%20press%20%2A%2ACreate%2A%2A%20%E2%80%94%20no%20need%20to%20change%20anything.%20The%20bot%20plays%20your%20move%20and%20answers%20in%20about%20a%20minute."><img src="assets/ttt/2.svg" width="88" alt="Play square 2"/></a>
  <img src="assets/ttt/o.svg" width="88" alt="O on square 3"/>
  <br/>
  <a href="https://github.com/krishna-1230/krishna-1230/issues/new?title=ttt%7Cmove%7C4&body=Just%20press%20%2A%2ACreate%2A%2A%20%E2%80%94%20no%20need%20to%20change%20anything.%20The%20bot%20plays%20your%20move%20and%20answers%20in%20about%20a%20minute."><img src="assets/ttt/4.svg" width="88" alt="Play square 4"/></a>
  <img src="assets/ttt/x.svg" width="88" alt="X on square 5"/>
  <a href="https://github.com/krishna-1230/krishna-1230/issues/new?title=ttt%7Cmove%7C6&body=Just%20press%20%2A%2ACreate%2A%2A%20%E2%80%94%20no%20need%20to%20change%20anything.%20The%20bot%20plays%20your%20move%20and%20answers%20in%20about%20a%20minute."><img src="assets/ttt/6.svg" width="88" alt="Play square 6"/></a>
  <br/>
  <a href="https://github.com/krishna-1230/krishna-1230/issues/new?title=ttt%7Cmove%7C7&body=Just%20press%20%2A%2ACreate%2A%2A%20%E2%80%94%20no%20need%20to%20change%20anything.%20The%20bot%20plays%20your%20move%20and%20answers%20in%20about%20a%20minute."><img src="assets/ttt/7.svg" width="88" alt="Play square 7"/></a>
  <a href="https://github.com/krishna-1230/krishna-1230/issues/new?title=ttt%7Cmove%7C8&body=Just%20press%20%2A%2ACreate%2A%2A%20%E2%80%94%20no%20need%20to%20change%20anything.%20The%20bot%20plays%20your%20move%20and%20answers%20in%20about%20a%20minute."><img src="assets/ttt/8.svg" width="88" alt="Play square 8"/></a>
  <a href="https://github.com/krishna-1230/krishna-1230/issues/new?title=ttt%7Cmove%7C9&body=Just%20press%20%2A%2ACreate%2A%2A%20%E2%80%94%20no%20need%20to%20change%20anything.%20The%20bot%20plays%20your%20move%20and%20answers%20in%20about%20a%20minute."><img src="assets/ttt/9.svg" width="88" alt="Play square 9"/></a>
</p>

<p align="center">Humans <b>0</b> · AI <b>0</b> · Draws <b>0</b> · <a href="https://github.com/krishna-1230/krishna-1230/issues/new?title=ttt%7Cnew&body=Just%20press%20%2A%2ACreate%2A%2A%20%E2%80%94%20no%20need%20to%20change%20anything.%20The%20bot%20plays%20your%20move%20and%20answers%20in%20about%20a%20minute.">reset board</a></p>

<details>
<summary><b>🏅 Leaderboard & recent moves</b></summary>

| 🏅 Beat the AI | Wins |
|---|---|
| *nobody yet, be the first* | – |

| Recent moves | Player | Date |
|---|---|---|
| X on 5 | [@krishna-1230](https://github.com/krishna-1230) | 2026-09-26 |

</details>
<!-- TTT:END -->

## `$ ping krishna`

Got an agent that misbehaves, a pipeline that needs routing, or a score to beat? [Email me](mailto:krishspyk1230@gmail.com) or [say hi on LinkedIn](https://www.linkedin.com/in/krishna-gopal-v-s-/).

```text
    .--.
   |o_o |    First, solve the problem.
   |:_/ |    Then, write the code.
  //   \ \
 (|     | )  krishna@coimbatore:~$ exit
/'\_   _/`\
\___)=(___/
```
