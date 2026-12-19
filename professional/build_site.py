#!/usr/bin/env python3
"""Generate the professional portfolio pages from the project data below."""

import re
from html import escape, unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION = max(int((ROOT / f).stat().st_mtime) for f in ("css/site.css", "js/site.js"))
SITE_URL = "https://angelaykang.github.io/"
NAME = "Angela Kang"
ROLE = "Data Science, Machine Learning &amp; AI"
EMAIL = "angelakang02@gmail.com"
GITHUB = "https://github.com/angelaykang"
LINKEDIN = "https://www.linkedin.com/in/angelaykang/"
INTRO = (
    "I build statistical models and machine learning systems, then judge them by the decision they support. "
    "My experience so far is project work: evaluated models, a live Los Angeles access study, and tools people can open."
)
SHORT_INTRO = "I build models, measure them honestly, and ship the apps that put them in front of people."
MARQUEE = [
    "Machine Learning", "Data Science", "AI Engineering", "Statistical Modeling",
    "RAG &amp; LLM Apps", "Computer Vision", "Imbalanced Data", "GPU Computing",
    "Data Visualization", "Experimental Design", "Data Pipelines", "Full-Stack Prototyping",
]

TROPHY = (
    '<svg class="award__icon" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false">'
    '<path fill="currentColor" d="M18 2h3v3a4 4 0 0 1-3.2 3.92A6 6 0 0 1 13 12.9V16h3v2H8v-2h3v-3.1A6 6 0 0 1 6.2 8.92 '
    '4 4 0 0 1 3 5V2h3V1h12zM6 4H5v1a2 2 0 0 0 1 1.73zm13 0h-1v2.73A2 2 0 0 0 19 5zM8 3v5a4 4 0 0 0 8 0V3zM5 20h14v2H5z"/></svg>'
)
PLAY = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false"><path fill="currentColor" d="M8 5.14v13.72L19 12z"/></svg>'

SECTIONS = [
    ("ml", "Machine learning", "Modeling and evaluation on imbalanced, visual, and text data."),
    ("research", "Research methods", "Designed experiments and statistical inference."),
    ("applied", "Applied AI &amp; products", "Deployed apps, product work, and interactive visualization."),
    ("systems", "Systems &amp; data", "GPU kernels, a from-scratch query engine, and developer tooling."),
    ("coursework", "Coursework", "Graduate and undergraduate course projects, each with its own repository."),
]
FEATURED_SLUGS = ["aps-failure", "la-walk-access", "jute-pest", "learning-paradigms"]
SHIPPED_SLUGS = ["hangout", "scout", "pdf-chat"]

