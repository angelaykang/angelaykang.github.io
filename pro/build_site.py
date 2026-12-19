#!/usr/bin/env python3
"""Generate the professional portfolio preview pages."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent

PROJECTS = [
    {
        "slug": "scout",
        "index": "01",
        "org": "Product lead · 3-person team",
        "title": "Scout",
        "roles": "Product Lead · React · React Native · FastAPI",
        "summary": "A web and Android platform that flags client requests that fall outside a freelancer’s contract.",
        "highlights": [
            "Product lead on a 3-person team",
            "Web app, Android app, and Scope Guardian UI",
        ],
        "metric": "Scope creep",
        "caption": "Caught in the chat, while the work is still happening.",
        "section": "applied",
        "featured": True,
        "facts": [
            ("Role", "Product lead"),
            ("Team", "3 people"),
            ("Stack", "React, React Native, FastAPI"),
            ("Model", "GPT-4o-mini + ChromaDB"),
        ],
        "overview": "Freelancers lose money when clients add extra work in chat. Scout watches those messages and flags requests that fall outside the signed scope.",
        "contributions": [
            ("Product and interface", [
                "Served as product lead and designed the UX and high-fidelity mockups for the main screens.",
                "Built the React (Vite) web app and the React Native Android app: real-time WebSocket chat, a project dashboard, and conversational onboarding.",
            ]),
            ("Scope Guardian", [
                "Built the alert and change-order UI on top of the team’s RAG pipeline.",
                "For each message, the pipeline pulls the 3 most relevant contract clauses and asks GPT-4o-mini whether the request is out of scope.",
            ]),
        ],
        "results": [
            "A working web and Android flow from onboarding through chat, with scope alerts tied to the contract.",
        ],
        "links": [],
    },
    {
        "slug": "la-walk-access",
        "index": "02",
        "org": "USC · DSCI 554",
        "title": "Beyond the Nearest Store",
        "roles": "Team lead, paper · React · deck.gl · OSMnx",
        "summary": "A Los Angeles dashboard that separates supermarket access from convenience-store access, block group by block group.",
        "highlights": [
            "60.3% of routed residents walk to a supermarket within 15 minutes",
            "Live demo and project paper",
        ],
        "cover": "../assets/la-walk-access.png",
        "cover_alt": "Los Angeles walk-time map to the nearest supermarket",
        "section": "applied",
        "featured": True,
        "facts": [
            ("Role", "Paper lead; demo scaffold"),
            ("Team", "Angela Kang, Evelyn Su, HsiangYu Tsai"),
            ("Data", "2,669 LA block groups"),
            ("Course", "DSCI 554, Fall 2026"),
        ],
        "overview": "Public food-access maps often report supermarket reach alone. This project maps walk time to the nearest supermarket and the nearest convenience store, then shows who can reach only a corner store.",
        "contributions": [
            ("Paper", [
                "Team lead for the paper. Wrote the full draft: abstract, introduction, related work, data, design and implementation, results, and conclusion.",
                "Framed the store-type gap and the 15-versus-30-minute walk bands with the team.",
            ]),
            ("Demonstration", [
                "Started the React, Vite, and deck.gl app: the first reachability choropleths, control panel, data loading, and early store and route layers.",
                "Helped outline the video storyboard and reviewed slides against the paper and the live demo.",
            ]),
        ],
        "results": [
            "In the 22 November 2026 run, 60.3% of routed residents can walk to a supermarket within 15 minutes, and 32.5% need 15–30 minutes.",
            "At a 15-minute cutoff, 20.5% of residents reach only a convenience store. At 30 minutes, that share falls to 4.3%.",
        ],
        "links": [
            ("Live demo", "https://dsci-554.github.io/project-20263-team-13/"),
            ("Demo video", "https://youtu.be/fQcOdxvJvFk"),
        ],
        "detail_image": "../assets/la-walk-access-detail.png",
        "detail_alt": "Store-access view of the Los Angeles dashboard",
    },
    {
        "slug": "hangout",
        "index": "03",
        "org": "Independent product",
        "title": "Hangout",
        "roles": "Full-stack · Expo · Cloudflare Workers",
        "summary": "A booking app where guests reserve time without an account, and hosts accept or decline against Google Calendar.",
        "highlights": [
            "Guest booking links, host inbox, and temporary chat rooms",
            "Live web app",
        ],
        "metric": "Book → accept",
        "caption": "Guests book from a link. Hosts confirm against real free/busy.",
        "section": "applied",
        "featured": True,
        "facts": [
            ("Role", "Designer and engineer"),
            ("Client", "Expo, iOS, Android, web"),
            ("Backend", "Cloudflare Worker"),
            ("Calendar", "Google Calendar API"),
        ],
        "overview": "Hangout lets a host share a booking link. A guest picks a time without creating an account. The host accepts or declines, and an accepted booking can write a Google Calendar event.",
        "contributions": [
            ("Product", [
                "Built the guest booking flow, host inbox, and temporary chat rooms.",
                "Guests book without accounts. Hosts connect Google for free/busy, then accept or decline.",
            ]),
            ("Systems", [
                "Expo app with a Cloudflare Worker API, Google OAuth, and optional host email through Gmail.",
                "Web booking is deployed so a guest can open a normal link.",
            ]),
        ],
        "results": [
            "The web app is live, including Google sign-in and calendar free/busy for the host account.",
        ],
        "links": [
            ("Live web app", "https://hangout-3h7.pages.dev"),
        ],
    },
    {
        "slug": "ai-group-chat",
        "index": "04",
        "org": "Applied AI",
        "title": "AI Group Chat",
        "roles": "FastAPI · MySQL · WebSocket · Llama 3",
        "summary": "A real-time group chat where an LLM assistant joins the room and answers questions for everyone.",
        "highlights": [
            "Local Llama 3 or a hosted API, by config",
            "Web app and Android Trusted Web Activity",
        ],
        "metric": "One room",
        "caption": "People and a model share the same conversation.",
        "section": "applied",
        "featured": True,
        "facts": [
            ("Role", "Full-stack"),
            ("Backend", "FastAPI, MySQL, JWT"),
            ("Realtime", "WebSocket"),
            ("Model", "OpenAI-compatible endpoint"),
        ],
        "overview": "The assistant sits in the group chat and answers questions for the room. Login uses JWT, and messages are stored in MySQL.",
        "contributions": [
            ("Application", [
                "Built the real-time chat, authentication, and message storage.",
                "Connected the bot to any OpenAI-compatible endpoint, so it can run on a local Llama 3 8B served by llama.cpp or vLLM, or on a hosted API.",
            ]),
            ("Deployment", [
                "Packaged the web app as an Android Trusted Web Activity.",
            ]),
        ],
        "results": [
            "Switching between a local model and a hosted API is a configuration change.",
        ],
        "links": [
            ("GitHub", "https://github.com/angelaykang/ai-group-chat"),
        ],
    },
    {
        "slug": "aps-failure",
        "index": "05",
        "org": "Machine learning",
        "title": "APS Failure Prediction",
        "roles": "Python · XGBoost · SMOTE · scikit-learn",
        "summary": "Predicts truck air-pressure-system failures when only 1.67% of records are failures and a miss costs 50 times a false alarm.",
        "highlights": [
            "Missed failures cut from 106 to 66",
            "Recall 82%, cost metric down 37%",
        ],
        "metric": "106 → 66",
        "caption": "Missed failures, versus the baseline Random Forest.",
        "section": "ml",
        "featured": False,
        "facts": [
            ("Role", "Modeling and evaluation"),
            ("Data", "60,000 records, 170 sensors"),
            ("Models", "Random Forest, XGBoost"),
            ("Imbalance", "SMOTE inside training folds"),
        ],
        "overview": "Accuracy is misleading on this dataset. A missed failure costs 50 times a false alarm, so the evaluation follows recall and the dataset’s cost metric.",
        "contributions": [
            ("Method", [
                "Compared Random Forest and XGBoost with class weights and SMOTE.",
                "Kept oversampling and imputation inside the training folds to avoid leakage.",
            ]),
        ],
        "results": [
            "XGBoost with SMOTE cut missed failures 38%, from 106 to 66, versus the baseline Random Forest.",
            "Recall rose to 82%, and the cost metric fell by 37%.",
        ],
        "links": [
            ("GitHub", "https://github.com/angelaykang/aps-failure-prediction"),
        ],
    },
    {
        "slug": "pdf-chat",
        "index": "06",
        "org": "Applied AI · 3-person team",
        "title": "PDF Chat",
        "roles": "LangChain · FAISS · RAG",
        "summary": "A document chatbot that answers questions about long technical manuals, online or fully offline.",
        "highlights": [
            "Same pipeline, two backends",
            "Chat memory for follow-up questions",
        ],
        "metric": "RAG",
        "caption": "Answers stay grounded in the uploaded manuals.",
        "section": "ml",
        "featured": False,
        "facts": [
            ("Role", "Core application"),
            ("Retrieval", "FAISS"),
            ("Online", "OpenAI"),
            ("Offline", "Qwen 2.5 3B, 4-bit"),
        ],
        "overview": "The app extracts PDF text, splits it into overlapping chunks, and indexes embeddings so a model can answer from the manuals.",
        "contributions": [
            ("Core app", [
                "Wrote the core application for a 3-person team.",
                "Supported two swappable backends: OpenAI, or a fully offline stack with sentence-transformers and 4-bit Qwen 2.5 3B through llama.cpp.",
                "Kept chat memory so follow-up questions stay in context.",
            ]),
        ],
        "results": [
            "The same retrieval pipeline runs with a hosted model or entirely offline.",
        ],
        "links": [
            ("GitHub", "https://github.com/angelaykang/pdf-chat"),
        ],
    },
    {
        "slug": "jute-pest",
        "index": "07",
        "org": "Computer vision",
        "title": "Jute Pest Classification",
        "roles": "TensorFlow · Transfer learning",
        "summary": "Classifies 17 jute pest species from about 6,800 images, a task that normally needs field experts.",
        "highlights": [
            "DenseNet201: 96.6% test accuracy, F1 0.97",
            "Next-best model: 83.1%",
        ],
        "metric": "96.6%",
        "caption": "Test accuracy with DenseNet201.",
        "section": "ml",
        "featured": False,
        "facts": [
            ("Role", "Model comparison"),
            ("Images", "About 6,800"),
            ("Classes", "17 pest species"),
            ("Best model", "DenseNet201"),
        ],
        "overview": "Five ImageNet-pretrained networks were trained with the same classification head, augmentation, early stopping, and mixed-precision GPU training.",
        "contributions": [
            ("Benchmark", [
                "Benchmarked ResNet50, ResNet101, EfficientNetB0, VGG16, and DenseNet201 under the same training setup.",
            ]),
        ],
        "results": [
            "DenseNet201 reached 96.6% test accuracy and F1 0.97, versus 83.1% for the next best model.",
        ],
        "links": [
            ("GitHub", "https://github.com/angelaykang/jute-pest-classification"),
        ],
    },
    {
        "slug": "cuda",
        "index": "08",
        "org": "GPU systems",
        "title": "CUDA Matrix Convolution",
        "roles": "C · CUDA · cuBLAS · Python",
        "summary": "Matrix multiply written four ways, plus 2D image convolution, with kernels callable from Python.",
        "highlights": [
            "2048×2048 multiply: 19.5 ms tiled CUDA",
            "58 s on one CPU thread; cuBLAS 2.3 ms",
        ],
        "metric": "19.5 ms",
        "caption": "Tiled CUDA multiply at 2048×2048, on an RTX 3060.",
        "section": "systems",
        "featured": False,
        "facts": [
            ("Role", "Kernels and bindings"),
            ("Hardware", "NVIDIA RTX 3060"),
            ("Variants", "CPU, naive, tiled, cuBLAS"),
            ("Interface", "Python ctypes"),
        ],
        "overview": "The project tests how GPU memory strategy changes speed, then exposes the kernels to Python workflows.",
        "contributions": [
            ("Implementation", [
                "Wrote matrix multiply on the CPU, as a naive CUDA kernel, as a shared-memory tiled kernel, and with cuBLAS.",
                "Added 2D image convolution and compiled the kernels into a shared library callable from Python with NumPy arrays.",
            ]),
        ],
        "results": [
            "The tiled kernel ran a 2048×2048 multiply in 19.5 ms, versus 58 s on one CPU thread. cuBLAS ran it in 2.3 ms.",
        ],
        "links": [
            ("GitHub", "https://github.com/angelaykang/cuda-matrix-convolution"),
        ],
    },
    {
        "slug": "covid-sql",
        "index": "09",
        "org": "Data systems",
        "title": "COVID Custom SQL Engine",
        "roles": "Python · Streamlit · Hash join",
        "summary": "Core database operations built from scratch, then run on a 350,000-row COVID dataset.",
        "highlights": [
            "No pandas and no SQL engine",
            "Live Streamlit dashboard",
        ],
        "metric": "350K rows",
        "caption": "Filter, group, and join on a custom column store.",
        "section": "systems",
        "featured": False,
        "facts": [
            ("Role", "Engine and dashboard"),
            ("Operations", "Filter, project, group, join"),
            ("Data", "350,000 rows, 92 MB"),
            ("Deploy", "Streamlit"),
        ],
        "overview": "The engine implements a CSV parser, filter, projection, group-by, and hash join on a custom column store, to show how those operations work.",
        "contributions": [
            ("Engine", [
                "Built the operations in Python without pandas or a SQL engine.",
                "Ran them on COVID data joined with country metadata and deployed a dashboard of cases, deaths, and vaccination trends.",
            ]),
        ],
        "results": [
            "The dashboard is deployed and queries the custom engine.",
        ],
        "links": [
            ("Live demo", "https://covid-custom-sql-engine.streamlit.app/"),
            ("GitHub", "https://github.com/angelaykang/covid-custom-sql-engine"),
        ],
    },
    {
        "slug": "repo-inspector",
        "index": "10",
        "org": "Developer tools",
        "title": "Repository Inspector",
        "roles": "TypeScript · CLI · MCP",
        "summary": "A Git review tool with one pipeline behind a command line and an MCP adapter for coding agents.",
        "highlights": [
            "Validation runs without a shell",
            "Tests grew from 1 to 11",
        ],
        "metric": "CLI + MCP",
        "caption": "One review result, two interfaces.",
        "section": "systems",
        "featured": False,
        "facts": [
            ("Role", "Investigation and fixes"),
            ("Language", "TypeScript"),
            ("Surfaces", "CLI and MCP"),
            ("Tests", "11"),
        ],
        "overview": "The tool inspects changes in a local Git repository, runs optional validation commands, and writes a Markdown or JSON report.",
        "contributions": [
            ("Correctness and safety", [
                "Fixed an MCP path field that was always undefined, and normalized the tool inputs.",
                "Stopped validation from running through a shell, parsed Git renames, and stopped assuming the default branch is main.",
                "Made Markdown and JSON output follow the requested format, and grew the tests from 1 to 11.",
            ]),
        ],
        "results": [
            "The CLI and the MCP adapter share one review pipeline, so both surfaces return the same result.",
        ],
        "links": [
            ("GitHub", "https://github.com/angelaykang/repo-inspector-assessment"),
        ],
    },
    {
        "slug": "reddit",
        "index": "11",
        "org": "NLP · 3-person team",
        "title": "Reddit Topic Clustering",
        "roles": "Python · gensim · MySQL",
        "summary": "A scheduled pipeline that collects career-subreddit posts, then compares document embeddings by clustering.",
        "highlights": [
            "Word2Vec bins: silhouette 0.31",
            "Doc2Vec: silhouette 0.13",
        ],
        "metric": "0.31 vs 0.13",
        "caption": "Silhouette score on about 5,000 posts.",
        "section": "ml",
        "featured": False,
        "facts": [
            ("Role", "Pipeline and Doc2Vec experiments"),
            ("Sources", "4 tech-career subreddits"),
            ("Store", "MySQL"),
            ("Eval", "KMeans silhouette"),
        ],
        "overview": "The team pipeline collects posts, cleans the text, stores it in MySQL, and refreshes on a schedule.",
        "contributions": [
            ("Experiments", [
                "Ran the Doc2Vec experiments at 3 vector sizes and compared them with Word2Vec bag-of-bins vectors on about 5,000 posts.",
            ]),
        ],
        "results": [
            "Word2Vec bins clustered best, with a silhouette score of 0.31 versus 0.13.",
        ],
        "links": [
            ("Pipeline", "https://github.com/angelaykang/reddit_forum_analysis"),
            ("Embeddings", "https://github.com/angelaykang/reddit-embeddings"),
        ],
    },
    {
        "slug": "learning-paradigms",
        "index": "12",
        "org": "Machine learning",
        "title": "Supervised to Active Learning",
        "roles": "scikit-learn · SVM · Clustering",
        "summary": "Measures how many labels a tumor classifier needs, across supervised, semi-supervised, and active learning.",
        "highlights": [
            "Half the labels: 96.2% test accuracy",
            "Fully supervised: 96.7%",
        ],
        "metric": "96.2%",
        "caption": "Self-training with half the labels, versus 96.7% fully supervised.",
        "section": "ml",
        "featured": False,
        "facts": [
            ("Role", "Experiments"),
            ("Data", "569 tumors, 30 features"),
            ("Runs", "30 Monte Carlo"),
            ("Methods", "SVM, self-training, clustering"),
        ],
        "overview": "The study compares L1-SVM, semi-supervised self-training, k-means, and spectral clustering.",
        "contributions": [
            ("Study", [
                "Compared the learning setups over 30 Monte Carlo runs.",
                "On banknote data, labeled points nearest the SVM margin and compared that with random sampling.",
            ]),
        ],
        "results": [
            "Self-training with half the labels reached 96.2% test accuracy, versus 96.7% fully supervised.",
            "Active learning beat random sampling with fewer labels.",
        ],
        "links": [
            ("GitHub", "https://github.com/angelaykang/breast-cancer-learning-methods"),
        ],
    },
    {
        "slug": "paper-airplane",
        "index": "13",
        "org": "Experimental design",
        "title": "Paper Airplane Experiment",
        "roles": "R · ANOVA · Tukey HSD",
        "summary": "A randomized complete block experiment on paperclip placement and flight distance.",
        "highlights": [
            "ANOVA: placement mattered, F = 31.8",
            "Middle clip flew 27.8 in. farther than the control",
        ],
        "metric": "F = 31.8",
        "caption": "Placement changed flight distance.",
        "section": "research",
        "featured": False,
        "facts": [
            ("Role", "Design and analysis"),
            ("Design", "30 airplanes × 4 placements"),
            ("Power", "80% with 30 blocks"),
            ("Tools", "R, ANOVA, Tukey HSD"),
        ],
        "overview": "The experiment tests whether paperclip placement changes how far a paper airplane flies.",
        "contributions": [
            ("Design", [
                "Designed and ran the randomized complete block experiment.",
                "Used a power analysis to confirm that 30 blocks gave 80% power.",
            ]),
        ],
        "results": [
            "ANOVA showed placement mattered (F = 31.8, p < 0.001).",
            "Tukey HSD found a middle clip flew 27.8 inches farther than the control, while a rear clip flew 25.6 inches shorter.",
        ],
        "links": [
            ("GitHub", "https://github.com/angelaykang/paper-airplane-experiment-rcbd"),
        ],
    },
]

SECTIONS = [
    ("applied", "Applied work", "Products, visualization, and deployed apps"),
    ("ml", "Machine learning", "Models, evaluation, and language or vision tasks"),
    ("systems", "Systems and data", "GPU kernels, databases, and developer tools"),
    ("research", "Research methods", "Experiments and statistical analysis"),
]

COURSEWORK = [
    ("Time-Series Activity Classification", "Six activities from wearable sensors, with RFE, L1 logistic regression, and Naive Bayes.", "https://github.com/angelaykang/time-series-activity-classification"),
    ("Anuran Classification", "Frog species from audio, using SVM and MFCC features.", "https://github.com/angelaykang/anuran-classification-svm"),
    ("Medical Diagnosis Trees", "Interpretable decision trees, plus LASSO, Ridge, PCR, and XGBoost.", "https://github.com/angelaykang/medical-diagnosis-decision-trees"),
    ("Student Performance", "Final-grade prediction with EDA, PCA, and regularized regression.", "https://github.com/angelaykang/student-performance-prediction"),
    ("Vertebral Column", "KNN from scratch, comparing Euclidean, Manhattan, Chebyshev, and Mahalanobis distance.", "https://github.com/angelaykang/vertebral-column-classification"),
    ("Power Plant Output", "Hourly energy prediction with regression and KNN.", "https://github.com/angelaykang/power-plant-energy-prediction"),
    ("Career Chatbot Data", "Pay ranges, job listings, and resume parsing for a career chatbot lab.", "https://github.com/angelaykang/pylovers_lab2"),
    ("CNBC News Scraper", "Selenium and BeautifulSoup collection of CNBC world news on Ubuntu.", "https://github.com/angelaykang/DSCI560-Lab1"),
]


def prefix(depth: int) -> str:
    return "../" * depth


def header(depth: int, current: str) -> str:
    p = prefix(depth)
    def nav(href, label, key):
        cur = ' aria-current="page"' if current == key else ""
        return f'<a href="{p}{href}"{cur}>{label}</a>'
    return f"""<a class="skip-link" href="#main">Skip to content</a>
