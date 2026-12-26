---
name: automation-builder
description: Plan and build a workflow automation in n8n, make.com, Zapier or as a Claude scheduled task. Use when someone wants to automate a task, design a trigger-and-actions flow, decide which automation platform to use, or get importable workflow JSON.
---

# Automation Builder

Turn a task someone describes into a working automation: check whether it is worth automating, pin down the trigger, actions and output, pick the right platform, then produce something they can import or set up in minutes.

Work through the steps in order. Ask one question at a time when information is missing. Do not guess tool names, field names or credentials.

## Step 1: Is it worth automating?

Do the math with the user before building anything:

1. **Repeats:** how often does it happen? Daily or weekly beats once a quarter.
2. **Time saved:** frequency × minutes per run = hours per month the user gets back.
3. **Build effort:** estimate the time and money to build and maintain the automation.
4. **Pays back:** compare 2 and 3. If a task saves 15 minutes a month but takes months and thousands to build, say plainly that it is not worth it and suggest a simpler fix (a template, a checklist, a one-off script).

## Step 2: The five build steps

Work through them together with the user, starting from the output. Write the answers down as a short spec before building anything.

1. **Output:** what exists or has changed when it is done? Example: the lead is in HubSpot and sales has been notified.
2. **Trigger:** what starts it, in which tool, and how?
   - Event / webhook: the tool pushes data the moment something happens (fastest, preferred).
   - Polling: the platform checks the tool every few minutes for new items.
   - Schedule: runs at fixed times (every morning at 8, every hour).
   - Manual: someone clicks run or sends a command.
3. **Actions:** which steps follow, in which tools, in what order? Example: post the lead in Slack #sales, then create the contact in HubSpot.
4. **Human in the loop, or fully automated?** Ask what a wrong decision would cost.
   - Cheap and easy to fix: fully automated.
   - Costs money, reputation or a customer: add an approval step before the risky action.
5. **Test with one real record** (see Step 5).

Spec format:

| Part | Answer |
|---|---|
| Output | |
| Trigger (tool + type) | |
| Actions (in order, with tools) | |
| Human in the loop | yes / no, and where |
| Platform | |

## Step 3: Pick the platform

First decide the kind of tool:

- **AI agent (Claude scheduled tasks):** common-sense tasks and messy input that need judgment (reading emails, judging tone, drafting replies). Described in plain English, runs in the cloud on a schedule. Every run uses the plan's usage; less predictable than a fixed flow.
- **Fixed workflow builder (n8n, Zapier, make.com):** every step is designed up front and runs the same way every time. Best for reliable, high-volume flows with clear rules.

If it is a workflow builder, pick one:

- **Zapier:** a couple of simple steps between two apps, live in minutes.
- **n8n:** custom flows with branching, conditional logic or many steps; self-hosting and GDPR control.
- **make.com:** only if the user's team already works in it. Otherwise prefer n8n for complex flows.

If the user already has a platform, use it unless it clearly cannot do the job. Say why in one sentence if you recommend a different one.

## Step 4: Build it

Deliver in the format the platform can take:

- **n8n:** importable workflow JSON (`nodes` and `connections`). The user pastes it straight onto the canvas or imports the file. If an n8n connector or MCP server is available, create the workflow there instead.
- **make.com:** a scenario blueprint JSON the user imports with **Import Blueprint** in the scenario editor.
- **Zapier:** a numbered step list (trigger app + event, each action app + event, field mappings), or build it through a Zapier connector if one is available.
- **Claude scheduled tasks:** the task prompt, the schedule, and the connectors it needs.

Build rules:

- Use exact node, module and field names from the platform's own documentation. If you are not sure a name exists, say so and point to where the user can check it.
- Never invent credential IDs, API keys or account details. Leave clear placeholders such as `YOUR_SLACK_CHANNEL`.
- For human in the loop in n8n, use the Slack node with the **Send and Wait for Response** operation and an approval response type. The workflow pauses until someone clicks Approve or Reject, and only the approved branch continues.
- Add basic error handling: a failure path or error workflow that sends a visible notification, so failures are never silent.

## Step 5: Test, then hand over

Tell the user to:

1. Connect and test every credential before running the full flow.
2. Run it once with one real record and check each step's output.
3. If anything fails, paste the exact error message back here so it can be fixed.

Finish with the spec table, the build artifact, and a one-line description of how to run it.