PROJECTS = [
    # ------------------------------------------------------------ applied
    {
        "slug": "scout",
        "section": "applied",
        "org": "3-person team",
        "title": "Scout",
        "roles": "Product Lead · React · React Native · FastAPI",
        "summary": "A web and Android platform that catches client requests that fall outside a freelancer’s contract, while the conversation is still happening.",
        "highlights": ["Product lead on a 3-person team", "Web app + Android app", "RAG over contract clauses", "GPT-4o-mini scope check"],
        "cover": "assets/scout-chat.jpg",
        "cover_alt": "Scout chat on a phone: project threads, an in-progress change order, and a private scope tip",
        "fit": "contain",
        "stat": ("Scope Guardian", "Scope creep", "Flagged in the chat, before the extra work is done."),
        "spec": [("Role", "Product Lead"), ("Team", "3 people"), ("Platforms", "Web, Android"), ("Model", "GPT-4o-mini"), ("Retrieval", "ChromaDB")],
        "stack": ["React (Vite)", "React Native", "FastAPI", "WebSocket", "ChromaDB", "GPT-4o-mini"],
        "overview": [
            "Freelancers lose money to scope creep: a client slips an extra request into the chat, and the freelancer does it before anyone checks the contract.",
            "Scout watches the project conversation and, for each message, checks it against the signed scope. When a request falls outside it, the freelancer gets an alert and a change order instead of unpaid work.",
        ],
        "contrib_note": "Product Lead · Front end · UX",
        "blocks": [
            {
                "title": "Product &amp; UX",
                "subtitle": "Main screens, end to end",
                "bullets": [
                    "Led the product as Product Lead on a 3-person team, deciding what the first version had to do.",
                    "Designed the UX and the high-fidelity mockups for all major screens.",
                ],
            },
            {
                "title": "Web and Android apps",
                "bullets": [
                    "Built the React (Vite) web app and the React Native Android app.",
                    "Implemented real-time WebSocket chat, the project dashboard, and conversational onboarding.",
                ],
            },
            {
                "title": "Scope Guardian",
                "subtitle": "Alert and change-order interface",
                "intro": "Built the alert and change-order UI on top of the team’s retrieval pipeline. Each message goes through the same short chain:",
                "flow": [
                    ("Message", "A client message arrives in the project chat."),
                    ("Retrieve", "The 3 most relevant contract clauses are pulled from ChromaDB."),
                    ("Judge", "GPT-4o-mini decides whether the request is out of scope."),
                    ("Act", "The freelancer sees an alert and can raise a change order."),
                ],
                "media": [("assets/scout-scope.jpg", "Scout chat showing a private scope tip after a client message", "Private scope tip in the project chat.")],
            },
        ],
        "results": [
            ("A working web and Android flow, from onboarding through chat to scope alerts tied to the contract", "Product"),
        ],
        "links": [("Team GitHub", "https://github.com/dylanachen/Scout")],
    },
    {
        "slug": "la-walk-access",
        "section": "applied",
        "featured": True,
        "org": "Independent project · 3-person team",
        "title": "Beyond the Nearest Store",
        "roles": "Paper Lead · React · deck.gl · OSMnx",
        "summary": "A Los Angeles dashboard that separates supermarket access from convenience-store access, block group by block group.",
        "highlights": [
            ("60.3% walk to a supermarket in 15 min", "https://dsci-554.github.io/project-20263-team-13/"),
            "2,669 LA block groups",
            ("Live demo and demo video", "https://youtu.be/fQcOdxvJvFk"),
        ],
        "cover": "assets/la-walk-live.jpg",
        "cover_alt": "Los Angeles dashboard: walk time to the nearest supermarket, by block group, with a 60.3% headline figure",
        "spec": [("Role", "Paper lead; demo scaffold"), ("Team", "Angela Kang, Evelyn Su, HsiangYu Tsai"), ("Data", "2,669 LA block groups"), ("Context", "Independent project")],
        "stack": ["React", "Vite", "deck.gl", "OSMnx", "OpenStreetMap", "US Census TIGER"],
        "video": ("fQcOdxvJvFk", "Beyond the Nearest Store — demo video"),
        "overview": [
            "Public food-access maps often report supermarket reach alone. A block group can look well served because a corner store is close, even when a supermarket is a long walk away.",
            "This project maps walk time on the street network to both the nearest supermarket and the nearest convenience store, then shows who can reach only a convenience store.",
        ],
        "contrib_note": "Paper lead · Demo scaffold",
        "blocks": [
            {
                "title": "Paper",
                "subtitle": "Team lead for the write-up",
                "bullets": [
                    "Wrote the full draft: abstract, introduction, related work, data, design and implementation, results, and conclusion.",
                    "Framed the store-type gap and the 15-versus-30-minute walk bands with the team.",
                ],
            },
            {
                "title": "Interactive demo",
                "subtitle": "React, Vite, and deck.gl",
                "bullets": [
                    "Started the app: the first reachability choropleths, the control panel, data loading, and early store and route layers.",
                    "Helped outline the video storyboard and checked the slides against the paper and the live demo.",
                ],
                "media": [("assets/la-walk-access-detail.jpg", "Store-access view of the Los Angeles dashboard", "Challenge 2: who reaches only a convenience store.")],
            },
        ],
        "results": [
            ("60.3% of routed residents can walk to a supermarket within 15 minutes; 32.5% need 15–30 minutes", "Finding"),
            ("At a 15-minute cutoff, 20.5% of residents reach only a convenience store; at 30 minutes, 4.3%", "Finding"),
            ("Live demo, demo video, and project paper", "Deliverable"),
        ],
        "links": [("Live demo", "https://dsci-554.github.io/project-20263-team-13/"), ("Demo video", "https://youtu.be/fQcOdxvJvFk")],
    },
    {
        "slug": "hangout",
        "section": "applied",
        "org": "Independent product",
        "title": "Hangout",
        "roles": "Designer &amp; Engineer · Expo · Cloudflare Workers",
        "summary": "A booking app where guests reserve time without an account, and hosts accept or decline against their Google Calendar.",
        "highlights": [("Live web app", "https://hangout-3h7.pages.dev"), "Google OAuth + Calendar", "Guests never need an account", "iOS, Android, and web"],
        "cover": "assets/hangout-signin.jpg",
        "cover_alt": "Hangout sign-in screen explaining exactly what the app reads from a Google account",
        "spec": [("Role", "Designer and engineer"), ("Client", "Expo — iOS, Android, web"), ("Backend", "Cloudflare Worker"), ("Integrations", "Google Calendar, Gmail"), ("Status", "Live")],
        "stack": ["Expo", "React Native", "Cloudflare Workers", "Google OAuth", "Google Calendar API", "Gmail API"],
        "overview": [
            "Hangout lets a host share one booking link. A guest picks a time without creating an account, the host accepts or declines, and an accepted booking can write a Google Calendar event.",
            "The sign-in screen states exactly what the app uses: the host’s name and email, free/busy times only, and calendar writes only after the host accepts.",
        ],
        "contrib_note": "Design · Front end · Back end",
        "blocks": [
            {
                "title": "Product",
                "bullets": [
                    "Built the guest booking flow, the host inbox, and temporary chat rooms.",
                    "Guests book without accounts. Hosts connect Google for free/busy, then accept or decline.",
                ],
            },
            {
                "title": "Systems",
                "bullets": [
                    "Expo app backed by a Cloudflare Worker API with Google OAuth.",
                    "Optional accept/decline email to the guest, sent from the host’s Gmail.",
                    "Deployed web booking, so a guest can open an ordinary link.",
                ],
            },
        ],
        "results": [("The web app is live, including Google sign-in and calendar free/busy for the host account (JS app — enable JavaScript to open the demo)", "Shipped")],
        "links": [("Live web app", "https://hangout-3h7.pages.dev"), ("GitHub", "https://github.com/angelaykang/hangoutapp")],
    },
    {
        "slug": "ai-group-chat",
        "section": "applied",
        "org": "Applied AI",
        "title": "AI Group Chat",
        "roles": "Full-stack · FastAPI · MySQL · WebSocket · Llama 3",
        "summary": "A real-time group chat where an LLM assistant joins the room and answers questions for everyone in it.",
        "highlights": ["Local Llama 3 or hosted API, by config", "JWT auth, MySQL storage", "Real-time WebSocket chat", "Android Trusted Web Activity"],
        "stat": ("Applied AI", "One room", "People and a model share the same conversation."),
        "spec": [("Role", "Full-stack"), ("Backend", "FastAPI, MySQL, SQLAlchemy"), ("Realtime", "WebSocket"), ("Model", "Any OpenAI-compatible endpoint"), ("Platforms", "Web, Android (TWA)")],
        "stack": ["FastAPI", "MySQL", "SQLAlchemy", "JWT", "WebSocket", "llama.cpp / vLLM", "Llama 3 8B", "Android TWA"],
        "overview": [
            "The assistant sits in the group chat and answers questions for the whole room, rather than in a private side panel.",
            "Messages are stored in MySQL behind JWT login. The bot calls any OpenAI-compatible endpoint, so the same app runs on a self-hosted model or a hosted API.",
        ],
        "contrib_note": "Full-stack",
        "blocks": [
            {
                "title": "Real-time application",
                "bullets": [
                    "Built the FastAPI backend with JWT registration and login, and the MySQL schema for users and messages.",
                    "Pushed messages to every client over WebSocket; the browser UI is plain HTML, CSS, and JavaScript served by the API.",
                ],
            },
            {
                "title": "Model integration",
                "subtitle": "Local or hosted by configuration",
                "bullets": [
                    "Connected the assistant to any OpenAI-compatible endpoint through <code>LLM_API_BASE</code>, <code>LLM_MODEL</code>, and <code>LLM_API_KEY</code>.",
                    "Runs on Llama 3 8B served locally by llama.cpp or vLLM, or on a hosted API, with no code change.",
                ],
            },
            {
                "title": "Android",
                "bullets": ["Packaged the deployed site as an Android Trusted Web Activity, with Digital Asset Links verification."],
            },
        ],
        "results": [("Switching between a local model and a hosted API is a configuration change", "Design")],
        "links": [("GitHub", "https://github.com/angelaykang/ai-group-chat")],
    },
    # ------------------------------------------------------------- ml
    {
        "slug": "aps-failure",
        "section": "ml",
        "featured": True,
        "org": "Predictive maintenance",
        "title": "APS Failure Prediction",
        "roles": "Python · XGBoost · SMOTE · scikit-learn",
        "summary": "Predicts truck air-pressure-system failures when only 1.67% of records are failures and a miss costs 50 times a false alarm.",
        "highlights": ["Missed failures: 106 → 66 (−38%)", "Recall 82%; cost metric −37%"],
        "stat": ("Missed failures", "106 → 66", "XGBoost + SMOTE versus the baseline Random Forest."),
        "spec": [("Role", "Modeling and evaluation"), ("Data", "60,000 train · 16,000 test"), ("Features", "170 sensors"), ("Positives", "1.67%"), ("Best model", "XGBoost + SMOTE")],
        "stack": ["Python", "scikit-learn", "XGBoost", "imbalanced-learn", "SMOTE", "Pandas"],
        "overview": [
            "On this Scania truck dataset, accuracy is misleading: a model that never predicts a failure is still right about 98% of the time. A missed failure costs 50 times a false alarm, so the evaluation follows false negatives, recall, and the dataset’s cost metric.",
        ],
        "contrib_note": "Modeling · Evaluation",
        "blocks": [
            {
                "title": "Preprocessing",
                "bullets": [
                    "Median imputation for missing sensor values, which is robust to the heavy outliers in this data.",
                    "Screened features by coefficient of variation, with correlation and box-plot analysis.",
                ],
            },
            {
                "title": "Imbalance without leakage",
                "bullets": [
                    "Compared Random Forest (plain and class-weighted) and XGBoost (plain and SMOTE).",
                    "Kept SMOTE and imputation inside the training folds with an <code>imblearn</code> pipeline, so cross-validation scores are not inflated by synthetic test points.",
                    "Tuned XGBoost’s L1 regularization by 5-fold grid search.",
                ],
            },
            {
                "title": "Model comparison",
                "subtitle": "16,000-record test set",
                "table": {
                    "head": ["Model", "Accuracy", "AUC", "False neg.", "False pos."],
                    "num": [1, 2, 3, 4],
                    "rows": [
                        ["Random Forest", "99.24%", "0.9928", "106", "15"],
                        ["Random Forest (balanced)", "98.91%", "0.9919", "160", "14"],
                        ["XGBoost", "99.22%", "0.9922", "98", "26"],
                        ["XGBoost + SMOTE", "99.31%", "0.9946", "66", "45"],
                    ],
                    "best": 3,
                },
                "note": "Trading 30 extra false alarms for 40 fewer missed failures is the right call when a miss costs 50 times as much.",
            },
        ],
        "results": [
            ("Missed failures cut 38%, from 106 to 66, versus the baseline Random Forest", "Metric"),
            ("Recall rose to 82%, and the dataset’s cost metric fell by 37%", "Metric"),
            ("Test AUC 0.9946", "Metric"),
        ],
        "links": [("GitHub", "https://github.com/angelaykang/aps-failure-prediction")],
    },
    {
        "slug": "pdf-chat",
        "section": "ml",
        "org": "Applied AI · 3-person team",
        "title": "PDF Chat",
        "roles": "LangChain · FAISS · RAG · llama.cpp",
        "summary": "A document chatbot that answers questions about long technical manuals, with a hosted model or fully offline.",
        "highlights": ["Same pipeline, two backends", "Offline: 4-bit Qwen 2.5 3B", "Chat memory for follow-ups"],
        "stat": ("Retrieval-augmented generation", "Online or offline", "Answers grounded in the uploaded manuals."),
        "spec": [("Role", "Core application"), ("Team", "3 people"), ("Retrieval", "FAISS, top 12 chunks"), ("Online", "OpenAI"), ("Offline", "Qwen 2.5 3B, 4-bit GGUF")],
        "stack": ["LangChain", "FAISS", "PyPDF2", "sentence-transformers", "llama-cpp-python", "OpenAI"],
        "overview": [
            "Long technical manuals are hard to search. The app reads the PDFs once, indexes them, and answers natural-language questions from the retrieved passages — with an option to run entirely on a laptop with no API costs.",
        ],
        "contrib_note": "Core application",
        "blocks": [
            {
                "title": "Retrieval pipeline",
                "intro": "Wrote the core application for the team. Every question runs through the same pipeline:",
                "flow": [
                    ("Extract", "PyPDF2 pulls text from each PDF."),
                    ("Chunk", "500-character chunks with 50 characters of overlap."),
                    ("Embed", "OpenAI or all-MiniLM-L6-v2 vectors, indexed in FAISS."),
                    ("Retrieve", "The 12 most similar chunks for the question."),
                    ("Answer", "The model answers from those chunks, with chat memory."),
                ],
            },
            {
                "title": "Two swappable backends",
                "bullets": [
                    "<strong>OpenAI:</strong> OpenAI embeddings and gpt-4o-mini.",
                    "<strong>Offline:</strong> sentence-transformers embeddings and Qwen 2.5 3B Instruct (Q4_K_M, about 2 GB) through llama.cpp.",
                    "A <code>--sources</code> flag prints the chunks each answer came from.",
                ],
            },
        ],
        "results": [("The same retrieval pipeline runs with a hosted model or entirely offline", "Design")],
        "links": [("GitHub", "https://github.com/angelaykang/pdf-chat")],
    },
    {
        "slug": "jute-pest",
        "section": "ml",
        "featured": True,
        "org": "Computer vision",
        "title": "Jute Pest Classification",
        "roles": "TensorFlow · Keras · Transfer learning",
        "summary": "Classifies 17 jute pest species from about 6,800 images, a task that normally needs a field expert.",
        "highlights": ["DenseNet201: 96.6% test accuracy", "F1 0.97 · AUC 0.999", "Next best: 83.1% (VGG16)"],
        "cover": "assets/jute-models.png",
        "cover_alt": "Accuracy, precision, recall, and F1 across five CNN models",
        "fit": "contain",
        "spec": [("Role", "Model comparison"), ("Images", "~6,800 (5,161 / 1,282 / 379)"), ("Classes", "17 species"), ("Best model", "DenseNet201")],
        "stack": ["TensorFlow 2.10", "Keras", "ImageNet weights", "Mixed precision", "CUDA 11.2"],
        "overview": [
            "Jute is an important fibre crop, and early pest identification decides whether treatment works. The project tests which ImageNet-pretrained network transfers best to insect photographs.",
        ],
        "contrib_note": "Benchmark design · Training · Evaluation",
        "blocks": [
            {
                "title": "Controlled benchmark",
                "bullets": [
                    "Trained ResNet50, ResNet101, EfficientNetB0, VGG16, and DenseNet201 with a frozen backbone and the same head: global pooling, batch norm, dropout 0.2, a 256-unit L2-regularized dense layer, and a 17-way softmax.",
                    "Used the same augmentation, early stopping, checkpointing, and mixed-precision GPU training for every model.",
                ],
            },
            {
                "title": "Results",
                "subtitle": "379-image test set",
                "table": {
                    "head": ["Model", "Test accuracy", "F1", "AUC"],
                    "num": [1, 2, 3],
                    "rows": [
                        ["DenseNet201", "96.6%", "0.97", "0.999"],
                        ["VGG16", "83.1%", "0.82", "0.986"],
                        ["ResNet50", "25.3%", "0.21", "0.820"],
                        ["ResNet101", "25.1%", "0.25", "0.779"],
                        ["EfficientNetB0", "8.4%", "0.02", "0.592"],
                    ],
                    "best": 0,
                },
                "media": [("assets/jute-confusion.jpg", "DenseNet201 confusion matrix on the jute pest test set", "DenseNet201 confusion matrix, 17 classes.")],
                "note": "With frozen backbones, the ResNets and EfficientNet transferred poorly to insect images; fine-tuning the later layers is the obvious next test.",
            },
        ],
        "results": [("DenseNet201 reached 96.6% test accuracy and F1 0.97, versus 83.1% for the next best model", "Metric")],
        "links": [("GitHub", "https://github.com/angelaykang/jute-pest-classification")],
    },
    {
        "slug": "reddit",
        "section": "ml",
        "org": "NLP · 3-person team",
        "title": "Reddit Topic Clustering",
        "roles": "Python · gensim · MySQL · scikit-learn",
        "summary": "A scheduled pipeline that collects career-subreddit posts, then compares document embeddings by how well they cluster.",
        "highlights": ["Word2Vec bins: silhouette 0.31", "Doc2Vec: silhouette 0.13", "~5,000 posts, 4 subreddits"],
        "cover": "assets/reddit-clusters.jpg",
        "cover_alt": "Two-dimensional PCA view of Reddit post clusters",
        "fit": "contain",
        "spec": [("Role", "Pipeline and Doc2Vec experiments"), ("Team", "Dylan Chen, Angela Kang, Vincent-Daniel Yun"), ("Sources", "4 tech-career subreddits"), ("Store", "MySQL"), ("Eval", "Cosine silhouette, KMeans")],
        "stack": ["Python", "BeautifulSoup", "MySQL", "gensim", "scikit-learn", "Tesseract OCR"],
        "overview": [
            "The team pipeline collects posts from r/datasciencecareers, r/datasciencejobs, r/cscareerquestions, and r/experienceddevs, cleans the text, stores it in MySQL, and refreshes on a schedule.",
            "An interactive mode embeds a typed query, matches it to the nearest cluster, and prints that cluster’s keywords and representative posts.",
        ],
        "contrib_note": "Embedding experiments",
        "blocks": [
            {
                "title": "Embedding comparison",
                "bullets": [
                    "Ran the Doc2Vec experiments at 3 vector sizes (50, 100, 200).",
                    "Compared them with Word2Vec “bag-of-bins” vectors, where word vectors are clustered into semantic bins and each post becomes a bin-frequency vector.",
                    "Clustered with L2 normalization and KMeans, choosing K by silhouette search, and reported Davies–Bouldin and Calinski–Harabasz scores alongside.",
                ],
            },
        ],
        "results": [("Word2Vec bins clustered best, with a silhouette of 0.31 versus 0.13 for Doc2Vec", "Metric")],
        "links": [("Pipeline", "https://github.com/angelaykang/reddit_forum_analysis"), ("Embeddings", "https://github.com/angelaykang/reddit-embeddings")],
    },
    {
        "slug": "learning-paradigms",
        "section": "ml",
        "featured": True,
        "org": "Machine learning",
        "title": "Supervised to Active Learning",
        "roles": "scikit-learn · SVM · Clustering",
        "summary": "Measures how many labels a tumor classifier really needs, across supervised, semi-supervised, unsupervised, and active learning.",
        "highlights": ["Half the labels: 96.2% test accuracy", "Fully supervised: 96.7%", "Active beats random sampling"],
        "stat": ("Label efficiency", "96.2%", "Self-training with half the labels, versus 96.7% fully supervised."),
        "spec": [("Role", "Experiments"), ("Data", "569 tumors, 30 features"), ("Second set", "1,372 banknotes"), ("Runs", "30 Monte Carlo"), ("Methods", "L1-SVM, self-training, k-means, spectral")],
        "stack": ["scikit-learn", "Linear SVM (L1)", "k-means", "Spectral clustering", "Monte Carlo"],
        "overview": ["Labels are the expensive part of medical data. The study asks how much accuracy each learning setup keeps as labels are taken away."],
        "contrib_note": "Experiment design · Analysis",
        "blocks": [
            {
                "title": "Four paradigms on one dataset",
                "bullets": [
                    "<strong>Supervised:</strong> L1-penalized linear SVM with C tuned by 5-fold cross-validation.",
                    "<strong>Semi-supervised:</strong> start from 50% of the labels and self-train, adding one point at a time.",
                    "<strong>Unsupervised:</strong> k-means and RBF spectral clustering, with clusters labeled from nearby points.",
                    "Averaged accuracy, precision, recall, F1, and AUC over 30 Monte Carlo splits.",
                ],
            },
            {
                "title": "Active learning",
                "bullets": ["On banknote data, labeled the points nearest the SVM margin and compared the learning curve with random sampling."],
            },
        ],
        "results": [
            ("Self-training with half the labels reached 96.2% test accuracy, versus 96.7% fully supervised", "Metric"),
            ("Active learning reached lower error than random sampling with fewer labels", "Finding"),
        ],
        "links": [("GitHub", "https://github.com/angelaykang/breast-cancer-learning-methods")],
    },
    # --------------------------------------------------------- systems
    {
        "slug": "cuda",
        "section": "systems",
        "org": "GPU computing",
        "title": "CUDA Matrix Multiply &amp; Convolution",
        "roles": "C · CUDA · cuBLAS · Python ctypes",
        "summary": "Matrix multiply written four ways, plus 2D image convolution, with the kernels callable from Python.",
        "highlights": ["2048×2048: 19.5 ms tiled CUDA", "58 s on one CPU thread", "cuBLAS: 2.3 ms"],
        "stat": ("2048 × 2048 multiply · RTX 3060", "19.5 ms", "Shared-memory tiled kernel, versus 58 s on one CPU thread."),
        "spec": [("Role", "Kernels and bindings"), ("Hardware", "NVIDIA RTX 3060"), ("Variants", "CPU, naive, tiled, cuBLAS"), ("Interface", "Shared library + ctypes")],
        "stack": ["C", "CUDA", "cuBLAS", "NVCC", "Python", "NumPy", "ctypes"],
        "overview": ["The project measures how GPU memory strategy changes speed, then exposes the kernels to ordinary Python and NumPy code."],
        "contrib_note": "Kernels · Benchmarks · Bindings",
        "blocks": [
            {
                "title": "Matrix multiply, four ways",
                "flow": [
                    ("CPU", "Single-threaded C baseline."),
                    ("Naive CUDA", "One thread per output element, global memory only."),
                    ("Tiled CUDA", "Shared-memory tiles cut global-memory reads."),
                    ("cuBLAS", "The vendor library as the ceiling."),
                ],
            },
            {
                "title": "Convolution and Python bindings",
                "bullets": [
                    "Wrote 2D image convolution on CPU and GPU with Sobel, Gaussian, sharpen, and Laplacian filters on PGM test images.",
                    "Compiled the kernels into a shared library and called them from Python with NumPy arrays.",
                    "Benchmarked every variant at 512, 1024, and 2048.",
                ],
            },
        ],
        "results": [
            ("Tiled kernel: 2048×2048 multiply in 19.5 ms, versus 58 s on one CPU thread", "Benchmark"),
            ("cuBLAS: the same multiply in 2.3 ms", "Benchmark"),
        ],
        "links": [("GitHub", "https://github.com/angelaykang/cuda-matrix-convolution")],
    },
    {
        "slug": "covid-sql",
        "section": "systems",
        "org": "Data systems",
        "title": "COVID Custom SQL Engine",
        "roles": "Python (no pandas) · Streamlit · Plotly",
        "summary": "Core database operations built from scratch, then run on a 333,420-row COVID dataset behind a live dashboard.",
        "highlights": [("Live Streamlit dashboard", "https://covid-custom-sql-engine.streamlit.app/"), "333,420 rows", "No pandas, no SQL engine"],
        "stat": ("Custom column store", "333K rows", "Filter, project, group, and hash-join, written from scratch."),
        "spec": [("Role", "Engine and dashboard"), ("Operations", "Parse, filter, project, group, join"), ("Data", "333,420 rows"), ("Deploy", "Streamlit Cloud")],
        "stack": ["Python", "Streamlit", "Plotly", "Hash join", "Our World in Data"],
        "overview": ["Built to understand how a SQL engine works: every operation is written by hand on a custom column-based table, then used to power a real dashboard."],
        "contrib_note": "Engine · Dashboard",
        "blocks": [
            {
                "title": "The engine",
                "flow": [
                    ("Parse", "Character-by-character CSV state machine with quoting and type coercion."),
                    ("Filter", "WHERE as a boolean mask, O(n)."),
                    ("Project", "SELECT a column subset, O(n × k)."),
                    ("Group", "Hash-based GROUP BY with aggregates."),
                    ("Join", "Hash join, O(n + m)."),
                ],
            },
            {
                "title": "Dashboard",
                "bullets": [
                    "Joined Our World in Data COVID records with country metadata through the engine’s own hash join.",
                    "Deployed a Streamlit dashboard of cases, deaths, and vaccination trends, with country and date filters and execution timing.",
                ],
            },
        ],
        "results": [("The dashboard is deployed and every query runs on the custom engine (live demo may take ~30s to wake on Streamlit Cloud)", "Shipped")],
        "links": [("Live demo", "https://covid-custom-sql-engine.streamlit.app/"), ("GitHub", "https://github.com/angelaykang/covid-custom-sql-engine")],
    },
    {
        "slug": "repo-inspector",
        "section": "systems",
        "org": "Developer tools",
        "title": "Repository Inspector",
        "roles": "TypeScript · CLI · MCP",
        "summary": "A Git review tool with one pipeline behind a command line and an MCP adapter for coding agents.",
        "highlights": ["Validation runs without a shell", "Tests grew from 1 to 11"],
        "stat": ("Hybrid interface", "CLI + MCP", "One review pipeline, two surfaces, the same result."),
        "spec": [("Role", "Investigation and fixes"), ("Language", "TypeScript"), ("Surfaces", "CLI and MCP"), ("Tests", "1 → 11")],
        "stack": ["TypeScript", "Node.js", "Git", "Model Context Protocol"],
        "overview": [
            "The tool inspects changes in a local Git repository, runs optional validation commands, and writes a Markdown or JSON report — for developers at a terminal and for AI agents over MCP.",
            "I chose a hybrid design: a shared review core, CLI-first for developers, and MCP as a thin adapter, so both surfaces stay behaviorally identical.",
        ],
        "contrib_note": "Investigation · Fixes · Tests",
        "blocks": [
            {
                "title": "Correctness and safety",
                "bullets": [
                    "Fixed an MCP path field that was always undefined, and normalized tool inputs to snake_case.",
                    "Stopped validation commands from running through a shell: program and arguments only.",
                    "Parsed Git renames, and stopped assuming the default branch is <code>main</code>.",
                ],
            },
            {
                "title": "Output and tests",
                "bullets": ["Made Markdown and JSON output follow the requested format, and grew the test suite from 1 to 11."],
            },
        ],
        "results": [("The CLI and the MCP adapter share one review pipeline, so both return the same result", "Design")],
        "links": [("GitHub", "https://github.com/angelaykang/repo-inspector-assessment")],
    },
    # -------------------------------------------------------- research
    {
        "slug": "paper-airplane",
        "section": "research",
        "org": "Experimental design",
        "title": "Paper Airplane Experiment",
        "roles": "R · RCBD · ANOVA · Tukey HSD",
        "summary": "A randomized complete block experiment on whether paperclip placement changes how far a paper airplane flies.",
        "highlights": ["ANOVA: F = 31.8, p &lt; 0.001", "Middle clip: +27.8 in.", "Rear clip: −25.6 in."],
        "stat": ("Randomized complete block design", "F = 31.8", "Placement changed flight distance, p &lt; 0.001."),
        "spec": [("Role", "Design and analysis"), ("Design", "30 airplanes × 4 placements"), ("Power", "80% with 30 blocks"), ("Tools", "R")],
        "stack": ["R", "Power analysis", "ANOVA", "Tukey HSD"],
        "overview": ["Each airplane is its own block, flown with no clip and with clips at the front, middle, and rear, so differences between planes don’t hide the effect of the clip."],
        "contrib_note": "Design · Analysis",
        "blocks": [
            {
                "title": "Design",
                "bullets": [
                    "Designed and ran the randomized complete block experiment: 30 airplanes × 4 paperclip placements.",
                    "Used a power analysis to confirm that 30 blocks gave 80% power.",
                ],
            },
            {
                "title": "Analysis",
                "bullets": ["Fit a two-way ANOVA with block, then compared placements pairwise with Tukey HSD."],
            },
        ],
        "results": [
            ("ANOVA showed placement mattered (F = 31.8, p &lt; 0.001)", "Inference"),
            ("A middle clip flew 27.8 inches farther than the control; a rear clip flew 25.6 inches shorter", "Inference"),
        ],
        "links": [("GitHub", "https://github.com/angelaykang/paper-airplane-experiment-rcbd")],
    },
    # ------------------------------------------------------ coursework
    {
        "slug": "career-chatbot-data", "section": "coursework", "org": "Independent project · 3-person team",
        "title": "Career Chatbot Data", "roles": "Greenhouse API · RemoteOK · OCR",
        "summary": "Collects pay ranges, job listings, and parsed resumes for a career chatbot.",
        "highlights": ["Three sources: pay, listings, resumes", "pdfplumber, with OCR for scans"],
        "stack": ["Python", "BeautifulSoup", "Greenhouse API", "pdfplumber", "pytesseract", "Pandas"],
        "spec": [("Role", "Team lab"), ("Team", "Dylan Chen, Angela Kang, Vincent-Daniel Yun"), ("Structured", "Greenhouse Job Board API"), ("Documents", "pdfplumber, pytesseract")],
        "overview": ["The lab gathers the data a career chatbot would need: company pay, listing text, and resume content."],
        "blocks": [{"title": "Collection", "bullets": ["Pulled company pay ranges from the Greenhouse Job Board API.", "Collected RemoteOK listings and parsed PDF resumes, falling back to OCR for scanned files."]}],
        "results": [("The three sources feed one career-chatbot dataset", "Deliverable")],
        "links": [("GitHub", "https://github.com/angelaykang/pylovers_lab2")],
    },
    {
        "slug": "cnbc-scraper", "section": "coursework", "org": "Independent project",
        "title": "CNBC News Scraper", "roles": "Selenium · BeautifulSoup · Ubuntu",
        "summary": "Scrapes CNBC world news on an Ubuntu VM and parses the pages into market and news tables.",
        "highlights": ["Selenium for the live pages", "BeautifulSoup into CSV"],
        "stack": ["Python", "Selenium", "BeautifulSoup", "Ubuntu"],
        "spec": [("Role", "Collection"), ("Tools", "Selenium, BeautifulSoup"), ("System", "Ubuntu VM"), ("Output", "Market and news CSVs")],
        "overview": ["The lab collects CNBC world news pages and turns the HTML into tables."],
        "blocks": [{"title": "Collection", "bullets": ["Scraped the pages with Selenium on Ubuntu, then parsed the HTML with BeautifulSoup."]}],
        "results": [("Market and news data written to CSV", "Deliverable")],
        "links": [("GitHub", "https://github.com/angelaykang/DSCI560-Lab1")],
    },
    {
        "slug": "time-series", "section": "coursework", "org": "Machine learning",
        "title": "Time-Series Activity Classification", "roles": "Python · RFE · Naive Bayes",
        "summary": "Classifies wearable-sensor activities after extracting statistical features from the AReM time series.",
        "highlights": ["Bending vs. rest, and all activities", "RFE, L1 logistic, Naive Bayes"],
        "stack": ["Python", "scikit-learn", "RFE", "Naive Bayes"],
        "spec": [("Role", "Modeling"), ("Data", "AReM sensor series"), ("Tasks", "Binary and multi-class"), ("Methods", "RFE, logistic regression, Naive Bayes")],
        "overview": ["AReM records activities such as bending, cycling, sitting, and walking as multivariate sensor time series."],
        "blocks": [{"title": "Pipeline", "bullets": ["Extracted statistical features from each series, including mean, spread, and quartiles.", "Compared recursive feature elimination, L1 logistic regression, and Naive Bayes."]}],
        "results": [("Covers bending-versus-rest and full multi-class activity prediction", "Scope")],
        "links": [("GitHub", "https://github.com/angelaykang/time-series-activity-classification")],
    },
    {
        "slug": "anuran", "section": "coursework", "org": "Machine learning",
        "title": "Anuran Classification", "roles": "SVM · MFCC · Multi-label",
        "summary": "Classifies frog family, genus, and species from 22 MFCC features on 7,195 call syllables.",
        "highlights": ["4 families, 8 genera, 10 species", "SVM, k-means, SMOTE"],
        "stack": ["Python", "scikit-learn", "SVM", "SMOTE"],
        "spec": [("Role", "Modeling"), ("Samples", "7,195 syllables"), ("Features", "22 MFCCs"), ("Labels", "Family, genus, species")],
        "overview": ["Multi-class, multi-label classification of anuran calls from acoustic features."],
        "blocks": [{"title": "Models", "bullets": ["Used SVMs with RBF and L1 penalties, plus k-means and SMOTE for the imbalanced labels.", "Evaluated multi-label predictions with exact match and Hamming score."]}],
        "results": [("10 species across 4 families, predicted jointly", "Scope")],
        "links": [("GitHub", "https://github.com/angelaykang/anuran-classification-svm")],
    },
    {
        "slug": "medical-trees", "section": "coursework", "org": "Machine learning",
        "title": "Medical Diagnosis Trees", "roles": "Decision trees · LASSO · XGBoost",
        "summary": "Readable diagnosis rules from decision trees, plus a regression comparison on community crime data.",
        "highlights": ["Pruned trees, extracted rules", "Ridge, LASSO, PCR, XGBoost"],
        "stack": ["Python", "scikit-learn", "XGBoost"],
        "spec": [("Role", "Modeling"), ("Diagnosis", "Acute inflammation"), ("Regression", "Communities and Crime"), ("Methods", "Trees, LASSO, Ridge, PCR, XGBoost")],
        "overview": ["One part predicts inflammation and nephritis from symptoms. The other compares regression methods for crime rate."],
        "blocks": [{"title": "Analysis", "bullets": ["Fit decision trees, pruned them, and extracted readable rules.", "Compared linear regression, Ridge, LASSO, principal component regression, and XGBoost."]}],
        "results": [("Diagnosis model stays interpretable through the tree and its rules", "Design")],
        "links": [("GitHub", "https://github.com/angelaykang/medical-diagnosis-decision-trees")],
    },
    {
        "slug": "student-performance", "section": "coursework", "org": "Machine learning",
        "title": "Student Performance", "roles": "PCA · Ridge · Lasso",
        "summary": "Predicts final math grades for 395 students after exploratory analysis and PCA.",
        "highlights": ["UCI Student Performance, math", "Linear, Ridge, Lasso"],
        "cover": "assets/student-pca.jpg", "cover_alt": "PCA projection of student features colored by final grade", "fit": "contain",
        "stack": ["Python", "scikit-learn", "PCA"],
        "spec": [("Role", "Modeling"), ("Students", "395"), ("Target", "Final grade (G3)"), ("Methods", "PCA, linear, Ridge, Lasso")],
        "overview": ["Predicts final grade from demographic, social, and academic features."],
        "blocks": [{"title": "Study", "bullets": ["Ran exploratory analysis and PCA, then compared linear, Ridge, and Lasso regression."]}],
        "results": [("The PCA view shows how standardized features separate by final grade", "Finding")],
        "links": [("GitHub", "https://github.com/angelaykang/student-performance-prediction")],
    },
    {
        "slug": "vertebral", "section": "coursework", "org": "Machine learning",
        "title": "Vertebral Column Classification", "roles": "KNN from scratch · Distance metrics",
        "summary": "Classifies normal versus abnormal vertebral columns with a KNN implementation written from scratch.",
        "highlights": ["Euclidean to Mahalanobis", "310 patients, 6 features"],
        "cover": "assets/vertebral-pairplot.jpg", "cover_alt": "Pairwise plots of vertebral column features", "fit": "contain",
        "stack": ["Python", "NumPy"],
        "spec": [("Role", "Implementation"), ("Patients", "310"), ("Features", "6 biomechanical"), ("Split", "210 train / 100 test")],
        "overview": ["The classifier is written from scratch so distance metrics can be compared directly."],
        "blocks": [{"title": "Implementation", "bullets": ["Implemented KNN, including inverse-distance weighting.", "Compared Euclidean, Manhattan, Chebyshev, Minkowski, and Mahalanobis distance with learning and error curves."]}],
        "results": [("Pair plots, learning curves, and error curves for the distance comparison", "Deliverable")],
        "links": [("GitHub", "https://github.com/angelaykang/vertebral-column-classification")],
    },
    {
        "slug": "power-plant", "section": "coursework", "org": "Machine learning",
        "title": "Power Plant Output", "roles": "Regression · KNN",
        "summary": "Predicts hourly energy output of a combined-cycle plant from temperature, vacuum, pressure, and humidity.",
        "highlights": ["9,568 hourly measurements", "Best: KNN, 14.31 test MSE"],
        "stack": ["Python", "scikit-learn"],
        "spec": [("Role", "Modeling"), ("Rows", "9,568"), ("Years", "2006–2011"), ("Best model", "KNN, k = 4")],
        "overview": ["The plant ran at full load; the target is net hourly electrical energy output."],
        "blocks": [
            {
                "title": "Model comparison",
                "table": {"head": ["Model", "Test MSE"], "num": [1], "rows": [["KNN (k = 4, normalized)", "14.31"], ["Polynomial model", "18.66"], ["Simple linear model", "21.24"]], "best": 0},
            }
        ],
        "results": [("Normalized KNN reached 14.31 test MSE, versus 21.24 for a simple linear model", "Metric")],
        "links": [("GitHub", "https://github.com/angelaykang/power-plant-energy-prediction")],
    },
]