<div class="preview-bar">Preview — not published yet</div>
<header class="site-header">
  <div class="wrap site-header__inner">
    <a class="brand" href="{p}index.html">
      <span class="brand__name">Angela Kang</span>
      <span class="brand__role">Data Science, Machine Learning &amp; AI</span>
    </a>
    <nav class="site-nav" aria-label="Primary">
      {nav("projects.html", "Work", "work")}
      {nav("about.html", "About", "about")}
      <a href="#contact">Contact</a>
    </nav>
  </div>
</header>"""


def contact(depth: int) -> str:
    p = prefix(depth)
    return f"""<section class="contact" id="contact">
  <div class="wrap">
    <p class="eyebrow">Contact</p>
    <h2>Open to data science, machine learning, and AI roles.</h2>
    <a class="contact__mail" href="mailto:angelakang02@gmail.com">angelakang02@gmail.com</a>
    <div class="contact__links">
      <a href="{p}Angela_Kang_DS_Resume.pdf">Data science resume</a>
      <a href="{p}Angela_Kang_AI_Resume.pdf">AI engineer resume</a>
      <a href="{p}Angela_Kang_Transcript.pdf">Transcript</a>
      <a href="https://github.com/angelaykang">GitHub</a>
      <a href="https://linkedin.com/in/angelaykang">LinkedIn</a>
      <a href="tel:+17073447116">+1 (707) 344-7116</a>
    </div>
  </div>
