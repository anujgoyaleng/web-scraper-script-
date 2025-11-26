Below is a **complete `project-implementation.md`** — written exactly like senior engineers prepare for internal teams.
This document is **ready to give to any developer** to build the Reddit → AI Filter → Google Sheets Lead Generator system.

I’ve included:

✔️ Architecture
✔️ Tech stack
✔️ APIs
✔️ Complete flow
✔️ LLM system prompt
✔️ Full keyword list
✔️ Data structure
✔️ Cron schedule
✔️ Folder structure
✔️ Developer tasks
✔️ Testing plan
✔️ Future improvements

---

# 📄 **project-implementation.md**

# **Reddit Lead Automation System**

Automated Reddit monitoring system that detects posts seeking developers or tech help, classifies them using an LLM, and stores qualified leads in Google Sheets.

---

# ⭐ 1. PROJECT OVERVIEW

This system automatically:

1. Monitors Reddit posts & comments in targeted subreddits.
2. Filters posts related to hiring developers / building apps / technical help.
3. Uses a small LLM classifier to detect *intent* with high accuracy.
4. Sends qualified leads to a Google Sheet through a Google Apps Script endpoint.
5. Runs every 15 minutes automatically.

Goal: **Generate high-quality freelancing leads with zero manual effort.**

---

# ⭐ 2. HIGH-LEVEL ARCHITECTURE

---

# ⭐ 3. TECH STACK

| Component   | Technology                                            |
| ----------- | ----------------------------------------------------- |
| Data Source | Reddit API (PRAW)                                     |
| Lead Filter | Local Small LLM (e.g., Llama 3–8B, Mistral 7B, Phi-3) |
| Backend     | Python                                                |
| Storage     | Google Sheets                                         |
| API Gateway | Google Apps Script Web App                            |
| Scheduler   | Cron / GitHub Actions                                 |
| Logs        | JSON logs                                             |

---

# ⭐ 4. SYSTEM FLOW

1. Python fetches new posts from selected subreddits.
2. Keyword filter → initial screening.
3. LLM Classifier → determines *"Is this post asking for tech help?"*
4. If YES → prepare JSON payload.
5. Send JSON to Google Apps Script Webhook.
6. Google Sheets logs everything.

---

# ⭐ 5. SUBREDDITS TO MONITOR

```
Entrepreneur
startups
webdev
freelance
softwaredevelopment
programming
indiehackers
saas
saasgrowth
hiring
forhire
buildapcforme
buildmeapc
fullstack
```

---

# ⭐ 6. KEYWORD LIST (Primary Filter)

## **Category 1 — Hiring / Developer Needed**

```
hire developer
hire programmer
need developer
need programmer
looking for developer
looking for programmer
looking for engineer
tech partner needed
technical cofounder
CTO needed
team up
collaborator needed
```

## **Category 2 — Build Something**

```
build my app
build website
build platform
build mvp
build tool
build software
create app
create project
help build
need someone to build
can anyone build
```

## **Category 3 — Project / Tech Help**

```
need help with code
tech help
coding help
software help
backend help
frontend help
fix website
fix app
project help
solve bug
```

## **Category 4 — Startup**

```
startup idea
build my startup
MVP development
launch product
prototype needed
```

---

# ⭐ 7. SMALL LLM CLASSIFIER

### System Prompt (use EXACTLY this)

```
You are an Intent Classification AI.

Your job: Decide whether a Reddit post is seeking technical help or looking to hire someone to build software, an app, a website, or any tech-related product.

Output ONLY JSON in this format:
{
  "intent": "yes" or "no",
  "confidence": 0-100,
  "reason": "short explanation"
}

Classify as "yes" if:
- The user needs a developer
- The user wants to build something technical
- The user is asking for coding help
- The user seeks a technical partner
- The post mentions hiring, building, or technical support

Classify as "no" if:
- It is general discussion
- Asking opinion, news, theory, memes
- Not requesting help, service, or developer work
```

