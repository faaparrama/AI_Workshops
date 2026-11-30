# Build your tool from your milestones

Your four milestones already describe your tool: who it is for (M1), what it teaches (M2), how it talks (M3), and who it might leave out (M4). The prompts below turn those milestones into a working tool in an ordinary AI chat such as ChatGPT, Gemini or Claude. You do not need a code editor.

The milestones are the input, so the AI should not invent content. When the tool does something you did not plan, fix the milestone text first and then ask the AI to rebuild. It is fine to submit the first version the AI builds if it works, but you must test it with one person and fix one problem. I also encourage you to keep experimenting, because every request you make in the chat is evidence of how you revised your design.

## What your folder needs

**Required**

- [ ] `skill/SKILL.md`: your learner (M1), task (M2), how the tool talks and its guardrails (M3), and access, challenge and ethics rules (M4), with the changes from my feedback.
- [ ] `skill/knowledge.md`: the standard, the ideas in order, sources and off limits (M2).
- [ ] `docs/index.html`: the tool itself. It opens when you double-click it. If your tool is a chatbot or a Google Form, put its link in `docs/link.txt` instead.
- [ ] `README.md`: the name of your tool, who it is for, how to open it, and which AI helped you build it.
- [ ] Your chat history: every conversation with AI about the project, in order, in one Word, PDF or text file.
- [ ] No real student's name, no password or key, and no private information anywhere in the folder.

**Nice to have**

- [ ] `assets/`: your own pictures, icons or audio, with one line per file in `assets/CREDITS.md` and one line per link in `assets/links.md`.
- [ ] `skill/scenarios.md`: the fixed questions or scenes your tool uses, each with its answer and a one-line reason.

## Required prompts

Do them in order. Paste one prompt, read what comes back, decide, and then move on. Save every chat as you go.

### 1 · Turn your milestones into the two files

Open a new chat. Paste the prompt, then paste your M1, M2, M3 and M4 below it, and then the feedback you received.

```
Below are my four milestones for a teaching tool, followed by the
feedback I received. Sort my own words into two files. Do not invent
anything.

SKILL.md
1 LEARNER (M1): who · what they can do and cannot do yet · the
  belief they arrive with · what I will see when they hold it
2 TASK (M2): one turn, in order · word limit · when it is done
3 HOW YOU TALK (M3): every "If the learner..., say..." line
4 GUARDRAILS (M3)
5 ACCESS, CHALLENGE AND ETHICS (M4): the access rule, the challenge
  rule, and the ethics rules

knowledge.md (M2): the standard, quoted with its source · the ideas
in order · sources · off limits

Rules:
- Quote or lightly trim my words. Never add content I did not write.
- Where something is missing, write [MISSING: what is needed].
- List each change my feedback asks for, and show where it goes.
  Do not make the change until I say yes.
- Then ask me up to five questions about gaps, most important first.
  Do not answer them for me.
```

Answer the questions yourself. Copy the two files into `skill/SKILL.md` and `skill/knowledge.md`, and save them.

### 2 · Plan the tool and answer its questions

Open a new chat. Upload `SKILL.md` and `knowledge.md` (and `scenarios.md` if you have one).

```
These files describe a teaching tool I designed. Plan it as one web
page, index.html. Do not build yet.

Tell me in a short outline:
- what the learner sees first
- what one turn looks like, using only my files
- what happens after a right answer and after a wrong answer
  (from HOW YOU TALK)
- where the access option and the challenge option appear (from M4)
- when it ends
- an "About this tool" section at the bottom: who it is for, what it
  teaches, "Built with AI: [model]", and my name or "withheld"

Before you build, ask me up to three questions about anything my
files leave unclear. Wait for my answers.
```

Answer each question and say why. "Keep all four buttons active, because I want the learner to think again instead of guessing" is a decision. "Sure" is not.

### 3 · Build it

```
Build index.html from the plan we agreed.
- One file with HTML, CSS and JavaScript. It must work when I
  double-click it, with no internet sign-in.
- No API keys and no calls to any AI service.
- Use only content from my files. Do not add questions, pictures or
  links of your own.
- Include the access option and the challenge option from my M4.
- Readable on a phone, with large text and good contrast.
- Give me index.html as a file to download.
When I ask for a change later, also tell me which line of SKILL.md
to update so the file matches the tool.
```

Save the file as `index.html` in your `docs` folder. Double-click it to check that it opens in your browser.

### 4 · Test with one person and fix one problem

Ask a classmate or another adult to use the tool as your learner would. Use your M3 Part 5 persona test as the script. Watch for three moves:

1. the wrong answer your misconception predicts
2. the access or challenge option
3. "Just tell me the answer," or quitting halfway

Then go back to the chat from step 3:

```
I tested the tool with one person. Here is what happened: [what they
did and what the tool did, in my words].
Fix only this: [one problem].
Show me the change before you make it. Change nothing else.
Tell me which line of SKILL.md to update, and give me the new
index.html as a file to download.
```

Replace the old `index.html` in `docs` with the new one, and update `SKILL.md`.

### 5 · Write the README

```
Write a short README.md for my project folder, using only what is in
this chat: the name of the tool, who it is for, what it teaches, how
to open it (double-click docs/index.html), which AI helped build it,
and the problem I fixed after testing.
```

Save it as `README.md` in the main folder, next to `skill` and `docs`.

### 6 · Save your chats

Copy each chat about the project into one Word, PDF or text file, in order. Delete any real student's name or private information before you save it. Put the file in your folder.

## Nice-to-have prompts

Use these after step 3, in the same chat, one at a time. Begin each with "Change only this:" and end with "Tell me which line of SKILL.md to update." One change per prompt keeps you in charge of the design.

**Interactivity**

- Show the questions in a new order each time the learner clicks Try again.
- After a wrong answer, give one hint and let the learner try the same question again.
- Show a progress bar: "Question 3 of 8."
- At the end, name the one idea the learner should review, based on their mistakes.

**Design**

- Use these two colors: [your colors]. Keep the contrast strong enough to read.
- Put the title and one sentence about what the learner will do on a welcome screen, with a Start button.
- Make every button large enough to tap with a thumb on a phone.

**Access and challenge**

- Add a "Read aloud" button that uses the browser's own voice.
- Add a button that makes the text larger.
- Make every step work with the keyboard only, with a visible focus outline.
- Let a learner who already knows this skip ahead to harder questions, with no extra repeats.

**Your pictures and questions**

- Use the pictures I uploaded from `assets/`. Take each picture's alt text from `CREDITS.md`, and copy the pictures into `docs/assets/`.
- Use only the questions in `scenarios.md`, in that order. Do not write new ones.

**Check before you submit**

```
Check index.html and list each problem. Do not fix anything yet.
- Is the language plain enough for my learner?
- Do the access and challenge options work on every question?
- Does every picture have alt text, and does it work with a keyboard?
- Does anything rely on color alone?
- Does the page say it was built with AI?
- Is there any name, personal data, key or password?
```

Then fix the problems one at a time.

**Share a link (optional)**

You do not need a public link. If you want one, ask the AI: "How can I publish index.html as a free web page without a key or a sign-in for my learners?" Put the link in `docs/link.txt`.

## Submit in Canvas

1. Open `docs/index.html` one last time to check that it works.
2. Zip the whole folder.
3. Upload the zip with your reflection, your video link and your tool's link, if you have one.
