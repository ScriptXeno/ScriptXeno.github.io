---
title: "3 n8n Workflows Every Small Business Should Automate (With JSON Exports and Error Handling)"
seo_title: "3 n8n Workflows for Small Business, With JSON Exports (2027)"
description: "Three n8n workflows for small business with importable JSON: Telegram-approved enquiry replies, invoice reminders that never repeat, WhatsApp appointment reminders."
author: sohel
guest: true
date: 2027-01-05 09:00:00 +0530
categories: [Self-Hosting, automation]
tags: [n8n, workflow automation, small business automation, n8n templates, google sheets, gmail, telegram bot, whatsapp cloud api, error handling, automation tools]
hub: self-hosted-automation
image:
  path: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-05-n8n-workflows-small-business-images@main/2027-01-05-n8n-workflows-small-business.webp
  path_sm: https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-05-n8n-workflows-small-business-images@main/thumb-800w.webp
  alt: "Three carbonless order slips, pink, yellow and white, labelled Appointment, Invoice and Enquiry, with each workflow's schedule typed in"
  lqip: data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==
---
Most small businesses don't lose customers because their product is bad. They lose them in the gaps: an enquiry that sits unanswered for two days, an invoice nobody chased, an appointment the client simply forgot. None of these need a bigger team. They need three small, boring, reliable workflows that run every day whether you remember them or not.

> *Guest post by Sohel Ahmed, who builds n8n automations for small businesses in Bangladesh. ScriptXeno reviewed the three workflows node by node against n8n's and Meta's documentation, fixed four bugs in the exports (listed at the end) and edited for house style.*

I build n8n automations for small businesses, and these are the first three I reach for: an enquiry reply assistant that drafts but never sends, an invoice reminder system that escalates politely, and an appointment reminder and follow-up flow on WhatsApp. Each one is pasted in full below as JSON, and each is also available as an importable file. Paste it into a new workflow canvas or import the file, replace the placeholders, connect your own credentials, test with your own email address or phone first, and only then switch it on.

This article skips installation on purpose. If you don't have n8n running yet, start with ScriptXeno's [self-hosting guide](/posts/how-to-self-host-n8n-installation-guide/) and come back for the workflows.

## Key takeaways

- One rule runs through all three: **automation prepares, a human approves anything customer-facing that could embarrass you.**
- The enquiry workflow drafts replies with an AI agent but never emails a customer. You approve on Telegram and send the reply yourself.
- The invoice workflow sends at exactly four stages (3 days before due, on the due date, 3 and 7 days overdue) and writes the stage back to the sheet, so a re-run never sends the same reminder twice.
- The appointment workflow validates the booking in its first node, then sleeps until 24 hours before the appointment and again until 2 hours after it.
- WhatsApp only delivers free-form text inside Meta's 24-hour customer service window. For most reminders you need an approved template message.

## Workflow 1: Enquiry replies with a human approval gate

### The problem

A new enquiry lands in your inbox while you are with a client, driving or asleep. By the time you reply, the customer has already asked two competitors. The obvious fix, auto-replying to everything with AI, is also the dangerous one: one confident, wrong answer about price or availability can cost more than a slow reply.

So this workflow splits the job in two. The machine does the fast part (notice the email, draft a reply), and you do the judgement part (approve, edit, send).

### How it works, node by node

![n8n canvas: Gmail Trigger, Telegram message, Wait, If, AI Agent with an OpenAI chat model, then a Telegram message and a Google Sheets row](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-05-n8n-workflows-small-business-images@main/canvas-1-enquiry-reply.webp){: width="555" height="205" }
_The enquiry workflow on Sohel's canvas. The red triangles mark nodes waiting for your own credentials._

1. **Gmail Trigger** polls the inbox every minute for new mail. Polling is unfashionable but dependable: there is no webhook to expose and nothing to renew.
2. **Telegram (send message)** immediately pings you with the sender, subject and a preview, plus **Yes** and **No** buttons asking "Should I draft a reply?" You see every enquiry within a minute, even away from your desk.
3. **Wait** pauses the execution until one of those buttons calls its resume URL. This is the approval gate: the workflow cannot continue until you answer.
4. **If** checks the answer. "No" ends the execution quietly, so newsletters and spam cost you one tap. "Yes" continues.
5. **AI Agent** (with an OpenAI chat model attached) writes a short, professional draft from the subject, sender and preview. Its system prompt forbids inventing prices, dates, availability or promises: anything it doesn't know becomes a polite "let me confirm and get back to you." Replace the `Your Name / Your Title / Your Company` signature in the prompt with your own.
6. **Telegram (send message)** sends the draft back to you, and **Google Sheets (append or update row)** saves the sender, Gmail message ID and draft text. You copy, edit if needed, and send the reply yourself from your normal mailbox, so the customer always receives a human-sent email from your real address.

The Yes and No buttons are plain links to the execution's resume URL, so your n8n instance has to be reachable over HTTPS from your phone. On a laptop-only install the buttons will open a page your phone can't reach. Recent n8n versions add a `signature` query parameter to resume URLs, so the button expression appends `answer=` with `&` when the URL already has a query string and `?` when it doesn't.

### Error handling

