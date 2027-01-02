import projects from "./projects";

/* the PDF itself, in public/letters/: to update it, replace the file */
export const RESUME_URL = "/letters/lauxingying-resume.pdf";
export const EMAIL = "lauxingying@gmail.com";
export const LINKEDIN = "https://www.linkedin.com/in/lauxingying";
export const GITHUB = "https://github.com/xingyinggg";

/* On the lid's name card each job fits one row, so the long titles are
   shortened there (only there: the Experience card keeps them in full). */
export const LID_ROLE = {
  "Product Management Intern": "PM Intern",
  "Business Product Management Intern": "Business PM Intern",
  "Full-Stack Web Developer Intern": "Full-Stack Dev Intern",
};

/* The roles as job titles ("I am a ..."), in the same order as MENU below. */
export const ROLES = [
  "Product Manager",
  "Business Analyst",
  "Data & AI Analyst",
  "Software Engineer",
];
/* On the lid's name card, where the full titles don't fit. */
export const ROLES_SHORT = "Product, business, data, software";

/* Grouped by the job tracks Xing Ying applies for, in the words job posts use,
   and kept short: the strongest few per group. Every skill is backed by the
   experience or projects here or on the resume, which has the full list. */
export const skills = {
  "Product & Business Analysis": [
    "Product Strategy",
    "Roadmapping",
    "Requirements Gathering",
    "Stakeholder Management",
    "A/B Testing",
    "KPI & Product Metrics",
    "User Acceptance Testing (UAT)",
    "Agile/Scrum",
    "Jira",
    "Figma",
  ],
  "Data & Analytics": [
    "SQL",
    "Tableau",
    "Pandas",
    "Exploratory Data Analysis",
    "Data Visualisation",
  ],
  "AI & Machine Learning": [
    "LLM Integration",
    "OCR & Document Extraction",
    "Computer Vision (OpenCV)",
    "Machine Learning (scikit-learn)",
    "AI Coding Tools (Claude Code, Codex)",
  ],
  "Software Development": [
    "JavaScript",
    "TypeScript",
    "Python",
    "Java",
    "React",
    "Next.js",
    "React Native",
    "Node.js/Express",
    "PostgreSQL",
    "AWS",
    "Docker",
  ],
};

/* The Skills card asks what the job needs. Six tasks, in order from product to
   code. `kind` picks the colour, as for projects (curry, grape, bag blue); the
   second task of each colour is marked with a circle instead of a square.
   `skills` are named exactly as above. `work` names the projects (by title) and
   jobs (by organisation) that show the task, and must really show it. */
const TASK_LIST = [
  {
    name: "Define what to build",
    kind: "design",
    skills: [
      "Product Strategy",
      "Roadmapping",
      "Requirements Gathering",
      "Stakeholder Management",
      "KPI & Product Metrics",
      "User Acceptance Testing (UAT)",
      "Figma",
    ],
    work: [
      "Shopee",
      "AI Contract Review Platform",
      "UAT Test Case Generator",
      "AfterClass Hackathon UI",
    ],
  },
  {
    name: "Run experiments",
    kind: "design",
    skills: [
      "A/B Testing",
      "KPI & Product Metrics",
      "SQL",
      "Data Visualisation",
    ],
    work: ["Shopee", "A/B Test Analyser"],
  },
  {
    name: "Make sense of data",
    kind: "ai",
    skills: [
      "SQL",
      "Pandas",
      "Exploratory Data Analysis",
      "Data Visualisation",
      "Tableau",
      "Machine Learning (scikit-learn)",
    ],
    work: ["MaritimeRiskCare", "CloudPantry", "A/B Test Analyser"],
  },
  {
    name: "Add AI to a product",
    kind: "ai",
    skills: [
      "LLM Integration",
      "OCR & Document Extraction",
      "Computer Vision (OpenCV)",
      "Python",
      "AI Coding Tools (Claude Code, Codex)",
    ],
    work: [
      "Shopee",
      "AI Contract Review Platform",
      "UAT Test Case Generator",
      "A/B Test Analyser",
    ],
  },
  {
    name: "Build an app",
    kind: "eng",
    skills: [
      "JavaScript",
      "TypeScript",
      "React",
      "Next.js",
      "React Native",
      "Node.js/Express",
      "PostgreSQL",
    ],
    work: [
      "MindFlex Education",
      "TaskAllinOne",
      "Little Island",
      "CloudPantry",
      "Infoguard",
    ],
  },
  {
    name: "Ship it",
    kind: "eng",
    skills: [
      "User Acceptance Testing (UAT)",
      "Agile/Scrum",
      "Jira",
      "Docker",
      "AWS",
    ],
    work: ["MindFlex Education", "AI Contract Review Platform", "TaskAllinOne"],
  },
];
export const tasks = TASK_LIST.map((t, i) => ({
  ...t,
  round: TASK_LIST.slice(0, i).some((x) => x.kind === t.kind),
}));

/* `letter`: a recommendation for that job. Put the PDF in public/letters/ and
   add { file, quote, by, title }: the card then shows the quote, word for word,
   and a button that opens the letter. A job without one shows nothing. */
