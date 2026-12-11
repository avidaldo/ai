# Artificial Intelligence 2026/27

Materials for two modules of the specialisation course in Artificial Intelligence and Big Data, taught together as one path:

- **SAA · Machine Learning Systems**: how models learn from data, how they are trained, and how to tell whether they really work.
- **PIA · AI Programming**: building software with AI: Python and its tooling, language models, retrieval, agents, deployment and automation.

A [Spanish translation](https://github.com/NainIglesias/ai/tree/traduccion-es) is maintained by [NainIglesias](https://github.com/NainIglesias).

## Roadmap

The year in fifteen stages. The chart and the table's last column estimate when the group works on each one: follow those dates rather than the stage numbers, since stages of the two modules overlap. **The dates are estimates, not deadlines.** Only the exams are fixed: the other dates move with how the group progresses, each week's work is presented in the weekly session and in the forum post after it, and every change is made on this page. Materials are usually published well before they are needed, and you can always go ahead. If an exercise takes you longer, as numpy-mnist may if you are new to programming, finish it with your AI coding assistant, make sure you understand every line it writes, and move on with the group: the next stage doesn't wait.

Each stage belongs to one module: if you take only one, follow its rows, plus two of the other's. PIA's stage 6 needs SAA's note [Language models from the outside](saa/concepts/background/language_models.md) (standard), from stage 2, and PIA's stage 11 needs SAA's stage 10.

**Each stage links its topic: a README with the stage's path, to work through in order.** The path marks the tier of each item. **Core** items (★) are the key ideas, the ones the materials emphasise; **standard** items, unmarked, are the rest of the path. Core and standard items are both the course: any of them can come up in the exams, in the quiz or in the practical part. **Complementary** items are optional and never assessed: **support** reinforces the basics, and a **deep dive** goes further. Items marked *(coming)* are being written, and are linked when they are ready.
  
<table>
<thead>
<tr><th colspan="4" align="left">🟦 SAA · Machine Learning Systems &emsp; 🟧 PIA · AI Programming</th></tr>
<tr>
    <th align="right">#</th><th align="left">Stage</th><th align="left">Topic</th><th align="left">Estimated dates</th>
</tr>
</thead>
<tbody>

<tr><th colspan="4"></th></tr>
<tr><th colspan="4" align="left">Term 1</th></tr>
<tr><th colspan="4"></th></tr>
<tr><td align="right">1</td><td>🟧 Getting started</td><td><a href="pia/setup/README.md">Setting up</a>: your tools, your fork of numpy-mnist, and your GitHub username in the aula virtual</td><td nowrap>14–25 Oct</td></tr>
<tr><td align="right">2</td><td>🟦 What AI and machine learning are</td><td><a href="saa/concepts/README.md">The map of the year</a>: each family of models, seen from the outside</td><td nowrap>19–25 Oct</td></tr>
<tr><td align="right">3</td><td>🟧 Python for AI</td><td><a href="pia/setup/README.md#python-for-ai">Why Python rules AI</a>, although it is slow</td><td nowrap>19 Oct – 1 Nov</td></tr>
<tr><td align="right">4</td><td>🟧 Working with data</td><td><a href="pia/python-data-essentials/README.md">Python data essentials</a>: NumPy for arrays and pandas for tables</td><td nowrap>26 Oct – 6 Dec</td></tr>
<tr><td align="right">5</td><td>🟦 Supervised learning</td><td><a href="saa/supervised-learning/README.md">Supervised learning</a>: regression, classification, and how to tell whether a model really works; <a href="saa/data-preparation/README.md">Data preparation</a> after its part 3; the property-valuation project alongside, until Christmas; part 4, classification, 25–31 Jan</td><td nowrap>9 Nov – 31 Jan</td></tr>
<tr><td align="right">6</td><td>🟧 Building with language models</td><td><a href="pia/llm-apps/README.md">Building with language models</a>: local and remote models, prompts, structured output, testing and measuring a component that uses a model</td><td nowrap>7 Dec – 17 Jan</td></tr>
<tr><td></td><td colspan="2"><em>Christmas</em></td><td nowrap><em>22 Dec – 7 Jan</em></td></tr>
<tr><td align="right">7</td><td>🟧 Serving models</td><td>A model behind a web API and a demo, in a container, deployed <em>(coming)</em></td><td nowrap>18–31 Jan</td></tr>
<tr><th colspan="4"></th></tr>
<tr><td></td><td><b>February exams</b></td><td>Term 1 (stages 1–7)</td><td nowrap>🟦 SAA <b>Tue 2 Feb</b><br>🟧 PIA <b>Thu 4 Feb</b></td></tr>

<tr><th colspan="4"></th></tr>
<tr><th colspan="4" align="left">Term 2</th></tr>
<tr><th colspan="4"></th></tr>
<tr><td align="right">8</td><td>🟦 Neural networks</td><td>How a network learns, networks for tables, convolutional networks, reusing a pretrained network <em>(coming)</em></td><td nowrap>1–28 Feb</td></tr>
<tr><td align="right">9</td><td>🟧 Agents and MCP</td><td>Tool calling, agents that use tools safely, and MCP, a standard way to connect models to tools <em>(coming)</em></td><td nowrap>1 Feb – 21 Mar</td></tr>
<tr><td align="right">10</td><td>🟦 How language models work</td><td>From words as counts to embeddings, attention and transformers <em>(coming)</em></td><td nowrap>15 Mar – 4 Apr</td></tr>
<tr><td></td><td colspan="2"><em>Easter</em></td><td nowrap><em>22–29 Mar</em></td></tr>
<tr><td align="right">11</td><td>🟧 Retrieval-augmented generation (RAG)</td><td>A model's answers grounded in your own documents, citing their sources <em>(coming)</em></td><td nowrap>30 Mar – 18 Apr</td></tr>
<tr><td align="right">12</td><td>🟧 Automation and business</td><td>AI systems that run on their own, and whether they are worth it <em>(coming)</em></td><td nowrap>19 Apr – 2 May</td></tr>
<tr><td align="right">13</td><td>🟦 Unsupervised learning</td><td>Clustering, dimensionality reduction and anomaly detection <em>(coming)</em></td><td nowrap>26 Apr – 16 May</td></tr>
<tr><td align="right">14</td><td>🟧 Vision and voice with pretrained models</td><td><a href="https://github.com/avidaldo/computer-vision">Computer vision</a>: OpenCV, YOLO, CLIP embeddings and a face-authentication app. Voice: speech to text and text to speech <em>(coming)</em></td><td nowrap>10–23 May</td></tr>
<tr><td align="right">15</td><td>🟦 Reinforcement learning</td><td><a href="saa/reinforcement-learning/README.md">Learning from rewards</a>: agents, environments and Q-learning</td><td nowrap>10–23 May</td></tr>
<tr><th colspan="4"></th></tr>
<tr><td></td><td><b>May exams</b></td><td>The whole year (stages 1–15)</td><td nowrap>🟦 SAA <b>Mon 24 May</b><br>🟧 PIA <b>Wed 26 May</b></td></tr>
<tr><th colspan="4"></th></tr>
<tr><td></td><td><b>June exams</b></td><td>The whole year (stages 1–15)</td><td nowrap>🟦 SAA <b>Thu 10 Jun</b><br>🟧 PIA <b>Mon 14 Jun</b></td></tr>
</tbody>
</table>
  

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="course/roadmap-dark.svg">
  <img alt="The year at a glance: the stages of SAA and PIA from October to June, with the holidays and the exams" src="course/roadmap.svg">
</picture>

## How to work

1. **Follow the [roadmap](#roadmap)** by its estimated dates, from stage 1, which sets up your tools. Each stage has a topic: open its README and work through its path in order. Run `git pull` to get each topic as it is published.
2. **Plan about 10 hours a week** for both modules, the weekly session included; they alternate in blocks.
3. **Practise.** Reading and running is not enough: build the projects below, and try the practice tasks that some topics and worked examples suggest. Practice is never graded, and it is the best preparation for the exams.

## The projects

Public repositories that you fork and build on through the year, step by step. More may be added as the year goes.

| Project | Module | What you build | Starts |
| --- | --- | --- | --- |
| [numpy-mnist](https://github.com/avidaldo/numpy-mnist) | PIA | Images as NumPy arrays, with Git, tests and continuous integration. Keep your solutions: they come back later in the year | Fork it in stage 1, and solve its exercises in stage 4 |
| [Regulations assistant](https://github.com/avidaldo/fp-regulations-assistant) | PIA | An assistant that helps a teacher answer students' questions about vocational-training regulations, citing the articles in force | 14 Dec, in stage 6, after notebook 9 of [Building with language models](pia/llm-apps/README.md#path). Its steps and their weeks: its [work plan](https://github.com/avidaldo/fp-regulations-assistant/blob/main/WORK_PLAN.md) |
| [Property valuation](https://github.com/avidaldo/idealista18-avm) | SAA | An estimate of the price of a home from real listings, and of how far each estimate can be trusted | 23 Nov, in stage 5, after notebook 4 of [Supervised learning](saa/supervised-learning/README.md#part-1--regression-end-to-end). Its steps and their weeks: its [work plan](https://github.com/avidaldo/idealista18-avm/blob/main/WORK_PLAN.md) |

The two larger projects are built by the whole group, one step at a time:

- **Each step has a week.** Each project lists its steps and their weeks in its work plan ([property valuation](https://github.com/avidaldo/idealista18-avm/blob/main/WORK_PLAN.md), [regulations assistant](https://github.com/avidaldo/fp-regulations-assistant/blob/main/WORK_PLAN.md)), where each step's instructions appear when it opens, with the check that shows it is done; the weekly forum post announces it. Ask your questions in the forum or in the weekly session.
- **Work in your fork, on a branch for each step.** If you want feedback, open a pull request from that branch with only that step's work, saying in its description which step it answers and what you are unsure of ([how](pia/setup/git_github.md#contributing-with-a-pull-request)). Translations, notes and other files of your own stay in your fork. A pull request is your submission: it is voluntary, it receives feedback and is never graded, though once accepted it counts as a contribution.
- **The teacher's solution comes with the next step**, with the good pull requests merged into it or instead of it. Bring it into your fork before you start the next step ([how](pia/setup/git_github.md#keeping-your-fork-up-to-date)).

The practical part of each exam works on these repositories.

## Exams and your grade

Each module is graded on its own, from in-person exams. February covers term 1: it is a compulsory rehearsal, and it can raise your grade, never lower it. May covers the whole year and gives your grade, and June is a second chance. Each exam has a quiz and a practical part on the projects. Accepted contributions can add up to 2 points to a module you have passed. Dates and rules: [How you are assessed](course/assessment.md).

## Improving the materials

If you find an error or something unclear, open an issue; if you can fix it, send a pull request. How, and how contributions count: [Improving the course materials](CONTRIBUTING.md).