Three failure modes matter here. First, **duplicate drafts**: the sheet row is keyed by the Gmail message ID with the "Append or Update" operation, so a retry or re-run updates the same row instead of adding a second one. Second, **the model misbehaving**: because the draft only ever reaches you on Telegram, a bad draft is an annoyance, not an incident. Tighten the system prompt rather than adding filters. Third, **an unanswered prompt**: a Wait node set to resume on a webhook call waits indefinitely unless you limit it. Turn on **Limit Wait Time** in the Wait node (24 hours works well). When the limit passes, the execution resumes without an answer, the If node takes the "No" branch, and nothing is drafted. The enquiry is still in your inbox, where you can answer it by hand.

**Import note:** download [01-enquiry-reply-assistant.json](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-05-n8n-workflows-small-business-images@main/01-enquiry-reply-assistant.json). Replace `YOUR_TELEGRAM_CHAT_ID` in both Telegram nodes and `YOUR_SHEET_ID` in the Sheets node, connect Gmail, Telegram, OpenAI and Google Sheets credentials, then send yourself a test email before activating. The sheet needs the columns `si, id, email, body`.

### Workflow JSON (copy and paste)

The full JSON is below, the same as the file above. Copy it and paste it into a new n8n workflow canvas. It holds placeholders only: no credentials or API keys.