ALL = PROJECTS
BY_SECTION = {key: [p for p in ALL if p["section"] == key] for key, _, _ in SECTIONS}
SECTION_NAME = {key: name for key, name, _ in SECTIONS}
ORDER = [p for key, _, _ in SECTIONS for p in BY_SECTION[key]]

EDUCATION = [
    ("University of Southern California", "M.S. Applied Data Science · GPA 4.0", "Aug 2025 – May 2027 (expected)"),
    ("University of California, Santa Barbara", "B.S. Statistics and Data Science", "Sep 2021 – Jun 2025"),
]
AWARDS = [
    ("SBHacks XI", "Best Overall Hack", "My Meowcho", "Led front-end development of a Chrome extension that gamifies productivity with animated cats. 4-person team, 60+ teams competing.", "Award"),
    ("Google", "Data Analytics", "Professional Certificate", "Coursera, authorized by Google · 2025.", "Certificate"),
    ("Google", "Business Intelligence", "Professional Certificate", "Coursera, authorized by Google · 2025.", "Certificate"),
]
PLAYER_STATS = [
    ("Focus", "Data science · ML · AI"),
    ("Program", "USC · M.S. Applied Data Science"),
    ("GPA", "4.0"),
    ("Base", "Los Angeles · open to relocation"),
    ("Status", "Seeking 2027 new-grad roles"),
]
SKILLS = [
    ("Languages", ["Python", "R", "SQL", "C", "C++", "CUDA", "JavaScript", "TypeScript", "HTML/CSS", "MATLAB", "LaTeX"]),
    ("Machine learning", ["scikit-learn", "XGBoost", "TensorFlow / Keras", "Transfer learning", "SMOTE", "PCA", "Clustering", "SVM", "Time series"]),
    ("AI engineering", ["RAG", "LangChain", "FAISS", "ChromaDB", "OpenAI API", "llama.cpp", "vLLM", "sentence-transformers", "MCP"]),
    ("Statistics", ["Regression", "Experimental design", "ANOVA", "Tukey HSD", "Power analysis", "Monte Carlo", "EDA", "Feature engineering"]),
    ("Data &amp; backend", ["Pandas", "NumPy", "MySQL", "MongoDB", "FastAPI", "Streamlit", "Selenium", "BeautifulSoup", "Tesseract OCR"]),
    ("Apps &amp; tools", ["React", "React Native", "Expo", "deck.gl", "Cloudflare Workers", "Git", "Linux", "Jupyter", "cuBLAS", "NVCC"]),
]
EXPERIENCE = [
    ("APS Failure Prediction", "Modeling and evaluation", "Cut missed truck failures from 106 to 66 on a 1.67% positive-rate dataset, with SMOTE kept inside the training folds.", "projects/aps-failure.html"),
    ("Beyond the Nearest Store", "Paper lead · 3-person team", "Mapped supermarket versus convenience-store walk access for 2,669 LA block groups, and wrote the project paper.", "projects/la-walk-access.html"),
    ("Jute Pest Classification", "Model comparison", "Benchmarked five ImageNet CNNs on 17 pest species; DenseNet201 reached 96.6% test accuracy.", "projects/jute-pest.html"),
    ("Supervised to Active Learning", "Experiment design", "Measured label efficiency over 30 Monte Carlo runs; self-training with half the labels reached 96.2% versus 96.7% fully supervised.", "projects/learning-paradigms.html"),
    ("Paper Airplane Experiment", "Design and analysis", "Ran a randomized complete block experiment in R, with power analysis, ANOVA, and Tukey HSD.", "projects/paper-airplane.html"),
    ("SBHacks XI", "Hackathon winner", "Front-end lead on My Meowcho, a Chrome extension built with a 4-person team. Best Overall Hack out of 60+ teams.", None),
]
TERMS = [
    ("Fall 2026", [("DSCI 553", "Foundations and Applications of Data Mining", "A"), ("DSCI 554", "Data Visualization", "A")]),
    ("Spring 2026", [("CSCI 585", "Database Systems", "A"), ("DSCI 560", "Data Science Professional Practicum", "A")]),
    ("Fall 2025", [("DSCI 551", "Foundations of Data Management", "A"), ("DSCI 552", "Machine Learning for Data Science", "A")]),
]
UCSB_COURSES = "Probability and statistics, machine learning, multivariate analysis, time series, stochastic processes, linear algebra, real analysis, numerical methods, data structures and algorithms, experimental design, and Python programming."
DOCUMENTS = [
    ("Data science résumé", "Angela_Kang_DS_Resume.pdf"),
    ("AI engineer résumé", "Angela_Kang_AI_Resume.pdf"),
]