export const experience = [
  {
    period: "Sep 2026 — Dec 2026",
    role: "Product Management Intern",
    org: "Shopee",
    text: "Worked on Search & Recommendation initiatives across A/B testing, data-driven rollout decisions and cross-functional features, including cross-business use cases for Monee and ShopeeFood",
  },
  {
    period: "May 2026 — Aug 2026",
    role: "Business Product Management Intern",
    org: "Shopee",
    text: "Supported end-to-end product lifecycle across cross-functional teams including requirement gathering, KPI tracking, feature rollout support and iterative product improvement",
    letter: {
      file: "/letters/shopee-business-pm.pdf",
      quote:
        "I would confidently recommend Xing Ying for Product Management and other product-focused roles.",
      by: "Eugene Teng",
      title: "Assistant Manager, Shopee",
    },
  },
  {
    period: "May 2025 — Oct 2025",
    role: "Full-Stack Web Developer Intern",
    org: "MindFlex Education",
    text: "Led the development and rollout of a premium tutor mobile app using React Native & Expo. Managed repository routing, UAT setup, and coordinated App Store release process",
  },
  {
    period: "2024 — 2025",
    role: "Vice President",
    org: "SMU Ellipsis",
    text: "Oversee 45 student council members and organize tech events, networking nights, and welfare drives for the School of Computing and Information Systems",
  },
];

/* Which cai fan dish each project is served as: one each, never shared. The kind
   picks the 3D model in BoxScene. */
const DISH = {
  "AI Contract Review Platform": "sweetsour",
  "A/B Test Analyser": "friedchicken",
  "UAT Test Case Generator": "frenchbean",
  CloudPantry: "curry",
  MaritimeRiskCare: "cabbage",
  "AfterClass Hackathon UI": "eggtofu",
  TaskAllinOne: "tomatoegg",
  Infoguard: "eggplant",
  "Little Island": "steamedegg",
};

/* What is served for each role: the same nine projects, arranged to suit it.
   Three go in the box, each with the skill it shows (the first takes the large
   space), and six on the side plates, left to right. To add a role, add it here
   and in ROLES: its button in the welcome appears by itself. */
const MENU = {
  "Product Manager": {
    box: {
      "A/B Test Analyser": "Experiment analysis",
      "AI Contract Review Platform": "Product requirements",
      "AfterClass Hackathon UI": "Product design",
    },
    plates: [
      "UAT Test Case Generator",
      "Little Island",
      "TaskAllinOne",
      "CloudPantry",
      "Infoguard",
      "MaritimeRiskCare",
    ],
  },
  "Business Analyst": {
    box: {
      "UAT Test Case Generator": "Requirements and testing",
      CloudPantry: "Route analysis",
      "AI Contract Review Platform": "Product requirements",
    },
    plates: [
      "A/B Test Analyser",
      "MaritimeRiskCare",
      "TaskAllinOne",
      "AfterClass Hackathon UI",
      "Infoguard",
      "Little Island",
    ],
  },
  "Data & AI": {
    box: {
      "A/B Test Analyser": "Experiment analysis",
      MaritimeRiskCare: "Data pipeline and models",
      "AI Contract Review Platform": "LLM pipeline",
    },
    plates: [
      "UAT Test Case Generator",
      "CloudPantry",
      "TaskAllinOne",
      "Infoguard",
      "AfterClass Hackathon UI",
      "Little Island",
    ],
  },
  "Software Engineer": {
    box: {
      TaskAllinOne: "Full-stack",
      "AI Contract Review Platform": "LLM pipeline",
      CloudPantry: "Route service",
    },
    plates: [
      "Little Island",
      "Infoguard",
      "UAT Test Case Generator",
      "A/B Test Analyser",
      "MaritimeRiskCare",
      "AfterClass Hackathon UI",
    ],
  },
};
export const welcomeRoles = Object.keys(MENU);

/* The kind of work each project shows (colour-coded, see DESIGN.md). Awards
   show only in the project's own card (`achievement` in projects.js). */
const DISCIPLINE = {
  "AI Contract Review Platform": "ai",
  "A/B Test Analyser": "ai",
  MaritimeRiskCare: "ai",
  "UAT Test Case Generator": "design",
  "AfterClass Hackathon UI": "design",
};
const all = projects
  .filter((p) => !p.hidden)
  .map((p) => ({
    ...p,
    kind: DISH[p.title],
    discipline: DISCIPLINE[p.title] || "eng",
  }));
const named = (title) => all.find((p) => p.title === title);

/* A role's table: `featured` in the box, `sides` on the plates, and `all` nine
   in that order. Worked out once per role, so a project is the same object every
   time. */
const MENUS = Object.fromEntries(
  Object.entries(MENU).map(([role, { box, plates }]) => {
    const featured = Object.keys(box).map(named);
    const sides = plates.map(named);
    return [
      role,
      {
        featured,
        sides,
        all: [...featured, ...sides],
        shows: Object.values(box),
      },
    ];
  }),
);
export const menuFor = (role) => MENUS[role] || MENUS[welcomeRoles[0]];

/* Skills are served as the two sauces. The Skills panel lists the groups in
   this order: the same order as the roles. */
export const sauces = [
  {
    name: "Sambal",
    groups: ["Product & Business Analysis", "Data & Analytics"],
  },
  {
    name: "Curry",
    groups: ["AI & Machine Learning", "Software Development"],
  },
];

/* Stall voice clips. Put recordings in public/audio/ and set the paths here,
   e.g. "/audio/xiao-mei.mp3". While a slot is null a short chime plays instead. */
export const VOICE = { xiaomei: null, zhege: null, nage: null };