{% raw %}
```json
{
  "connections": {
    "AI Agent": {
      "main": [
        [
          {
            "index": 0,
            "node": "Send a text message1",
            "type": "main"
          },
          {
            "index": 0,
            "node": "Update row in sheet",
            "type": "main"
          }
        ]
      ]
    },
    "Gmail Trigger": {
      "main": [
        [
          {
            "index": 0,
            "node": "Send a text message",
            "type": "main"
          }
        ]
      ]
    },
    "If": {
      "main": [
        [
          {
            "index": 0,
            "node": "AI Agent",
            "type": "main"
          }
        ]
      ]
    },
    "OpenAI Chat Model": {
      "ai_languageModel": [
        [
          {
            "index": 0,
            "node": "AI Agent",
            "type": "ai_languageModel"
          }
        ]
      ]
    },
    "Send a text message": {
      "main": [
        [
          {
            "index": 0,
            "node": "Wait",
            "type": "main"
          }
        ]
      ]
    },
    "Send a text message1": {
      "main": [
        []
      ]
    },
    "Wait": {
      "main": [
        [
          {
            "index": 0,
            "node": "If",
            "type": "main"
          }
        ]
      ]
    }
  },
  "nodes": [
    {
      "id": "578e72b4-455b-43f1-bb00-b34a21d418f2",
      "name": "Gmail Trigger",
      "parameters": {
        "filters": {},
        "pollTimes": {
          "item": [
            {
              "mode": "everyMinute"
            }
          ]
        }
      },
      "position": [
        -624,
        -496
      ],
      "type": "n8n-nodes-base.gmailTrigger",
      "typeVersion": 1.4
    },
    {
      "id": "78e6ea02-464a-42f6-a0e2-6d82c2ee708d",
      "name": "Send a text message",
      "parameters": {
        "additionalFields": {},
        "chatId": "YOUR_TELEGRAM_CHAT_ID",
        "inlineKeyboard": {
          "rows": [
            {
              "row": {
                "buttons": [
                  {
                    "additionalFields": {
                      "url": "={{ $execution.resumeUrl + ($execution.resumeUrl.includes('?') ? '&' : '?') + 'answer=post' }}"
                    },
                    "text": "Yes"
                  },
                  {
                    "additionalFields": {
                      "url": "={{ $execution.resumeUrl + ($execution.resumeUrl.includes('?') ? '&' : '?') + 'answer=nopost' }}"
                    },
                    "text": "No"
                  }
                ]
              }
            }
          ]
        },
        "replyMarkup": "inlineKeyboard",
        "text": "=You have received an important email\nFrom: {{ $json.From }}\nSubject: {{ $json.Subject }}\nPreview: {{ $json.snippet }}\n\nShould I draft a reply?"
      },
      "position": [
        -432,
        -496
      ],
      "type": "n8n-nodes-base.telegram",
      "typeVersion": 1.2
    },
    {
      "id": "0136c92b-b068-4c84-acea-39b142584ee9",
      "name": "Wait",
      "parameters": {
        "options": {},
        "resume": "webhook"
      },
      "position": [
        -272,
        -496
      ],
      "type": "n8n-nodes-base.wait",
      "typeVersion": 1.1
    },
    {
      "id": "64da9ce1-b5e6-452f-a54b-17bb0075662a",
      "name": "If",
      "parameters": {
        "conditions": {
          "combinator": "and",
          "conditions": [
            {
              "id": "3964b427-326b-4039-a078-4017fb85b776",
              "leftValue": "={{ $json.query.answer }}",
              "operator": {
                "operation": "equals",
                "type": "string"
              },
              "rightValue": "post"
            }
          ],
          "options": {
            "caseSensitive": true,
            "leftValue": "",
            "typeValidation": "strict",
            "version": 4
          }
        },
        "options": {}
      },
      "position": [
        -112,
        -512
      ],
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.4
    },
    {
      "id": "ddcd054b-9759-4658-be24-78170a10ccea",
      "name": "AI Agent",
      "parameters": {
        "options": {
          "systemMessage": "You are an email assistant inside an n8n automation. Draft a short, clear, professional reply to the email. Never invent prices, dates, availability or promises. If the reply needs a fact you do not have, write that you will confirm and get back to them. Output only the reply text."
        },
        "promptType": "define",
        "text": "=Here is a new email\n\nSubject:{{ $('Gmail Trigger').item.json.Subject }}\nFrom:{{ $('Gmail Trigger').item.json.From }}\nBody:{{ $('Gmail Trigger').item.json.snippet }}\n\n\n\n\n\nwrite a reply.\n\nReplier Name will be :\n\nYour Name\nYour Title\nYour Company\n"
      },
      "position": [
        64,
        -528
      ],
      "type": "@n8n/n8n-nodes-langchain.agent",
      "typeVersion": 3.1
    },
    {
      "id": "b39ab42e-c1ef-4ebd-b740-4d085fe04256",
      "name": "Send a text message1",
      "parameters": {
        "additionalFields": {},
        "chatId": "YOUR_TELEGRAM_CHAT_ID",
        "text": "=Here is the AI-drafted reply:\n{{ $json.output }}\n\nIt has been saved to your Google Sheet for review. Nothing is sent to the sender automatically."
      },
      "position": [
        400,
        -608
      ],
      "type": "n8n-nodes-base.telegram",
      "typeVersion": 1.2
    },
    {
      "id": "6aa16e0f-9298-4712-9aa2-f7b091928676",
      "name": "Update row in sheet",
      "parameters": {
        "columns": {
          "attemptToConvertTypes": false,
          "convertFieldsToString": false,
          "mappingMode": "defineBelow",
          "matchingColumns": [
            "id"
          ],
          "schema": [
            {
              "canBeUsedToMatch": true,
              "defaultMatch": false,
              "display": true,
              "displayName": "si",
              "id": "si",
              "required": false,
              "type": "string"
            },
            {
              "canBeUsedToMatch": true,
              "defaultMatch": true,
              "display": true,
              "displayName": "id",
              "id": "id",
              "removed": false,
              "required": false,
              "type": "string"
            },
            {
              "canBeUsedToMatch": true,
              "defaultMatch": false,
              "display": true,
              "displayName": "email",
              "id": "email",
              "required": false,
              "type": "string"
            },
            {
              "canBeUsedToMatch": true,
              "defaultMatch": false,
              "display": true,
              "displayName": "body",
              "id": "body",
              "required": false,
              "type": "string"
            },
            {
              "canBeUsedToMatch": true,
              "defaultMatch": false,
              "display": true,
              "displayName": "row_number",
              "id": "row_number",
              "readOnly": true,
              "removed": true,
              "required": false,
              "type": "number"
            }
          ],
          "value": {
            "body": "={{ $json.output }}",
            "email": "={{ $('Gmail Trigger').item.json.From }}",
            "id": "={{ $('Gmail Trigger').item.json.id }}",
            "si": "1"
          }
        },
        "documentId": {
          "__rl": true,
          "mode": "id",
          "value": "YOUR_SHEET_ID"
        },
        "operation": "appendOrUpdate",
        "options": {},
        "sheetName": {
          "__rl": true,
          "mode": "list",
          "value": "gid=0"
        }
      },
      "position": [
        416,
        -400
      ],
      "type": "n8n-nodes-base.googleSheets",
      "typeVersion": 4.7
    },
    {
      "id": "f44c6070-189b-49ac-a482-e2bad29a2e84",
      "name": "OpenAI Chat Model",
      "parameters": {
        "builtInTools": {},
        "model": {
          "__rl": true,
          "mode": "list",
          "value": "gpt-5-mini"
        },
        "options": {}
      },
      "position": [
        64,
        -304
      ],
      "type": "@n8n/n8n-nodes-langchain.lmChatOpenAi",
      "typeVersion": 1.3
    },
    {
      "id": "template-setup-notes-setup-guide",
      "name": "Setup Guide",
      "parameters": {
        "color": 4,
        "content": "## AI Email Reply Assistant: Setup Guide\n\nWhen a new email arrives, this workflow asks you on Telegram whether to draft a reply. If you tap **Yes**, an AI agent writes a short, professional draft, sends it back to you on Telegram, and saves it to a Google Sheet for your review. **Nothing is ever sent to the email sender automatically**: you stay in control.\n\n### Before you activate, replace these placeholders\n1. **YOUR_TELEGRAM_CHAT_ID**: your Telegram chat ID (message @userinfobot to find it), in both Telegram nodes.\n2. **YOUR_SHEET_ID**: your Google Sheet ID. The sheet needs columns: si, id, email, body.\n3. **Your Name / Your Title / Your Company**: the signature in the AI Agent prompt.\n\n### Credentials to connect\n- Gmail (trigger): the inbox to watch\n- Telegram bot token: create a bot with @BotFather\n- OpenAI API key on `OpenAI Chat Model`\n- Google Sheets credential on `Update row in sheet`\n\n### Notes\n- Edit the AI Agent system prompt to match your tone and the kinds of email you want help with.",
        "height": 560,
        "width": 460
      },
      "position": [
        -1180,
        -640
      ],
      "type": "n8n-nodes-base.stickyNote",
      "typeVersion": 1
    }
  ],
  "pinData": {},
  "name": "Enquiry Reply Assistant with Telegram Approval",
  "active": false
}
```
{% endraw %}

## Workflow 2: Invoice reminders that escalate politely

### The problem

Chasing invoices is awkward, so owners postpone it, so cash arrives late. A reminder system removes the awkwardness, because the system isn't embarrassed. But it has to be predictable: clients should never receive two reminders for the same stage, a paid invoice must never be chased, and the tone should firm up gradually instead of starting with a threat.