</section>
<footer class="site-footer">
  <div class="wrap">
    <span>© 2026 Angela Kang</span>
    <span>Los Angeles · Open to relocation</span>
  </div>
</footer>"""


def page(title: str, description: str, depth: int, current: str, body: str) -> str:
    p = prefix(depth)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title}</title>
  <meta name="description" content="{description}" />
  <meta name="theme-color" content="#121316" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="{p}css/site.css" />
</head>
<body>
{header(depth, current)}
<main id="main">
{body}
</main>
{contact(depth)}
</body>
</html>
"""


def media(project: dict, depth: int) -> str:
    if project.get("cover"):
        src = project["cover"] if depth == 1 else project["cover"].replace("../", "")
        if depth == 0:
            src = project["cover"].replace("../", "")
        return f'<img src="{src}" alt="{project.get("cover_alt", project["title"])}" />'
    return f"""<div class="plate">
      <p class="plate__kicker">{project["org"]}</p>
      <p class="plate__metric">{project["metric"]}</p>
      <p class="plate__caption">{project["caption"]}</p>
    </div>"""


def card(project: dict, depth: int, href: str) -> str:
    highlights = "".join(f"<li>{h}</li>" for h in project["highlights"])
    return f"""<article class="card">
  <div class="card__body">
    <p class="card__eyebrow"><span class="card__index">{project["index"]}</span> {project["org"]}</p>
    <h3 class="card__title"><a href="{href}">{project["title"]}</a></h3>
    <p class="card__roles">{project["roles"]}</p>
    <p class="card__summary">{project["summary"]}</p>
    <div class="highlights">
      <p class="highlights__label">Project highlights</p>
      <ul>{highlights}</ul>
    </div>
    <a class="card__more" href="{href}">View project →</a>
  </div>
  <div class="card__media">{media(project, depth)}</div>
</article>"""