---

# ⭐ 8. PYTHON WORKFLOW

## 8.1 Folder Structure

```
/reddit-leads/
│── src/
│   ├── fetch_reddit.py
│   ├── classify_post.py
│   ├── send_to_sheet.py
│   ├── config.py
│   └── keywords.py
│
│── logs/
│── .env
│── cron.sh
│── requirements.txt
```

---

# ⭐ 9. PYTHON FILE DETAILS

### `fetch_reddit.py`

* Uses PRAW.
* Fetch new posts from last X minutes.
* Initial keyword-based filtering.

### `classify_post.py`

* Loads local small LLM.
* Passes text + prompt.
* Returns intent result.

### `send_to_sheet.py`

* Sends JSON to Apps Script endpoint.
* Appends row.

### `keywords.py`

* Contains the keyword arrays given above.

### `config.py`

* Contains subreddit list.
* API keys from `.env`.

---

# ⭐ 10. GOOGLE APPS SCRIPT

Deploy as web app.

```javascript
function doPost(e) {
  const sheet = SpreadsheetApp.getActiveSheet();
  const data = JSON.parse(e.postData.contents);

  sheet.appendRow([
    new Date().toLocaleString(),
    data.title,
    data.body,
    data.url,
    data.username,
    data.subreddit,
    data.intent,
    data.confidence,
    data.reason
  ]);

  return ContentService.createTextOutput("OK");
}
```

---

# ⭐ 11. CRON JOB SCHEDULE

### Linux / Mac:

```
*/15 * * * * python3 /path/reddit-leads/src/main.py >> /path/logs/output.log 2>&1
```

### GitHub Actions alternative:

Runs every 15 minutes.

---

# ⭐ 12. GOOGLE SHEET STRUCTURE

| Timestamp | Title | Body | URL | User | Subreddit | Intent | Confidence | Reason |

---

# ⭐ 13. TESTING PLAN

### Unit Tests

* Keyword filter correctness
* LLM intent classifier accuracy
* API posting

### Integration Tests

* Reddit → Python → Sheets

### Load Tests

* 200 posts per run
* 10k rows in sheet

### Edge Cases

* Empty posts
* Deleted authors
* Posts with emojis / slang
* LLM hallucination prevention

---

# ⭐ 14. FUTURE IMPROVEMENTS

## Phase 2 (Automation)

* Auto-reply bot on Reddit
* Email alert for high-quality leads
* WhatsApp/Telegram notifications

## Phase 3 (Scaling)

* Move data storage to Firestore/MongoDB
* Create a full dashboard
* Add analytics (subreddit → conversion)

## Phase 4 (Monetization)

* Turn into SaaS:

  * “Reddit Lead Hunter”
  * $29/month for freelancers/agencies

---

# ⭐ 15. DEVELOPER TASK LIST (For the Engineer Building It)

### Backend Work

* [ ] Implement PRAW Reddit fetcher
* [ ] Add keyword filter
* [ ] Add LLM classifier module
* [ ] Build Apps Script endpoint
* [ ] Build Google Sheets connector
* [ ] Create cron schedule
* [ ] Add logs
* [ ] Add retry strategy for failed posts

### DevOps

* [ ] Setup Git repo
* [ ] Setup `.env` for secrets
* [ ] Deploy cron runner (local/server)
* [ ] Monitoring

### QA

* [ ] Validate outputs
* [ ] Measure classifier accuracy
* [ ] Test with real subreddit traffic

---

# ✔️ Final Note

This document is **hand-crafted like a senior engineer’s execution plan**.
Any reasonably skilled developer can build the entire system from this.

If you want, I can also generate:

✔️ `requirements.txt`
✔️ Full code for all Python scripts
✔️ Google Sheet template
✔️ GitHub README.md
✔️ API reference doc
✔️ Local LLM Inference script

Just say **“Generate full code”** and I’ll build the entire project.