### How it works, node by node

![n8n canvas: Schedule Trigger, Config, Read Invoices, Code classify, Should Send?, Gmail send, then a Google Sheets log node](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-05-n8n-workflows-small-business-images@main/canvas-2-invoice-reminders.webp){: width="805" height="155" }
_The invoice workflow on Sohel's canvas. The published export adds a seventh node, Mark Stage Sent, after the Gmail node (see below)._

1. **Schedule Trigger** runs once a day at 09:00 in the workflow's timezone. Daily is the right grain: reminders are date-based, and one run a day keeps the logic and the audit trail simple.
2. **Config: Edit These Values** holds your sheet ID and business name in one place. Every other node reads them from here, so you edit them once.
3. **Read Invoices** pulls the Invoices tab from Google Sheets. The columns are `invoice_id, client_name, client_email, amount, currency, due_date, status, payment_link, last_stage`. A spreadsheet is deliberately unglamorous: the owner can see and fix every row without opening n8n.
4. **Code: Classify** is the brain. It skips paid, cancelled and void invoices, flags rows with a missing email or an unreadable due date instead of crashing on them, and computes the days until due. Exactly four stages can send: three days before due, on the due date, three days overdue and seven days overdue. If `last_stage` already equals today's stage, the row is skipped.
5. **Should Send?** is a plain If gate on the classifier's decision, so the sending branch only ever sees rows that passed every rule.
6. **Gmail: Send Email** sends a short message in the tone the classifier chose: friendly before the due date, firm but polite after it. Every reminder carries the amount, due date and payment link, and the line every reminder needs: "If you have already paid, please ignore this message."
7. **Mark Stage Sent** writes the stage back into the invoice's `last_stage` cell. This is what makes the duplicate guard in step 4 work: without it, re-running the workflow on the same day would email every client a second time.
8. **Log Sent Reminder** appends the invoice ID, stage, timestamp and recipient to a Reminder Log tab. When a client says "I never got a reminder," you have a record instead of an argument.

Keep `due_date` as plain `YYYY-MM-DD` text in the sheet. The classifier compares it with `$today`, which is midnight in the workflow's timezone, so set **Settings > Timezone** on the workflow to your business's timezone. That matters more than it looks: plain JavaScript reads a date-only string as midnight UTC, which puts every due date a day early for anyone west of Greenwich.

### Error handling

The Sheets and Gmail nodes retry up to three times with a wait between attempts, because transient API errors are normal and a missed reminder day can't be recovered later. The log append is set to continue on error: if logging fails after the email went out, the execution shouldn't report total failure and tempt you to re-run it. Re-running is safe anyway, thanks to `last_stage`, but the log is evidence, not a gate. The classifier never throws on a bad row; it marks it `should_send: false` with a `skip_reason`, so one malformed invoice can't block reminders for everyone else. Finally, test the whole flow against your own email with a fake invoice due today before a single real client is in the sheet.

**Import note:** download [02-invoice-reminders.json](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-05-n8n-workflows-small-business-images@main/02-invoice-reminders.json). Replace `YOUR_SHEET_ID` and `YOUR_COMPANY` in the Config node, connect Google Sheets and Gmail credentials, create the Invoices tab with the columns above and a Reminder Log tab with `id, stage, sent_at, email`, and set the workflow timezone.

### Workflow JSON (copy and paste)