def write_home():
    featured = [p for p in PROJECTS if p["featured"]]
    cards = "\n".join(card(p, 0, f'projects/{p["slug"]}.html') for p in featured)
    more = [p for p in PROJECTS if not p["featured"]][:3]
    more_cards = "\n".join(
        f"""<article class="mini">
      <h3><a href="projects/{p["slug"]}.html">{p["title"]}</a></h3>
      <p>{p["summary"]}</p>
      <p class="card__roles">{p["roles"]}</p>
    </article>"""
        for p in more
    )
    body = f"""<section class="hero">
  <div class="wrap">
    <p class="eyebrow">Portfolio</p>
    <h1>Angela Kang</h1>
    <p class="hero__role">Data science, machine learning, and AI</p>
    <p class="hero__intro">I build statistical models, machine learning systems, and AI applications — from evaluation that matches the real cost of an error, to products people can open and use.</p>
    <div class="hero__actions">
      <a class="btn btn--primary" href="projects.html">View work</a>
      <a class="btn" href="Angela_Kang_DS_Resume.pdf">Data science resume</a>
      <a class="btn" href="Angela_Kang_AI_Resume.pdf">AI engineer resume</a>
    </div>
  </div>
</section>
<section class="section section--line">
  <div class="wrap">
    <div class="section__head">
      <h2 class="section__title">Featured projects</h2>
      <p class="section__note">{len(featured)} of {len(PROJECTS)} projects</p>
    </div>
    <div class="card-grid">{cards}</div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section__head">
      <h2 class="section__title">More projects</h2>
      <a class="section__link" href="projects.html">All work</a>
    </div>
    <div class="mini-grid">{more_cards}</div>
  </div>
</section>
<section class="section section--line">
  <div class="wrap about-grid">
    <div class="about-copy">
      <p class="eyebrow">About</p>
      <h2 class="section__title">Angela Kang</h2>
      <p style="margin-top:1rem;">I’m a master’s student in Applied Data Science at USC, after a B.S. in Statistics and Data Science at UC Santa Barbara. I work across data science, machine learning, and AI engineering: modeling, evaluation, and the applications that put those models in front of people.</p>
      <p><a class="section__link" href="about.html">Full background</a></p>
    </div>
    <div class="meta-list">
      <div>
        <h3>Education</h3>
        <p>University of Southern California<br />M.S. Applied Data Science · GPA 4.0<br />Expected May 2027</p>
      </div>
      <div>
        <h3>Recognition</h3>
        <p>Best Overall Hack, SBHacks XI<br />Best of 60+ teams</p>
      </div>
    </div>
  </div>
</section>"""
    (ROOT / "index.html").write_text(
        page(
            "Angela Kang — Data Science, Machine Learning & AI",
            "Portfolio of Angela Kang: data science, machine learning, and AI projects.",
            0,
            "home",
            body,
        ),
        encoding="utf-8",
    )


