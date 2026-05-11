
import math


RESUMES = [
    {"id": "01", "name": "Arjun Sharma",
     "skills": "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning",
     "background": "TCS Intern . BITS Pilani CSE 2024"},
    {"id": "02", "name": "Priya Nair",
     "skills": "JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS",
     "background": "Freelance Web Developer . VIT IT 2024"},
    {"id": "03", "name": "Rahul Gupta",
     "skills": "Java, Spring Boot, MySql, Microservices, Docker, kubernates",
     "background": "Infosys SDE Intern . IIT Delhi 2023"},
    {"id": "04", "name": "Sneha Patel",
     "skills": "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib",
     "background": "IISc Research Assistant . IIIT Hyderabad AI 2024"},
    {"id": "05", "name": "Vikram Singh",
     "skills": "C++, Algoritms, Data Structure, competitive programming, python",
     "background": "Google SWE Intern . IIT Bombay 2024"},
    {"id": "06", "name": "Ananya Krishnan",
     "skills": "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD",
     "background": "Full Stack Developer . NIT Trichy 2022"},
    {"id": "07", "name": "Karan Mehta",
     "skills": "Python, Sklearn, XGboost, feature engineering, SQL, tableau",
     "background": "Data Analyst . Delhi University 2023"},
    {"id": "08", "name": "Deepika Rao",
     "skills": "Java, Android, Kotlin, Firebase, REST, UI/UX, figma",
     "background": "Samsung Android Intern . NSIT 2024"},
    {"id": "09", "name": "Aditya Kumar",
     "skills": "Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest",
     "background": "Frontend SDE . Flipkart / IIIT Bangalore"},
    {"id": "10", "name": "Meera Iyer",
     "skills": "python, R, statistics, ML, regression, clustering, Power-BI",
     "background": "Data Science Intern . Wipro 2024"},
]

JOB_DESCRIPTIONS = [
    {"id": "JD-1", "company": "Kakao (Seoul)", "role": "ML Engineer",
     "required_skills": "Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, SQL, Data Visualization",
     "preferred_skills": "NLP, BERT, Feature Engineering, Statistics"},
    {"id": "JD-2", "company": "Naver (Seongnam)", "role": "Backend Engineer",
     "required_skills": "Java, Spring Boot, MySQL, PostgreSQL, Microservices, Docker, Kubernetes",
     "preferred_skills": "REST API, CI/CD, Redis"},
    {"id": "JD-3", "company": "Line (Seoul)", "role": "Frontend Engineer",
     "required_skills": "JavaScript, React, Vue, TypeScript, REST API, HTML/CSS",
     "preferred_skills": "Node.js, GraphQL, Redux, Jest, AWS"},
]

SKILL_ALIASES = {
    "python": "python", "pyhton": "python",
    "java": "java",
    "javascript": "javascript", "javascrpit": "javascript", "js": "javascript",
    "typescript": "typescript", "typescrpit": "typescript",
    "c++": "cpp", "cpp": "cpp",
    "r": "r", "kotlin": "kotlin",
    "machinelearning": "machine_learning", "machine learning": "machine_learning",
    "ml": "machine_learning", "sklearn": "machine_learning",
    "deeplearning": "deep_learning", "deep learning": "deep_learning",
    "deep-learning": "deep_learning",
    "tensorflow": "tensorflow", "pytorch": "pytorch", "keras": "keras",
    "nlp": "nlp", "bert": "bert", "xgboost": "xgboost",
    "feature engineering": "feature_engineering",
    "statistics": "statistics", "stats": "statistics",
    "regression": "regression", "clustering": "clustering",
    "data-viz": "data_visualization", "data visualization": "data_visualization",
    "data viz": "data_visualization", "matplotlib": "data_visualization",
    "tableau": "data_visualization", "power-bi": "data_visualization",
    "power bi": "data_visualization", "powerbi": "data_visualization",
    "pandas": "pandas", "numpy": "numpy",
    "react": "react", "reacts": "react", "reactjs": "react",
    "vue": "vue", "vue.js": "vue", "vuejs": "vue",
    "redux": "redux", "tailwind": "tailwind",
    "html/css": "html_css", "html css": "html_css", "html": "html_css", "css": "html_css",
    "jest": "jest", "graphql": "graphql",
    "node.js": "nodejs", "nodejs": "nodejs", "node js": "nodejs",
    "flask": "flask",
    "spring boot": "spring_boot", "springboot": "spring_boot",
    "rest api": "rest_api", "rest": "rest_api", "restapi": "rest_api",
    "microservices": "microservices",
    "sql": "sql", "mysql": "mysql", "mysq": "mysql",
    "postgresql": "postgresql", "postgres": "postgresql",
    "mongodb": "mongodb", "redis": "redis",
    "docker": "docker",
    "kubernetes": "kubernetes", "kubernates": "kubernetes", "k8s": "kubernetes",
    "ci/cd": "ci_cd", "cicd": "ci_cd", "ci cd": "ci_cd",
    "aws": "aws",
    "android": "android", "firebase": "firebase",
    "algorithms": "algorithms", "algoritms": "algorithms",
    "data structure": "data_structures", "data structures": "data_structures",
    "competitive programming": "competitive_programming",
    "ui/ux": "ui_ux", "ui ux": "ui_ux", "figma": "figma",
}