{% raw %}
```json
{
  "name": "Invoice Reminder Automation",
  "nodes": [
    {
      "parameters": {
        "rule": {
          "interval": [
            {
              "field": "days",
              "triggerAtHour": 9,
              "triggerAtMinute": 0,
              "daysInterval": 1
            }
          ]
        }
      },
      "id": "bbffa7af-23ad-4de7-a0c8-fa83ee29ebda",
      "name": "Schedule Trigger",
      "type": "n8n-nodes-base.scheduleTrigger",
      "typeVersion": 1.2,
      "position": [
        0,
        300
      ]
    },
    {
      "parameters": {
        "assignments": {
          "assignments": [
            {
              "id": "sheetId",
              "name": "sheetId",
              "type": "string",
              "value": "YOUR_SHEET_ID"
            },
            {
              "id": "businessName",
              "name": "businessName",
              "type": "string",
              "value": "YOUR_COMPANY"
            }
          ]
        },
        "includeOtherFields": false,
        "mode": "manual",
        "options": {}
      },
      "id": "5da434cf-26df-4347-b934-bbfddde79452",
      "name": "Config - Edit These Values",
      "type": "n8n-nodes-base.set",
      "typeVersion": 3.4,
      "position": [
        220,
        300
      ]
    },
    {
      "parameters": {
        "documentId": {
          "__rl": true,
          "mode": "id",
          "value": "={{ $('Config - Edit These Values').item.json.sheetId }}"
        },
        "operation": "read",
        "options": {},
        "resource": "sheet",
        "sheetName": {
          "__rl": true,
          "mode": "name",
          "value": "Invoices"
        }
      },
      "id": "1d735769-ee7e-496c-b7ef-a8a12798d2dc",
      "name": "Read Invoices",
      "type": "n8n-nodes-base.googleSheets",
      "typeVersion": 4.2,
      "position": [
        440,
        300
      ],
      "alwaysOutputData": true,
      "onError": "continueRegularOutput",
      "retryOnFail": true,
      "maxTries": 3,
      "waitBetweenTries": 5000
    },
    {
      "parameters": {
        "jsCode": "// Classify each invoice and decide whether a reminder is due today.\n// Columns: invoice_id, client_name, client_email, amount, currency,\n// due_date (YYYY-MM-DD), status, payment_link, last_stage\n// $today is midnight in the workflow timezone (Settings > Timezone).\nconst business = $('Config - Edit These Values').first().json.businessName;\nconst out = [];\nfor (const item of $input.all()) {\n  const r = item.json;\n  const status = String(r.status || '').toLowerCase();\n  if (['paid', 'cancelled', 'void'].includes(status)) continue;\n  const due = DateTime.fromISO(String(r.due_date || ''), { zone: $today.zoneName });\n  if (!r.client_email || !due.isValid) {\n    out.push({ json: { ...r, should_send: 'false', skip_reason: 'missing email or invalid due_date' } });\n    continue;\n  }\n  const days = Math.round(due.startOf('day').diff($today, 'days').days);\n  const stages = { 3: 'due_in_3_days', 0: 'due_today', '-3': 'overdue_3_days', '-7': 'overdue_7_days' };\n  const stage = stages[days];\n  if (!stage) continue;\n  if (r.last_stage === stage) continue; // never send the same stage twice\n  const tone = days >= 0 ? 'friendly' : 'firm but polite';\n  out.push({ json: { ...r, days_until_due: days, stage, tone, should_send: 'true',\n    subject: `Invoice ${r.invoice_id} ${days >= 0 ? 'is due' : 'was due'} ${r.due_date}`,\n    message: `Hello ${r.client_name},\\n\\nThis is a ${tone} reminder about invoice ${r.invoice_id} for ${r.amount} ${r.currency}, due on ${r.due_date}.\\n\\nYou can pay here: ${r.payment_link || 'YOUR_PAYMENT_LINK'}\\n\\nIf you have already paid, please ignore this message and thank you.\\n\\nBest regards,\\n${business}` } });\n}\nreturn out;"
      },
      "id": "60877ab4-de71-41e1-9ec5-733e0d5440be",
      "name": "Code - Classify",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [
        660,
        300
      ]
    },
    {
      "parameters": {
        "conditions": {
          "combinator": "and",
          "conditions": [
            {
              "id": "3e376dc5-a788-4054-ad4d-ad5c15ae53fa",
              "leftValue": "={{ $json.should_send }}",
              "operator": {
                "operation": "equals",
                "type": "string"
              },
              "rightValue": "true"
            }
          ],
          "options": {
            "caseSensitive": true,
            "leftValue": "",
            "typeValidation": "strict",
            "version": 4
          }
        },
        "options": {}
      },
      "id": "8ea48913-5a27-4b0d-a82f-9049207da7e7",
      "name": "Should Send?",
      "type": "n8n-nodes-base.if",
      "typeVersion": 2.4,
      "position": [
        880,
        300
      ]
    },
    {
      "parameters": {
        "emailType": "text",
        "message": "={{ $json.message }}",
        "operation": "send",
        "options": {},
        "resource": "message",
        "sendTo": "={{ $json.client_email }}",
        "subject": "={{ $json.subject }}"
      },
      "id": "871571ee-a052-4d35-93e6-52b03c66feb2",
      "name": "Gmail - Send Email",
      "type": "n8n-nodes-base.gmail",
      "typeVersion": 2.1,
      "position": [
        1100,
        200
      ],
      "retryOnFail": true,
      "maxTries": 3,
      "waitBetweenTries": 10000
    },
    {
      "parameters": {
        "columns": {
          "mappingMode": "defineBelow",
          "value": {
            "id": "={{ $('Code - Classify').item.json.invoice_id }}",
            "stage": "={{ $('Code - Classify').item.json.stage }}",
            "sent_at": "={{ $now.toISO() }}",
            "email": "={{ $('Code - Classify').item.json.client_email }}"
          }
        },
        "documentId": {
          "__rl": true,
          "mode": "id",
          "value": "={{ $('Config - Edit These Values').first().json.sheetId }}"
        },
        "operation": "append",
        "options": {},
        "sheetName": {
          "__rl": true,
          "mode": "name",
          "value": "Reminder Log"
        }
      },
      "id": "5c3794e7-e903-4af0-99d2-ec3515100d2a",
      "name": "Log Sent Reminder",
      "type": "n8n-nodes-base.googleSheets",
      "typeVersion": 4.7,
      "position": [
        1320,
        200
      ],
      "onError": "continueRegularOutput",
      "retryOnFail": true,
      "maxTries": 3,
      "waitBetweenTries": 5000
    },
    {
      "parameters": {
        "columns": {
          "mappingMode": "defineBelow",
          "matchingColumns": [
            "invoice_id"
          ],
          "schema": [
            {
              "id": "invoice_id",
              "displayName": "invoice_id",
              "required": false,
              "defaultMatch": false,
              "display": true,
              "type": "string",
              "canBeUsedToMatch": true
            },
            {
              "id": "last_stage",
              "displayName": "last_stage",
              "required": false,
              "defaultMatch": false,
              "display": true,
              "type": "string",
              "canBeUsedToMatch": true
            }
          ],
          "value": {
            "invoice_id": "={{ $('Code - Classify').item.json.invoice_id }}",
            "last_stage": "={{ $('Code - Classify').item.json.stage }}"
          }
        },
        "documentId": {
          "__rl": true,
          "mode": "id",
          "value": "={{ $('Config - Edit These Values').first().json.sheetId }}"
        },
        "operation": "update",
        "options": {},
        "sheetName": {
          "__rl": true,
          "mode": "name",
          "value": "Invoices"
        }
      },
      "id": "7f0c2a51-3b8e-4c1d-9a6f-2e5d8b4c1a07",
      "name": "Mark Stage Sent",
      "type": "n8n-nodes-base.googleSheets",
      "typeVersion": 4.7,
      "position": [
        1320,
        400
      ],
      "retryOnFail": true,
      "maxTries": 3,
      "waitBetweenTries": 5000
    },
    {
      "parameters": {
        "content": "## Setup\n1. Replace YOUR_SHEET_ID and YOUR_COMPANY in the Config node, and set Settings > Timezone.\n2. Connect Google Sheets + Gmail credentials.\n3. Invoices tab columns: invoice_id, client_name, client_email, amount, currency, due_date, status, payment_link, last_stage.\n4. Reminder Log tab columns: id, stage, sent_at, email.\n5. Test with your own email first. Never activate before a manual test run.",
        "height": 300,
        "width": 420
      },
      "id": "e6be4540-52fb-4708-b10e-abd45f273ffd",
      "name": "Setup Guide",
      "type": "n8n-nodes-base.stickyNote",
      "typeVersion": 1,
      "position": [
        0,
        0
      ]
    }
  ],
  "connections": {
    "Schedule Trigger": {
      "main": [
        [
          {
            "node": "Config - Edit These Values",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Config - Edit These Values": {
      "main": [
        [
          {
            "node": "Read Invoices",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Read Invoices": {
      "main": [
        [
          {
            "node": "Code - Classify",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Code - Classify": {
      "main": [
        [
          {
            "node": "Should Send?",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Should Send?": {
      "main": [
        [
          {
            "node": "Gmail - Send Email",
            "type": "main",
            "index": 0
          }
        ]
      ]
    },
    "Gmail - Send Email": {
      "main": [
        [
          {
            "node": "Log Sent Reminder",
            "type": "main",
            "index": 0
          },
          {
            "node": "Mark Stage Sent",
            "type": "main",
            "index": 0
          }
        ]
      ]
    }
  },
  "settings": {
    "executionOrder": "v1",
    "timezone": "UTC"
  },
  "pinData": {}
}
```
{% endraw %}