def write_projects():
    blocks = []
    for key, title, note in SECTIONS:
        items = [p for p in PROJECTS if p["section"] == key]
        cards = "\n".join(card(p, 0, f'projects/{p["slug"]}.html') for p in items)
        blocks.append(f"""<section class="section section--line">
  <div class="wrap">
    <div class="section__head">
      <h2 class="section__title">{title}</h2>
      <p class="section__note">{len(items)} project{"s" if len(items) != 1 else ""}</p>
    </div>
    <div class="card-grid">{cards}</div>
  </div>
</section>""")
    course = "\n".join(
        f"""<article class="mini">
      <h3><a href="{href}">{name}</a></h3>
      <p>{desc}</p>
    </article>"""
        for name, desc, href in COURSEWORK
    )
    body = f"""<section class="hero">
  <div class="wrap">
    <p class="eyebrow">Work</p>
    <h1>Projects</h1>
    <p class="hero__intro">Applied AI, machine learning, systems, and research work. Each page says what I built and how the result was measured.</p>
  </div>
</section>
{''.join(blocks)}
<section class="section section--line">
  <div class="wrap">
    <div class="section__head">
      <h2 class="section__title">Coursework</h2>
      <p class="section__note">{len(COURSEWORK)} projects</p>
    </div>
    <div class="mini-grid">{course}</div>
  </div>
</section>"""
    (ROOT / "projects.html").write_text(
        page("Work — Angela Kang", "Projects by Angela Kang in data science, machine learning, and AI.", 0, "work", body),
        encoding="utf-8",
    )