# ─── STEP 1: SKILL NORMALIZATION ────────────────────────────────────────────────

def normalize_skills(raw_skill_string):
    """
    Multi-stage normalization pipeline:
      1. Tokenize (split on commas, trim, lowercase)
      2. Multi-word phrase matching (longest first, BEFORE single tokens)
      3. Single-token alias mapping
      4. Discard unknown tokens
      5. Deduplicate (preserve first-occurrence order)
    """
    tokens = [t.strip().lower() for t in raw_skill_string.split(",") if t.strip()]

    # Pre-sort multi-word aliases by length (longest first) for greedy matching
    multi_word_keys = sorted(
        [k for k in SKILL_ALIASES if " " in k], key=len, reverse=True
    )

    normalized = []
    for token in tokens:
        matched = False

        # Stage 2: Try exact multi-word phrase match
        for phrase in multi_word_keys:
            if token == phrase:
                normalized.append(SKILL_ALIASES[phrase])
                matched = True
                break

        if matched:
            continue

        # Stage 3: Single-token alias lookup
        if token in SKILL_ALIASES:
            normalized.append(SKILL_ALIASES[token])
            continue

        # Stage 4: Unknown token — discard silently

    # Stage 5: Deduplicate preserving order
    seen = set()
    unique = []
    for s in normalized:
        if s not in seen:
            seen.add(s)
            unique.append(s)
    return unique


# ─── STEP 2: VOCABULARY ─────────────────────────────────────────────────────────

def build_vocabulary(all_resume_skills):
    """Build sorted vocabulary ONLY from normalized resume skills (not JD skills)."""
    vocab = sorted({skill for skills in all_resume_skills for skill in skills})
    return vocab


# ─── STEP 3: TF-IDF ─────────────────────────────────────────────────────────────

def compute_df(all_resume_skills, vocabulary):
    """df(skill) = number of resumes containing the skill."""
    df = {}
    for skill in vocabulary:
        df[skill] = sum(1 for skills in all_resume_skills if skill in skills)
    return df


def compute_idf(df, n):
    """IDF(skill) = ln(N / df(skill)). No smoothing."""
    return {skill: math.log(n / df[skill]) for skill in df}


# ─── STEP 4: VECTOR GENERATION ──────────────────────────────────────────────────

def tfidf_vector(resume_skills, vocabulary, idf):
    """
    Build TF-IDF vector for one resume.
    TF = 1 / |unique_skills|  (each skill appears at most once after dedup)
    TF-IDF = TF * IDF
    """
    vec = [0.0] * len(vocabulary)
    if not resume_skills:
        return vec
    tf = 1.0 / len(resume_skills)
    skill_index = {s: i for i, s in enumerate(vocabulary)}
    for skill in resume_skills:
        if skill in skill_index:
            vec[skill_index[skill]] = tf * idf[skill]
    return vec