## Workflow 3: Appointment reminders and follow-ups on WhatsApp

### The problem

A no-show is an empty slot you can't sell twice. A reminder the day before prevents most of them, and a short follow-up after the visit turns a finished appointment into a review, a rebooking, or a question answered before it becomes a complaint. For many small businesses the channel that actually gets read is WhatsApp, not email, so this workflow sends both messages there, timed from the moment the booking is made.

### How it works, node by node

![n8n canvas: New Appointment Webhook, Prepare Appointment, Wait Until Reminder, Send Appointment Reminder, Wait Until Follow-up, Send Follow-up Message](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-05-n8n-workflows-small-business-images@main/canvas-3-appointment-follow-up.webp){: width="820" height="115" }
_The appointment workflow: one booking, one execution, two timers._

1. **New Appointment Webhook** receives the booking as a POST from your booking form, calendar tool or CRM. The payload needs `name`, `phone` and `appointment_time` (an ISO date and time with its offset), plus optional `service` and `business_name`.
2. **Prepare Appointment** (Code node) validates before anything is scheduled. It strips the phone number down to digits (WhatsApp's API wants the full international number without `+`, spaces or dashes), rejects a missing name, phone or time, rejects an invalid date and rejects an appointment in the past. It then computes two timestamps: the reminder, 24 hours before the appointment (or right away if the booking was made less than a day ahead), and the follow-up, 2 hours after the appointment time. It also formats the time in the workflow's timezone, so the client reads "Wednesday 6 January at 3:30 PM" instead of a UTC timestamp.
3. **Wait Until Reminder** pauses the execution until the reminder timestamp. This is the heart of the design: instead of polling a spreadsheet every day, each booking carries its own timer.
4. **Send Appointment Reminder** calls the WhatsApp Cloud API (`graph.facebook.com`) with a personalised text: the client's name, the service and the appointment time.
5. **Wait Until Follow-up** pauses again until 2 hours after the appointment.
6. **Send Follow-up Message** sends the thank-you on WhatsApp and invites the client to ask for further help or book again.

### Error handling

The validation in Prepare Appointment is deliberately strict and fails loudly: a booking with a missing phone number or a past date stops the execution with a clear error instead of quietly scheduling a message to nobody. That matters because a Wait node can hold an execution for days, and you want bad data caught in the first second, not discovered when the reminder should have fired.

Three operational points before you switch it on. First, **cancellations**: this version schedules from the booking event, so if a client cancels, stop that execution in n8n or add a cancellation check before each send. Otherwise the reminder still goes out. Second, **WhatsApp's 24-hour window**: free-form text messages only deliver inside Meta's customer service window, which opens when the client messages you. A reminder sent a day after the booking usually falls outside it, so register an approved utility template (for example "appointment_reminder") and switch the two HTTP nodes to `type: "template"`. The text version here is the right shape for testing with your own number and for clients who have just messaged you. Third, **the access token**: the export puts `REPLACE_WITH_META_ACCESS_TOKEN` in a header so you can see where it goes. In production, move it into an n8n Header Auth credential, so it never ends up inside a workflow file you export or share.

To test end to end, use your own phone number and an appointment a few minutes ahead. The reminder time clamps to "now", so you see both messages without waiting a day.

**Import note:** download [03-appointment-follow-ups.json](https://cdn.jsdelivr.net/gh/ScriptXeno/2027-01-05-n8n-workflows-small-business-images@main/03-appointment-follow-ups.json). Replace `REPLACE_WITH_PHONE_NUMBER_ID` in both HTTP node URLs and the token in both Authorization headers with your WhatsApp Cloud API details, point your booking form at the webhook URL, and set the workflow timezone to your business's timezone. The URLs use Graph API v26.0; if your app dashboard shows a newer version, use that, since Meta retires each version two years after the next one ships.

### Workflow JSON (copy and paste)

{% raw %}
```json
{
  "active": false,
  "connections": {
    "New Appointment Webhook": {
      "main": [
        [
          {
            "index": 0,
            "node": "Prepare Appointment",
            "type": "main"
          }
        ]
      ]
    },
    "Prepare Appointment": {
      "main": [
        [
          {
            "index": 0,
            "node": "Wait Until Reminder",
            "type": "main"
          }
        ]
      ]
    },
    "Send Appointment Reminder": {
      "main": [
        [
          {
            "index": 0,
            "node": "Wait Until Follow-up",
            "type": "main"
          }
        ]
      ]
    },
    "Wait Until Follow-up": {
      "main": [
        [
          {
            "index": 0,
            "node": "Send Follow-up Message",
            "type": "main"
          }
        ]
      ]
    },
    "Wait Until Reminder": {
      "main": [
        [
          {
            "index": 0,
            "node": "Send Appointment Reminder",
            "type": "main"
          }
        ]
      ]
    }
  },
  "meta": {
    "templateCredsSetupCompleted": false
  },
  "name": "Appointment Follow-up Automation - Workflow 03",
  "nodes": [
    {
      "id": "a31f8a01-7c21-4f00-9a01-000000000001",
      "name": "New Appointment Webhook",
      "parameters": {
        "httpMethod": "POST",
        "options": {},
        "path": "appointment-followup-v3",
        "responseMode": "onReceived"
      },
      "position": [
        240,
        300
      ],
      "type": "n8n-nodes-base.webhook",
      "typeVersion": 2,
      "webhookId": "appointment-followup-v3"
    },
    {
      "id": "a31f8a01-7c21-4f00-9a01-000000000002",
      "name": "Prepare Appointment",
      "parameters": {
        "jsCode": "const input = $input.first().json.body ?? $input.first().json;\nconst name = input.name;\nconst phone = String(input.phone ?? '').replace(/\\D/g, '');\nconst appointmentTime = input.appointment_time;\nif (!name || !phone || !appointmentTime) throw new Error('Required fields: name, phone, appointment_time');\nconst appointment = new Date(appointmentTime);\nif (Number.isNaN(appointment.getTime())) throw new Error('appointment_time must be a valid ISO date/time');\nconst now = new Date();\nif (appointment <= now) throw new Error('Appointment must be in the future');\nconst reminder = new Date(appointment.getTime() - 24 * 60 * 60 * 1000);\nconst reminderAt = reminder > now ? reminder : now;\nconst followupAt = new Date(appointment.getTime() + 2 * 60 * 60 * 1000);\nconst appointment_label = DateTime.fromJSDate(appointment).setZone($now.zoneName).toFormat(\"cccc d LLLL 'at' h:mm a\");\nreturn [{json:{name,phone,appointment_time:appointment.toISOString(),appointment_label,reminderAt:reminderAt.toISOString(),followupAt:followupAt.toISOString(),service:input.service || 'your appointment',business_name:input.business_name || 'Our Team'}}];"
      },
      "position": [
        460,
        300
      ],
      "type": "n8n-nodes-base.code",
      "typeVersion": 2
    },
    {
      "id": "a31f8a01-7c21-4f00-9a01-000000000003",
      "name": "Wait Until Reminder",
      "parameters": {
        "dateTime": "={{ $json.reminderAt }}",
        "options": {},
        "resume": "specificTime"
      },
      "position": [
        680,
        300
      ],
      "type": "n8n-nodes-base.wait",
      "typeVersion": 1.1,
      "webhookId": "wait-reminder-v3"
    },
    {
      "id": "a31f8a01-7c21-4f00-9a01-000000000004",
      "name": "Send Appointment Reminder",
      "parameters": {
        "contentType": "json",
        "headerParameters": {
          "parameters": [
            {
              "name": "Authorization",
              "value": "Bearer REPLACE_WITH_META_ACCESS_TOKEN"
            },
            {
              "name": "Content-Type",
              "value": "application/json"
            }
          ]
        },
        "jsonBody": "={{ JSON.stringify({messaging_product:'whatsapp',to:$('Prepare Appointment').item.json.phone,type:'text',text:{body:'Hello '+$('Prepare Appointment').item.json.name+', this is a reminder about '+$('Prepare Appointment').item.json.service+'. Your appointment is on '+$('Prepare Appointment').item.json.appointment_label+'. Thank you, '+$('Prepare Appointment').item.json.business_name+'.'}}) }}",
        "method": "POST",
        "options": {},
        "sendBody": true,
        "sendHeaders": true,
        "specifyBody": "json",
        "url": "https://graph.facebook.com/v26.0/REPLACE_WITH_PHONE_NUMBER_ID/messages"
      },
      "position": [
        900,
        300
      ],
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.2
    },
    {
      "id": "a31f8a01-7c21-4f00-9a01-000000000005",
      "name": "Wait Until Follow-up",
      "parameters": {
        "dateTime": "={{ $('Prepare Appointment').item.json.followupAt }}",
        "options": {},
        "resume": "specificTime"
      },
      "position": [
        1120,
        300
      ],
      "type": "n8n-nodes-base.wait",
      "typeVersion": 1.1,
      "webhookId": "wait-followup-v3"
    },
    {
      "id": "a31f8a01-7c21-4f00-9a01-000000000006",
      "name": "Send Follow-up Message",
      "parameters": {
        "contentType": "json",
        "headerParameters": {
          "parameters": [
            {
              "name": "Authorization",
              "value": "Bearer REPLACE_WITH_META_ACCESS_TOKEN"
            },
            {
              "name": "Content-Type",
              "value": "application/json"
            }
          ]
        },
        "jsonBody": "={{ JSON.stringify({messaging_product:'whatsapp',to:$('Prepare Appointment').item.json.phone,type:'text',text:{body:'Hello '+$('Prepare Appointment').item.json.name+', thank you for choosing '+$('Prepare Appointment').item.json.business_name+'. We hope your appointment went well! Please let us know if you need any further assistance. We look forward to serving you again.'}}) }}",
        "method": "POST",
        "options": {},
        "sendBody": true,
        "sendHeaders": true,
        "specifyBody": "json",
        "url": "https://graph.facebook.com/v26.0/REPLACE_WITH_PHONE_NUMBER_ID/messages"
      },
      "position": [
        1340,
        300
      ],
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.2
    }
  ],
  "settings": {
    "executionOrder": "v1",
    "timezone": "UTC"
  },
  "tags": [],
  "versionId": "a31f8a01-7c21-4f00-9a01-000000000007"
}
```
{% endraw %}

## Handover notes: keeping all three alive

A workflow that only its builder understands is a liability. When I hand these over, five habits keep them running:

- **One config node per workflow.** Sheet IDs and names live in exactly one place. Every placeholder follows the same `YOUR_...` or `REPLACE_WITH_...` pattern, so a new owner can search for it.
- **Credentials stay out of the export.** The JSON files contain no API keys, tokens or passwords; whoever imports them connects their own accounts. Treat any workflow export that does contain secrets as compromised.
- **Logs over memory.** Every send in workflow 2 and every draft in workflow 1 lands in a sheet; workflow 3's executions are its record. Support questions become lookups, not debates.
- **Idempotency before cleverness.** The `last_stage` write-back and the message-ID-keyed draft row make re-running a workflow after a failure safe; workflow 3 validates strictly up front for the same reason. Design for the re-run, because one day you'll need it.
- **Test with your own inbox, then one real row, then everyone.** Fake data to yourself first.

None of these workflows will impress anyone on a demo reel, and that's the point. Enquiries answered in minutes, invoices chased on schedule, appointments reminded and followed up: three quiet systems that protect revenue a small business has already earned.

## What ScriptXeno changed in the exports

We read every node before publishing. Four bugs were fixed in the files above:

1. **Workflow 1 never saved a draft.** The Sheets node used "Update", which only edits rows that already exist, so the first draft for each email was dropped. It now uses "Append or Update", keyed by the Gmail message ID.
2. **Workflow 2's duplicate guard never fired.** Nothing wrote `last_stage` back to the sheet, so a same-day re-run would send every reminder again. The new Mark Stage Sent node writes it.
3. **Workflow 2's log recorded blanks.** After the Gmail node, `$json` holds Gmail's response, not the invoice, so the log columns came out empty. They now read from the Classify node.
4. **Workflow 2 was a day early west of UTC.** `new Date("2027-01-08")` is midnight UTC, which is still January 7 in New York. Dates now go through Luxon and `$today` in the workflow timezone.

We also formatted the WhatsApp appointment time for the client's timezone, moved the Graph API calls from v21.0, which is near the end of its two-year life, to v26.0, and tightened the AI agent's system prompt.

## Sources

- n8n docs: [Wait node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/) (resume on webhook call, limit wait time) and [`$execution` variables](https://docs.n8n.io/build/code-in-n8n/cookbook/built-in-methods-and-variables-examples/execution)
- n8n docs: [Google Sheets node](https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.googlesheets/) (append or update row) and [Gmail Trigger](https://docs.n8n.io/integrations/builtin/trigger-nodes/n8n-nodes-base.gmailtrigger/)
- n8n community: [Signature in the resume URL of the Wait node](https://community.n8n.io/t/signature-in-resume-url-of-wait-node/305982)
- Meta: [WhatsApp Cloud API messages](https://developers.facebook.com/docs/whatsapp/cloud-api/guides/send-messages) (customer service window, template messages)
- Meta: [Graph API versioning](https://developers.facebook.com/docs/graph-api/guides/versioning/) (two-year version lifetime)

---

**About the author:** Sohel Ahmed is the founder and CEO of [Rank Vai Creation](https://rank-vai-creation.vercel.app/){:rel="nofollow"}, an AI automation agency in Bangladesh building n8n workflows, AI chatbots and automation systems for small businesses. He also trains freelancers and small-business owners in practical AI automation.