def write_about():
    body = """<section class="hero">
  <div class="wrap">
    <p class="eyebrow">About</p>
    <h1>Angela Kang</h1>
    <p class="hero__intro">I work in data science, machine learning, and AI. The through line is careful evaluation: a model, a pipeline, or a product should be judged by the decision it is meant to support.</p>
  </div>
</section>
<section class="section section--line">
  <div class="wrap about-grid">
    <div class="about-copy">
      <h2 class="section__title">Background</h2>
      <p style="margin-top:1rem;">I’m completing an M.S. in Applied Data Science at the University of Southern California, with a 4.0 GPA. Before that I earned a B.S. in Statistics and Data Science at UC Santa Barbara.</p>
      <p>My project work covers imbalanced classification, transfer learning, retrieval-augmented generation, GPU kernels, and from-scratch data systems. I also lead and build product interfaces when the model has to be used by someone else.</p>
      <p>I’m open to data science, machine learning, and AI engineering roles, on-site or remote, and open to relocation from Los Angeles.</p>
      <div class="link-row">
        <a class="btn" href="Angela_Kang_DS_Resume.pdf">Data science resume</a>
        <a class="btn" href="Angela_Kang_AI_Resume.pdf">AI engineer resume</a>
        <a class="btn" href="Angela_Kang_Transcript.pdf">USC transcript</a>
      </div>
    </div>
    <div class="meta-list">
      <div>
        <h3>Education</h3>
        <ul>
          <li>USC, M.S. Applied Data Science<br />GPA 4.0 · Aug 2025 – May 2027</li>
          <li>UCSB, B.S. Statistics &amp; Data Science<br />Sep 2021 – Jun 2025</li>
        </ul>
      </div>
      <div>
        <h3>Recognition</h3>
        <p>SBHacks XI, Best Overall Hack. Led front-end development of My Meowcho, a Chrome extension, with a 4-person team. Best of 60+ teams.</p>
      </div>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section__head">
      <h2 class="section__title">USC coursework</h2>
      <p class="section__note">Transcript · GPA 4.0</p>
    </div>
    <div class="mini-grid">
      <article class="mini"><h3>Fall 2025</h3><p>DSCI 551 Foundations of Data Management · A<br />DSCI 552 Machine Learning for Data Science · A</p></article>
      <article class="mini"><h3>Spring 2026</h3><p>CSCI 585 Database Systems · A<br />DSCI 560 Data Science Professional Practicum · A</p></article>
      <article class="mini"><h3>Fall 2026</h3><p>DSCI 553 Foundations and Applications of Data Mining · A<br />DSCI 554 Data Visualization · A</p></article>
    </div>
  </div>
</section>
<section class="section section--line">
  <div class="wrap">
    <div class="section__head">
      <h2 class="section__title">Skills</h2>
    </div>
    <div class="chips">
      <span class="chip">Python</span><span class="chip">R</span><span class="chip">SQL</span><span class="chip">CUDA</span><span class="chip">C</span>
      <span class="chip">JavaScript</span><span class="chip">React</span><span class="chip">TypeScript</span>
      <span class="chip">scikit-learn</span><span class="chip">XGBoost</span><span class="chip">TensorFlow</span>
      <span class="chip">Pandas</span><span class="chip">SMOTE</span><span class="chip">FastAPI</span>
      <span class="chip">LangChain</span><span class="chip">FAISS</span><span class="chip">MySQL</span>
      <span class="chip">Spark</span><span class="chip">Streamlit</span><span class="chip">Linux</span>
    </div>
  </div>
</section>"""
    (ROOT / "about.html").write_text(
        page("About — Angela Kang", "Background, education, and skills for Angela Kang.", 0, "about", body),
        encoding="utf-8",
    )