def jd_binary_vector(jd_skills, vocabulary):
    """Binary (0/1) vector for a JD over the resume vocabulary."""
    skill_set = set(jd_skills)
    return [1.0 if v in skill_set else 0.0 for v in vocabulary]


# ─── STEP 5: COSINE SIMILARITY ──────────────────────────────────────────────────

def cosine_similarity(vec_a, vec_b):
    """
    cos(A, B) = (A . B) / (|A| * |B|)
    Implemented from scratch — no numpy/scipy.
    """
    dot = sum(a * b for a, b in zip(vec_a, vec_b))
    mag_a = math.sqrt(sum(a * a for a in vec_a))
    mag_b = math.sqrt(sum(b * b for b in vec_b))
    if mag_a == 0.0 or mag_b == 0.0:
        return 0.0
    return dot / (mag_a * mag_b)


# ─── STEP 6: RANKING ────────────────────────────────────────────────────────────

def rank_candidates(scores_with_names, top_n=3):
    """
    Sort by score descending; break ties alphabetically by name.
    Return top N candidates.
    """
    ranked = sorted(scores_with_names, key=lambda x: (-x[1], x[0]))
    return ranked[:top_n]


# ─── MAIN ───────────────────────────────────────────────────────────────────────

def main():
    sep = "=" * 80

    print(sep)
    print("RESUME MATCHING ENGINE - REDROB AI CAMPUS HACKATHON")
    print(sep)

    # ── Step 1: Normalize ────────────────────────────────────────────────────
    print("\nStep 1: Normalizing resume skills...")
    all_norm_skills = []
    for r in RESUMES:
        r["norm"] = normalize_skills(r["skills"])
        all_norm_skills.append(r["norm"])
    print("[OK] Normalized {} resumes".format(len(RESUMES)))

    # ── Step 2: Build vocabulary ─────────────────────────────────────────────
    print("\nStep 2: Building vocabulary...")
    vocab = build_vocabulary(all_norm_skills)
    print("[OK] Vocabulary size: {} unique skills".format(len(vocab)))

    # ── Step 3: Compute TF-IDF components ────────────────────────────────────
    print("\nStep 3: Calculating TF-IDF...")
    n = len(RESUMES)
    df = compute_df(all_norm_skills, vocab)
    idf = compute_idf(df, n)
    print("[OK] Calculated document frequencies")
    print("[OK] Calculated inverse document frequencies")

    # ── Step 4: Generate TF-IDF vectors ──────────────────────────────────────
    print("\nStep 4: Generating TF-IDF vectors...")
    resume_vectors = [tfidf_vector(r["norm"], vocab, idf) for r in RESUMES]
    print("[OK] Generated {} TF-IDF vectors".format(len(resume_vectors)))

    # ── Step 5: Match candidates to JDs ──────────────────────────────────────
    print("\nStep 5: Matching candidates to job descriptions...")

    print("\n" + sep)
    print("RESULTS")
    print(sep)

    for jd in JOB_DESCRIPTIONS:
        # Combine required + preferred, normalize
        combined_raw = jd["required_skills"] + ", " + jd["preferred_skills"]
        jd_skills = normalize_skills(combined_raw)

        # Build binary JD vector over resume vocabulary
        jd_vec = jd_binary_vector(jd_skills, vocab)

        # Compute cosine similarity for every resume
        scores = []
        for i, r in enumerate(RESUMES):
            sim = cosine_similarity(resume_vectors[i], jd_vec)
            scores.append((r["name"], round(sim, 2)))

        # Rank and pick top 3
        top3 = rank_candidates(scores)
        formatted = ", ".join("{}({:.2f})".format(name, score) for name, score in top3)

        print("\n{} -- {} ({})".format(jd["id"], jd["company"], jd["role"]))
        print(formatted)

    print("\n" + sep)
    print("[OK] Matching engine completed successfully")
    print(sep)


if __name__ == "__main__":
    main()