# ------------------------------------------------------------------ helpers
def ext(url: str) -> str:
    return ' target="_blank" rel="noopener noreferrer"' if url.startswith("http") else ""


def strip_tags(text: str) -> str:
    return re.sub(r"<[^>]+>", "", text).replace("&amp;", "&")


def header(p: str, current: str) -> str:
    def nav(href, label, key):
        cur = ' aria-current="page"' if current == key else ""
        return f'<a href="{p}{href}"{cur}>{label}</a>'
    return f"""<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap site-header__inner">
    <a class="brand" href="{p}index.html">
      <span class="brand__p1" aria-hidden="true">P1</span>
      <span class="brand__name">{NAME}</span>
      <span class="brand__role">{ROLE}</span>
    </a>
    <nav class="site-nav" aria-label="Primary">
      {nav("projects.html", "Projects", "work")}
      {nav("about.html", "About", "about")}
      <a href="#contact">Contact</a>
      <a class="nav-pill" href="{p}Angela_Kang_DS_Resume.pdf">Résumé</a>
    </nav>
  </div>
</header>"""


def contact(p: str) -> str:
    docs = "".join(f'\n      <a class="btn" href="{p}{href}">{label}</a>' for label, href in DOCUMENTS[:2])
    return f"""<section class="contact" id="contact">
  <div class="wrap">
    <p class="pixel-tag">New-grad 2027</p>
    <h2 class="contact__title">Hiring for data, ML, or AI?<br>Let’s talk.</h2>
    <p class="contact__lede">I’m seeking new-grad data science, machine learning, and AI roles for 2027, and I can interview now. Based in Los Angeles and open to relocation.</p>
    <a class="contact__email" href="mailto:{EMAIL}">{EMAIL}</a>
    <div class="contact__links">
      <a class="btn" href="{LINKEDIN}"{ext(LINKEDIN)}>LinkedIn</a>
      <a class="btn" href="{GITHUB}"{ext(GITHUB)}>GitHub</a>{docs}
    </div>
  </div>
</section>
<footer class="site-footer">
  <div class="wrap">
    <span>© 2026 {NAME} · Built with ♥ and lots of Python</span>
    <span><a href="mailto:{EMAIL}">{EMAIL}</a></span>
    <span class="site-footer__secret">psst… ↑ ↑ ↓ ↓ ← → ← → B A</span>
  </div>
</footer>
<div class="toast" role="status" aria-live="polite" hidden>
  <p class="toast__kicker">★ Achievement unlocked</p>
  <p class="toast__title">Secret level found</p>
  <p class="toast__text">Arcade mode is on. Enter the code again to turn it off.</p>
</div>"""