def write_project(project: dict):
    facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in project["facts"])
    contrib = []
    for heading, items in project["contributions"]:
        lis = "".join(f"<li>{item}</li>" for item in items)
        contrib.append(f"<h3>{heading}</h3><ul>{lis}</ul>")
    results = "".join(f"<li>{item}</li>" for item in project["results"])
    links = "".join(
        f'<a class="btn" href="{href}">{label}</a>' for label, href in project["links"]
    )
    cover = ""
    if project.get("cover"):
        src = project["cover"]
        cover = f'<figure class="case-media"><img src="{src}" alt="{project.get("cover_alt", project["title"])}" /></figure>'
        if project.get("detail_image"):
            cover += f'<figure class="case-media"><img src="{project["detail_image"]}" alt="{project.get("detail_alt", "")}" /></figure>'
    else:
        cover = f'<div class="case-media">{media(project, 1)}</div>'
    body = f"""<section class="case-hero">
  <div class="wrap">
    <p class="eyebrow">{project["org"]}</p>
    <h1>{project["title"]}</h1>
    <p>{project["summary"]}</p>
    <dl class="facts">{facts}</dl>
    {cover}
  </div>
</section>
<section class="case-body">
  <div class="wrap">
    <h2>Overview</h2>
    <p>{project["overview"]}</p>
    <h2>My contributions</h2>
    {''.join(contrib)}
    <h2>Results</h2>
    <ul>{results}</ul>
    <div class="link-row">{links}<a class="btn" href="../projects.html">All work</a></div>
  </div>
</section>"""
    (ROOT / "projects" / f'{project["slug"]}.html').write_text(
        page(f'{project["title"]} — Angela Kang', project["summary"], 1, "work", body),
        encoding="utf-8",
    )


def main():
    write_home()
    write_projects()
    write_about()
    for project in PROJECTS:
        write_project(project)
    print(f"wrote {3 + len(PROJECTS)} pages")


if __name__ == "__main__":
    main()
