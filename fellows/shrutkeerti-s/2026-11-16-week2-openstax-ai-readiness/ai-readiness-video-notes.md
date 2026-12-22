# AI Readiness — video walkthrough and notes

*Video and email shared by Prof. Brown on Nov 17, 2026 ("Medhavy 2.5 – Next Steps"). Watched Nov 18, 2026; mapping and questions done Nov 20, 2026; notes posted Dec 15, 2026.*

- **Video:** [Northeastern AI Readiness framework (Panopto)](https://northeastern.hosted.panopto.com/Panopto/Pages/Viewer.aspx?id=5fe0f315-e07c-4068-8ea5-b4fe013ed136) 
- **Why it matters for Medhavy:** Prof. Brown wants to add an **AI Readiness auditor** to the Medhavy MCP. Northeastern has started requiring AI readiness for some courses and is likely to require it for all courses within about a year.

## 1. What the video covers

Northeastern's AI readiness framework, developed so graduates leave with the AI skills the workforce now expects. The aim is for students to use AI as a thought partner, not as a replacement for their own thinking.

### Four dimensions of "AI-ready"

| # | Dimension | What it means |
| --- | --- | --- |
| 1 | Understanding AI and data | How AI works, the role of data, how bias affects outputs |
| 2 | Critical thinking and judgment | Checking AI output for accuracy, bias and relevance |
| 3 | Ethical and responsible use | Fairness, transparency, accountability, privacy |
| 4 | Human creativity and innovation | Humans stay at the center of the work |

### Five minimum standards for course certification

1. The syllabus has an explicit AI policy (how the instructor used AI and how students may use it).
2. At least one module learning objective addresses an AI readiness dimension.
3. At least one designated activity requires students to engage with AI intentionally.
4. That activity includes a reflection, evaluation or critique step.
5. The assessment rubric grades the quality of the student's engagement with AI (the process), not only the final output.

### Two competency levels

| Level | Focus | Suited to |
| --- | --- | --- |
| AI literacy | Understanding how AI works and critically evaluating AI-generated content | Most graduate courses |
| AI fluency | Hands-on use of AI tools for domain-specific tasks | Capstones and studio courses |

Neither level ranks above the other; the right one depends on the course and its learning objectives.

### Who supports faculty

Learning Experience Designers (LXDs) from Edge work with faculty one-on-one to take courses through certification.

## 2. Prof. Brown's auditor idea (from the email)

**Input:** a Canvas course export (`.imscc`) or a folder of course materials.

**Six checks:**
1. Are the rules on AI use clear?
2. Do students attempt the work themselves before turning to AI?
3. Do they use AI hands-on in the subject's real work?
4. Do they check what the AI produces?
5. Is that process recorded and graded?
6. Is there assessment that AI can't fake?

**Output:** suggestions drafted from the course's own material (end-of-module exercises, Frictional logs, "Conducting AI" activities, assessments that test real learning), written for two audiences:
- the **course team**, who mark each suggestion yes / change / no and add comments
- a **coding agent** (e.g. Claude Code), which gets a precise brief per accepted suggestion; for Canvas, the tool also builds a new course export to import

Works for any institution; Northeastern's Edge standards are an optional extra check. Nothing in a course changes until the course team decides.

## 3. How the auditor's checks map to the Edge standards

| Prof. Brown's check | Edge standard |
| --- | --- |
| Are the rules on AI use clear? | #1 Syllabus AI policy |
| Do they use AI hands-on in real work? | #3 Designated AI activity |
| Do they check what the AI produces? | #4 Reflection / critique step |
| Is that process recorded and graded? | #5 Rubric grades the process |
| Do students attempt the work first? | Not in Edge (his addition) |
| Is there assessment AI can't fake? | Not in Edge (his addition) |
| — | #2 Learning objective addresses an AI dimension (Edge only) |

**Takeaway:** the six checks form a general core that works anywhere; the Edge check adds standard #2 and the exact certification wording for Northeastern.

## 4. Example: one course through the auditor

"Intro to Marketing" — readings, two marketing plans, a final exam; the syllabus says nothing about AI.

1. **Audit:** fails all five Edge standards (no AI policy, no AI objective, no AI activity, no reflection, rubric grades only the final plan).
2. **Suggestions:** add a syllabus AI policy; add a Module 3 objective on evaluating AI-generated marketing ideas; add an activity where students ask an AI for a customer profile; add a one-paragraph critique of that profile; add a rubric row grading the critique.
3. **Review:** the professor marks each yes / change / no.
4. **Apply:** a coding agent applies the accepted changes and builds an updated Canvas export.

## 5. Questions I have

1. Will the auditor be a set of tools inside the Medhavy MCP server, or a separate command-line tool that Medhavy calls?
2. Should it detect whether a course is aiming for literacy or fluency and tailor suggestions to that level?
3. Should the Edge check give a pass/fail per standard, like a certification checklist?
4. Is the tool meant to support Edge's LXDs, or to let instructors run it on their own?
5. How should it parse an `.imscc` export (syllabus, modules, assignments, rubrics)? Are there sample exports we can test with?
6. Which LLM will draft the suggestions, and how will we check they are accurate and grounded in the course's own material?
7. What exactly do "Frictional logs" and "Conducting AI" activities look like as course suggestions?
8. How is "assessment AI can't fake" judged automatically — what signals would the tool look for?