def page(path: str, title: str, description: str, current: str, body: str, image: str = "assets/la-walk-live.jpg", absolute: bool = False, extra_head: str = "") -> str:
    depth = path.count("/")
    p = "/" if absolute else "../" * depth
    url = SITE_URL + ("" if path == "index.html" else path)
    if path == "404.html":
        extra_head = '<meta name="robots" content="noindex">\n  ' + extra_head
    desc = escape(strip_tags(description), quote=True)
    t = escape(strip_tags(title), quote=True)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{url}">
  <link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{t}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE_URL}{image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{t}">
  <meta name="twitter:description" content="{desc}">
  <meta name="theme-color" content="#0e0a14">
  <link rel="apple-touch-icon" href="{p}assets/profile.jpg">
  <link rel="manifest" href="{p}site.webmanifest">
  <script>document.documentElement.classList.add('js')</script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;700;800&family=IBM+Plex+Mono:wght@400;500&family=Press+Start+2P&display=swap">
  <link rel="stylesheet" href="{p}css/site.css?v={VERSION}">
  {extra_head}
</head>
<body>
{header(p, current)}
<main id="main">
{body}
</main>
{contact(p)}
<script src="{p}js/site.js?v={VERSION}" defer></script>
</body>
</html>
"""


def highlight_items(items, with_cat=False) -> str:
    out = []
    for item in items:
        cat = ""
        if with_cat:
            item, cat = item
            cat = f'<span class="highlight__cat">{cat}</span>'
        if isinstance(item, tuple):
            text, url = item
            text = f'<a href="{url}"{ext(url)}>{text}</a>'
        else:
            text = item
        out.append(f'<li class="highlight"><span class="highlight__text">{text}</span>{cat}</li>')
    return "".join(out)


def stat_block(stat) -> str:
    kicker, value, caption = stat
    return f'<div class="stat"><p class="stat__kicker">{kicker}</p><p class="stat__value">{value}</p><p class="stat__caption">{caption}</p></div>'


def tags(project: dict, limit: int = 4) -> list[str]:
    return [t.strip() for t in project["roles"].split("·") if t.strip()][:limit]


def tile(project: dict, p: str = "", thumb: bool = True) -> str:
    href = f'{p}projects/{project["slug"]}.html'
    section = project["section"]
    search = " ".join([
        strip_tags(project["title"]), strip_tags(project["summary"]), strip_tags(project["roles"]),
        strip_tags(project["org"]), strip_tags(SECTION_NAME[section]), " ".join(project.get("stack", [])),
        " ".join(strip_tags(h[0] if isinstance(h, tuple) else h) for h in project.get("highlights", [])),
        " ".join(strip_tags(v) for _, v in project["spec"]),
        " ".join(strip_tags(b["title"]) + " " + " ".join(strip_tags(x) for x in b.get("bullets", [])) for b in project["blocks"]),
    ]).lower()
    search = " ".join(re.sub(r"[^a-z0-9+#.]+", " ", unescape(search)).split())
    if "mysql" in search:
        search += " sql"
    search = f" {search} "
    media = ""
    if thumb:
        if project.get("cover"):
            cls = " tile__media--contain" if project.get("fit") == "contain" else ""
            alt = escape(strip_tags(project.get("cover_alt") or project["title"]), quote=True)
            media = f'<div class="tile__media{cls}"><img src="{p}{project["cover"]}" alt="{alt}" width="800" height="450" loading="lazy" decoding="async"></div>'
        elif project.get("stat"):
            kicker, value, _ = project["stat"]
            media = f'<div class="tile__media tile__media--stat"><span class="tile__stat-kicker">{kicker}</span><span class="tile__stat-value">{value}</span></div>'
    chips = "".join(f"<li>{t}</li>" for t in tags(project))
    links = "".join(
        f'<a href="{url}"{ext(url)}>{label}<span class="visually-hidden"> for {strip_tags(project["title"])}</span> <span aria-hidden="true">↗</span></a>'
        for label, url in project.get("links", [])
    )
    links_html = f'<p class="tile__links">{links}</p>' if links else ""
    return f"""<article class="tile" data-section="{section}" data-search="{search}">
  {media}<div class="tile__body">
    <p class="tile__eyebrow">{SECTION_NAME[section]}</p>
    <h3 class="tile__title"><a class="tile__link" href="{href}">{project["title"]}</a></h3>
    <p class="tile__summary">{project["summary"]}</p>
    <ul class="tile__tags" aria-label="Tools">{chips}</ul>
    {links_html}
  </div>
</article>"""


def bio(p: str = "") -> str:
    photo = ROOT / "assets" / "profile.jpg"
    if photo.exists():
        inner = f'<img src="{p}assets/profile.jpg" alt="Portrait of {NAME}" width="600" height="600" loading="lazy" decoding="async">'
    else:
        inner = '<span class="bio__monogram" aria-hidden="true">AK</span>'
    stats = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in PLAYER_STATS)
    return f"""<div class="bio">
      <div class="bio__photo-wrap">
        <div class="bio__photo">{inner}</div>
        <span class="bio__badge" aria-hidden="true">USC MS</span>
      </div>
      <div class="bio__text">
        <h3 class="bio__name">{NAME}</h3>
        <p class="bio__role">{ROLE}</p>
        <p class="bio__intro">I’m a master’s student in Applied Data Science at USC (GPA 4.0), after a B.S. in Statistics and Data Science at UC Santa Barbara. My experience so far is project work: statistical modeling and evaluation, machine learning on imbalanced, visual, and text data, and the interfaces that put those results in front of people.</p>
        <p class="bio__aside">I also like making things playful — my SBHacks-winning project was a Chrome extension that gamifies productivity with animated cats.</p>
      </div>
    </div>
    <dl class="player-stats" aria-label="Quick facts">{stats}</dl>"""


def credentials(p: str = "") -> str:
    edu = "".join(
        f'<li><strong>{school}</strong><span class="credentials__degree">{degree}</span><span class="credentials__period">{period}</span></li>'
        for school, degree, period in EDUCATION
    )
    awards = "".join(
        f'<li class="award award--{"legendary" if rarity == "Award" else "rare"}">{TROPHY}<span class="award__text"><span class="award__rarity">{rarity}</span><strong>{event}</strong> <span class="award__standing">{standing}</span> <span class="award__project">{project}</span><span class="award__detail">{detail}</span></span></li>'
        for event, standing, project, detail, rarity in AWARDS
    )
    return f"""<div class="credentials">
      <div>
        <p class="label">Education</p>
        <ul class="credentials__list">{edu}</ul>
      </div>
      <div>
        <p class="label">Awards</p>
        <ul class="credentials__list">{awards}</ul>
      </div>
    </div>"""


def tabs(label: str, items: list[tuple[str, str, str]]) -> str:
    """Accessible tabs. Without JavaScript every panel shows, each under its own heading."""
    buttons = "".join(
        f'<button type="button" role="tab" class="tabs__tab" id="tab-{key}" aria-controls="{key}" aria-selected="{"true" if i == 0 else "false"}"{"" if i == 0 else " tabindex=\"-1\""}>{name}</button>'
        for i, (key, name, _) in enumerate(items)
    )
    panels = "".join(
        f'<section class="tabs__panel" id="{key}" role="tabpanel" aria-labelledby="tab-{key}"><h2 class="tabs__heading">{name}</h2>{html}</section>'
        for key, name, html in items
    )
    return f'<div class="tabs" data-tabs><div class="tabs__bar"><div class="tabs__list" role="tablist" aria-label="{label}">{buttons}</div></div>{panels}</div>'


# -------------------------------------------------------------------- pages
def write_home():
    featured = [next(p for p in PROJECTS if p["slug"] == slug) for slug in FEATURED_SLUGS]
    shipped = [next(p for p in PROJECTS if p["slug"] == slug) for slug in SHIPPED_SLUGS]
    quick = [
        ("Angela_Kang_DS_Resume.pdf", "Data science résumé", "PDF · statistics, modeling, evaluation"),
        ("projects.html", "Selected projects", "Evaluated models, a live LA study, and shipped apps"),
        ("Angela_Kang_AI_Resume.pdf", "AI engineer résumé", "PDF · AI apps and systems"),
        ("#contact", "Contact", "Email, LinkedIn, and GitHub"),
    ]
    quick_html = "".join(
        f'<li><a class="quick__link" href="{href}"><strong>{label}</strong><span>{note}</span></a></li>'
        for href, label, note in quick
    )
    sections = "".join(
        f'<li><a href="projects.html#{key}">{name} <span>{len(BY_SECTION[key])}</span></a></li>'
        for key, name, _ in SECTIONS
    )
    body = f"""<section class="cine cine--compact" data-cine>
  <canvas class="stars" data-stars aria-hidden="true"></canvas>
  <div class="cine__stage">
    <div class="wrap">
      <p class="pixel-tag cine__tag">Seeking 2027 new-grad roles</p>
      <h1 class="cine__name">Angela <span class="cine__accent">Kang</span></h1>
      <p class="cine__role">{ROLE}</p>
      <p class="cine__say">{INTRO}</p>
      <p class="cine__meta"><span>M.S. Applied Data Science, USC · GPA 4.0</span><span>Los Angeles · open to relocation</span><span>Interviewing now</span></p>
      <div class="cine__actions">
        <a class="btn btn--primary" href="Angela_Kang_DS_Resume.pdf">Data science résumé</a>
        <a class="btn" href="projects.html">See selected work</a>
      </div>
    </div>
  </div>
</section>
<nav class="wrap quick" aria-label="Quick links">
  <ul class="quick__list">{quick_html}</ul>
</nav>
<section class="section section--tight" aria-labelledby="proof-heading">
  <div class="wrap">
    <h2 class="visually-hidden" id="proof-heading">Selected results</h2>
    <dl class="proof">
      <div><dt>Missed truck failures</dt><dd>106 → 66</dd><p>APS model, cost-aware evaluation</p></div>
      <div><dt>LA supermarket access</dt><dd>60.3%</dd><p>Walk time under 15 minutes</p></div>
      <div><dt>Jute pest accuracy</dt><dd>96.6%</dd><p>DenseNet201, 17 species</p></div>
      <div><dt>Half the labels</dt><dd>96.2%</dd><p>Self-training vs 96.7% supervised</p></div>
    </dl>
  </div>
</section>
<section class="section section--tight" aria-labelledby="featured-heading">
  <div class="wrap">
    <div class="section__head">
      <h2 class="section__title" id="featured-heading">Selected work</h2>
      <a class="arrow-link" href="projects.html">See all {len(ALL)} projects <span aria-hidden="true">→</span></a>
    </div>
    <p class="section__intro">These four projects are the fastest way to see how I frame a question, choose a metric, and report a result.</p>
    <div class="tile-grid tile-grid--two">
{chr(10).join(tile(p) for p in featured)}
    </div>
    <div class="browse">
      <p class="browse__label">Also shipped</p>
      <ul class="browse__list">{"".join(f'<li><a href="projects/{p["slug"]}.html">{p["title"]}</a></li>' for p in shipped)}</ul>
    </div>
    <div class="browse">
      <p class="browse__label">Browse by topic</p>
      <ul class="browse__list">{sections}</ul>
    </div>
  </div>
</section>
<section class="section section--tight" aria-labelledby="about-heading">
  <div class="wrap">
    <div class="section__head">
      <h2 class="section__title" id="about-heading">About me</h2>
      <a class="arrow-link" href="about.html">Education, skills &amp; selected work <span aria-hidden="true">→</span></a>
    </div>
    {bio()}
  </div>
</section>"""
    json_ld = (
        '<script type="application/ld+json">'
        '{"@context":"https://schema.org","@type":"Person","name":"Angela Kang",'
        '"url":"https://angelaykang.github.io/","email":"mailto:angelakang02@gmail.com",'
        '"jobTitle":"Data Science, Machine Learning and AI",'
        '"alumniOf":[{"@type":"CollegeOrUniversity","name":"University of Southern California"},'
        '{"@type":"CollegeOrUniversity","name":"University of California, Santa Barbara"}],'
        '"sameAs":["https://github.com/angelaykang","https://www.linkedin.com/in/angelaykang/"]}'
        "</script>"
    )
    (ROOT / "index.html").write_text(
        page("index.html", f"{NAME} — Data Science, Machine Learning & AI", INTRO, "home", body, extra_head=json_ld),
        encoding="utf-8",
    )


def write_projects():
    filters = '<button type="button" class="filter" data-filter="all" aria-pressed="true">All <span>' + str(len(ALL)) + "</span></button>" + "".join(
        f'<button type="button" class="filter" data-filter="{key}" aria-pressed="false">{name} <span>{len(BY_SECTION[key])}</span></button>'
        for key, name, _ in SECTIONS
    )
    anchors = "".join(f'<span id="{key}" class="anchor"></span>' for key, _, _ in SECTIONS)
    body = f"""<section class="hero hero--tight">
  <div class="wrap">
    <h1 class="hero__name">Projects</h1>
    <p class="hero__intro">Start with the evaluated studies. Each project page explains what I built, how it was measured, and the result. Coursework is listed after the selected work.</p>
  </div>
</section>
<section class="section section--tight" aria-labelledby="all-projects-heading">
  <div class="wrap">
    <h2 class="visually-hidden" id="all-projects-heading">All projects</h2>
    {anchors}
    <div class="finder" data-finder>
      <label class="finder__search">
        <span class="visually-hidden">Search projects</span>
        <input type="search" placeholder="Search by name or tool, e.g. Python, RAG, CUDA" data-search autocomplete="off">
      </label>
      <div class="finder__filters" role="group" aria-label="Filter by topic">{filters}</div>
      <p class="finder__count" aria-live="polite" data-count>Showing all {len(ALL)} projects</p>
    </div>
    <div class="tile-grid" data-tiles>
{chr(10).join(tile(p) for p in ORDER)}
    </div>
    <p class="finder__empty" data-empty hidden>No projects match. <button type="button" class="link-button" data-reset>Clear search and filters</button></p>
  </div>
</section>"""
    (ROOT / "projects.html").write_text(
        page("projects.html", f"Projects — {NAME}", f"{len(ALL)} projects by {NAME} in data science, machine learning, and AI engineering.", "work", body),
        encoding="utf-8",
    )


def write_about():
    skills = "".join(
        f'<div><h3>{group}</h3><ul class="chips">{"".join(f"<li>{s}</li>" for s in items)}</ul></div>'
        for group, items in SKILLS
    )
    exp = "".join(
        f'<li><strong>{org}<em>{role}</em></strong><span>{text}' + (f' <a href="{href}" aria-label="Project: {strip_tags(org)}">Project →<span class="visually-hidden"> — {org}</span></a>' if href else "") + "</span></li>"
        for org, role, text, href in EXPERIENCE
    )
    terms = "".join(
        f'<div class="terms__group"><h3 class="terms__when">{when}</h3><ul class="terms__list">'
        + "".join(f'<li class="term__course"><strong><span class="code">{code}</span>{name}</strong><span class="term__grade">{grade}</span></li>' for code, name, grade in courses)
        + "</ul></div>"
        for when, courses in TERMS
    )
    docs = "".join(
        f'<a class="btn{" btn--primary" if i == 0 else ""}" href="{href}">{label}</a>' for i, (label, href) in enumerate(DOCUMENTS)
    )
    background = f"""{bio()}
    <div class="about-grid about-block">
      <div class="about-grid__lead">
        <p>The through line in my work is careful evaluation: a model, a pipeline, or a product should be judged by the decision it is meant to support.</p>
        <p>That is why the truck-failure model is scored on missed failures rather than accuracy, why the LA dashboard separates supermarkets from corner stores, and why the label-efficiency study measures what each label is worth.</p>
        <p>I also like building the thing people actually touch. Hangout is a live booking app, and Scout’s team repository and screenshots are public.</p>
      </div>
      <div>
        <h3 class="label">Focus areas</h3>
        <ul class="def-list def-list--tight">
          <li><strong>Machine learning</strong><span>Imbalanced classification, transfer learning, cost-aware evaluation</span></li>
          <li><strong>Applied AI</strong><span>Retrieval-augmented generation, local and hosted LLMs, agent tooling</span></li>
          <li><strong>Statistics</strong><span>Experimental design, inference, regression, time series</span></li>
          <li><strong>Data systems</strong><span>Pipelines, databases, GPU computing, visualization</span></li>
        </ul>
      </div>
    </div>
    {credentials()}"""
    coursework = f"""<p class="section__note tabs__note">USC · GPA 4.0</p>{terms}
    <div class="terms__group"><h3 class="terms__when">UCSB</h3><p class="terms__text">{UCSB_COURSES}</p></div>"""
    documents = f"""<p class="section__intro tabs__intro">Two résumés for two kinds of role: one led by statistics and modeling, one led by AI applications and systems.</p>
    <div class="btn-row">{docs}</div>"""
    panels = tabs("About sections", [
        ("background", "Background", background),
        ("skills", "Skills", f'<div class="skill-groups">{skills}</div>'),
        ("experience", "Selected work", f'<ul class="def-list def-list--wide">{exp}</ul>'),
        ("coursework", "Coursework", coursework),
        ("documents", "Résumés", documents),
    ])
    body = f"""<section class="hero hero--tight">
  <div class="wrap">
    <h1 class="hero__name">{NAME}</h1>
    <p class="hero__intro">{INTRO}</p>
    <div class="btn-row">{docs}</div>
  </div>
</section>
<div class="wrap section section--tight">
  {panels}
</div>"""
    (ROOT / "about.html").write_text(
        page("about.html", f"About — {NAME}", f"Background, education, skills, and coursework for {NAME}.", "about", body),
        encoding="utf-8",
    )


def render_table(t: dict) -> str:
    num = set(t.get("num", []))
    head = "".join(f'<th{" class=\"num\"" if i in num else ""} scope="col">{h}</th>' for i, h in enumerate(t["head"]))
    rows = []
    for r, row in enumerate(t["rows"]):
        cls = ' class="is-best"' if r == t.get("best") else ""
        cells = "".join(f'<td{" class=\"num\"" if i in num else ""}>{c}</td>' for i, c in enumerate(row))
        rows.append(f"<tr{cls}>{cells}</tr>")
    label = escape(strip_tags(t.get("caption") or "Comparison table"), quote=True)
    return f'<div class="table-wrap"><table class="data-table" aria-label="{label}"><thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'


def render_block(i: int, b: dict) -> str:
    sub = f'\n    <p class="block__subtitle">{b["subtitle"]}</p>' if b.get("subtitle") else ""
    parts = []
    if b.get("intro"):
        parts.append(f"<p>{b['intro']}</p>")
    if b.get("bullets"):
        parts.append('<ul class="bullets">' + "".join(f"<li>{x}</li>" for x in b["bullets"]) + "</ul>")
    body = f'\n  <div class="block__body">{"".join(parts)}</div>' if parts else ""
    wide = []
    if b.get("flow"):
        steps = "".join(
            f'<li class="flow__step"><span class="flow__index">{n + 1:02d}</span><h4 class="flow__title">{t}</h4><p class="flow__text">{x}</p></li>'
            for n, (t, x) in enumerate(b["flow"])
        )
        wide.append(f'<div class="flow"><ol class="flow__steps">{steps}</ol></div>')
    if b.get("table"):
        wide.append(render_table(b["table"]))
    if b.get("note"):
        wide.append(f'<p class="block__note">{b["note"]}</p>')
    wide_html = f'\n  <div class="block__wide">{"".join(wide)}</div>' if wide else ""
    media = ""
    if b.get("media"):
        figs = "".join(
            f'<figure><img src="../{src}" alt="{alt}" loading="lazy" decoding="async"><figcaption>{cap}</figcaption></figure>'
            for src, alt, cap in b["media"]
        )
        media = f'\n  <div class="block__media"><div class="media media-grid">{figs}</div></div>'
    return f"""<section class="block">
  <div class="block__head">
    <span class="block__index" aria-hidden="true">{i:02d}</span>
    <h3 class="block__title">{b["title"]}</h3>{sub}
  </div>{body}{wide_html}{media}
</section>"""


def write_project(project: dict, prev: dict | None, nxt: dict | None):
    links = project.get("links", [])
    btns = "".join(
        f'<a class="btn{" btn--primary" if i == 0 else ""}" href="{url}"{ext(url)}>{label} <span class="ext" aria-hidden="true">↗</span></a>'
        for i, (label, url) in enumerate(links)
    )
    head_btns = f'\n  <div class="btn-row">{btns}</div>' if btns else ""
    stack = ""
    if project.get("stack"):
        stack = '\n  <ul class="chips project-head__stack" aria-label="Tools">' + "".join(f"<li>{s}</li>" for s in project["stack"]) + "</ul>"
    spec = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in project["spec"])

    if project.get("video"):
        vid, vtitle = project["video"]
        poster = project.get("cover", "")
        cover = f"""<div class="wrap" style="margin-top:clamp(1.75rem,4vw,2.75rem)">
  <div class="video">
    <button class="video__play" type="button" data-embed="https://www.youtube-nocookie.com/embed/{vid}?rel=0&amp;modestbranding=1&amp;autoplay=1" data-title="{vtitle}">
      <img src="../{poster}" alt="{escape(strip_tags(project.get('cover_alt') or vtitle), quote=True)}" loading="lazy" decoding="async">
      <span class="video__button" aria-hidden="true">{PLAY}</span>
      <span class="video__label">{vtitle}</span>
    </button>
    <noscript><iframe class="video__frame" src="https://www.youtube-nocookie.com/embed/{vid}?rel=0" title="{vtitle}" loading="lazy" allowfullscreen></iframe></noscript>
  </div>
</div>"""
    elif project.get("cover"):
        cover = f'<div class="wrap"><figure class="project-cover"><img src="../{project["cover"]}" alt="{project["cover_alt"]}" decoding="async"></figure></div>'
    elif project.get("stat"):
        cover = f'<div class="wrap"><div class="project-cover">{stat_block(project["stat"])}</div></div>'
    else:
        cover = ""

    overview = "".join(f"<p>{x}</p>" for x in project["overview"])
    blocks = "\n".join(render_block(i + 1, b) for i, b in enumerate(project["blocks"]))
    note = project.get("contrib_note", "")
    note_html = f'<p class="section__note tabs__note">{note}</p>' if note else ""
    results = f'<div class="highlights highlights--page"><ul class="highlights__list">{highlight_items(project["results"], with_cat=True)}</ul></div>'
    if btns:
        results += f'<h3 class="label tabs__sub">Links</h3><div class="btn-row">{btns}</div>'
    panels = tabs("Project sections", [
        ("overview", "Overview", f'<div class="prose">{overview}</div>'),
        ("built", "What I built", note_html + blocks),
        ("results", "Results", results),
    ])
    pager = '<nav class="wrap pager" aria-label="More projects">'
    if prev:
        pager += f'\n  <a href="{prev["slug"]}.html"><span class="label">Previous</span><strong>{prev["title"]}</strong></a>'
    if nxt:
        pager += f'\n  <a class="pager__next" href="{nxt["slug"]}.html"><span class="label">Next</span><strong>{nxt["title"]}</strong></a>'
    pager += "\n</nav>"

    body = f"""<div class="wrap breadcrumb"><a href="../projects.html#{project["section"]}">← All projects</a></div>
<section class="wrap project-head">
  <span class="project-head__eyebrow">{SECTION_NAME[project["section"]]} · {project["org"]}</span>
  <h1 class="project-head__title">{project["title"]}</h1>
  <p class="project-head__subtitle">{project["summary"]}</p>{stack}{head_btns}
</section>
<div class="wrap"><dl class="spec">{spec}</dl></div>
{cover}
<div class="wrap section section--tight">
  {panels}
</div>
{pager}"""
    image = project.get("cover", "assets/la-walk-live.jpg")
    (ROOT / "projects" / f'{project["slug"]}.html').write_text(
        page(f'projects/{project["slug"]}.html', f'{project["title"]} — {NAME}', project["summary"], "work", body, image),
        encoding="utf-8",
    )


def redirect_page(path: str, title: str, canonical: str) -> str:
    dest = escape(path, quote=True)
    canon = escape(canonical, quote=True)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <link rel="canonical" href="{canon}">
  <meta http-equiv="refresh" content="0; url={dest}">
  <script>location.replace({path!r})</script>
</head>
<body>
  <p>This page has moved to <a href="{dest}">{dest}</a>.</p>
</body>
</html>
"""


def write_legacy_redirects():
    legacy = ROOT / "professional"
    (legacy / "projects").mkdir(parents=True, exist_ok=True)
    mapping = {
        "index.html": ("/", SITE_URL),
        "about.html": ("/about.html", SITE_URL + "about.html"),
        "projects.html": ("/projects.html", SITE_URL + "projects.html"),
        "404.html": ("/404.html", SITE_URL + "404.html"),
        "sitemap.xml": ("/sitemap.xml", SITE_URL + "sitemap.xml"),
    }
    for name, (path, canonical) in mapping.items():
        (legacy / name).write_text(redirect_page(path, f"{NAME} — portfolio", canonical), encoding="utf-8")
    for project in ORDER:
        path = f'/projects/{project["slug"]}.html'
        (legacy / "projects" / f'{project["slug"]}.html').write_text(
            redirect_page(path, f'{project["title"]} — {NAME}', SITE_URL + path.lstrip("/")),
            encoding="utf-8",
        )


def write_extras():
    body = """<section class="wrap error-page">
  <p class="label">Error 404</p>
  <h1 class="error-page__title">Page not found</h1>
  <p>That page has moved or never existed.</p>
  <div class="btn-row"><a class="btn btn--primary" href="/index.html">Go home</a><a class="btn" href="/projects.html">All projects</a></div>
</section>"""
    (ROOT / "404.html").write_text(
        page("404.html", f"Page not found — {NAME}", "Page not found.", "", body, absolute=True),
        encoding="utf-8",
    )
    import datetime
    today = datetime.date.today().isoformat()
    urls = ["", "projects.html", "about.html"] + [f'projects/{p["slug"]}.html' for p in ORDER]
    sitemap = "".join(f"\n  <url><loc>{SITE_URL}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sitemap}\n</urlset>\n',
        encoding="utf-8",
    )
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n",
        encoding="utf-8",
    )
    (ROOT / "site.webmanifest").write_text(
        '{"name":"Angela Kang — Data Science, Machine Learning & AI","short_name":"Angela Kang","start_url":"/","display":"standalone","background_color":"#0e0a14","theme_color":"#0e0a14","icons":[{"src":"assets/profile.jpg","sizes":"600x600","type":"image/jpeg"}]}\n',
        encoding="utf-8",
    )
    write_legacy_redirects()


def main():
    write_home()
    write_projects()
    write_about()
    for i, project in enumerate(ORDER):
        write_project(project, ORDER[i - 1] if i else None, ORDER[i + 1] if i + 1 < len(ORDER) else None)
    write_extras()
    print(f"wrote {4 + len(ORDER)} pages, plus robots.txt and /professional/ redirects")


if __name__ == "__main__":
    main()
