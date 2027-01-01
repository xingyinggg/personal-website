import projects from "./projects";

export const RESUME_URL =
  "https://drive.google.com/file/d/1awpioMBblCSWF7OHpqmNwkgnatkIqrGD/view?usp=sharing";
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

export const ROLES = ["Product Manager", "AI Engineer", "Software Engineer"];

/* Grouped by the job tracks she applies for, in the words job posts use, and
   kept short: the strongest few per group. Every skill is backed by her
   experience or a project on this site; the full list is on the resume. */
export const skills = {
  "Product Management": [
    "Product Strategy",
    "Roadmapping",
    "Requirements Gathering",
    "A/B Testing",
    "KPI & Product Metrics",
    "Agile/Scrum",
    "Jira",
    "Figma",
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
  "Data & Analytics": [
    "Tableau",
    "SQL",
    "Pandas",
    "Exploratory Data Analysis",
    "Data Visualisation",
  ],
};

/* The Skills card asks what the job needs. Six tasks, in order from product to
   code. `kind` picks the colour, as for projects (curry, grape, bag blue); the
   second task of each colour is marked with a circle instead of a square.
   `skills` are named exactly as above. `work` names the projects (by title) and
   jobs (by organisation) that show the task, and must really show it. */
const TASK_LIST = [
  {
    name: "Shape a product",
    kind: "design",
    skills: [
      "Product Strategy",
      "Roadmapping",
      "Requirements Gathering",
      "KPI & Product Metrics",
      "Figma",
    ],
    work: ["Shopee", "AfterClass Hackathon UI"],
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
    work: ["MaritimeRiskCare"],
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
      "ClearPass",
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
      "HeartSync",
      "Infoguard",
    ],
  },
  {
    name: "Ship it",
    kind: "eng",
    skills: ["Docker", "AWS", "Agile/Scrum", "Jira"],
    work: ["MindFlex Education", "AI Contract Review Platform", "TaskAllinOne"],
  },
];
export const tasks = TASK_LIST.map((t, i) => ({
  ...t,
  round: TASK_LIST.slice(0, i).some((x) => x.kind === t.kind),
}));

export const experience = [
  {
    period: "Sep 2026 — Dec 2026",
    role: "Product Management Intern",
    org: "Shopee",
    text: "Work on Search & Recommendation initiatives across A/B testing, data-driven rollout decisions and cross-functional feature, including cross-business use cases for Monee and ShopeeFood",
  },
  {
    period: "May 2026 — Aug 2026",
    role: "Business Product Management Intern",
    org: "Shopee",
    text: "Supported end-to-end product lifecycle across cross-functional teams including requirement gathering, KPI tracking, feature rollout support and iterative product improvement",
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

/* Which cai fan dish each project is served as; the kind picks the 3D model in
   BoxScene. There are more projects than dishes, so some share one: two that
   share must never be on the same role's table below. */
const DISH = {
  "AI Contract Review Platform": "sweetsour",
  TaskAllinOne: "tomatoegg",
  HeartSync: "eggplant",
  ClearPass: "steamedegg",
  "AfterClass Hackathon UI": "eggtofu",
  MaritimeRiskCare: "cabbage",
  "Little Island": "cabbage",
  Infoguard: "curry",
  "Portfolio Website": "curry",
  MakanSimi: "friedchicken",
  "A/B Test Analyser": "friedchicken",
  CloudPantry: "frenchbean",
  "UAT Test Case Generator": "frenchbean",
};

/* What is served for each role: three projects in the box, each with the skill
   it shows (the first takes the large space), and six on the side plates, left
   to right. The rest are in the Projects list. To add a role, add it here: its
   button in the welcome appears by itself. */
const MENU = {
  "Product Manager": {
    box: {
      "A/B Test Analyser": "Data analysis",
      "UAT Test Case Generator": "Requirements and testing",
      "AfterClass Hackathon UI": "Product design",
    },
    plates: [
      "Infoguard",
      "AI Contract Review Platform",
      "Little Island",
      "TaskAllinOne",
      "ClearPass",
      "HeartSync",
    ],
  },
  "AI Engineer": {
    box: {
      "AI Contract Review Platform": "LLMs and OCR",
      "UAT Test Case Generator": "AI automation",
      MaritimeRiskCare: "Data mining",
    },
    plates: [
      "A/B Test Analyser",
      "Infoguard",
      "TaskAllinOne",
      "HeartSync",
      "ClearPass",
      "AfterClass Hackathon UI",
    ],
  },
  "Software Engineer": {
    box: {
      "Little Island": "Game and 3D",
      "Portfolio Website": "Interactive front end",
      TaskAllinOne: "Full-stack",
    },
    plates: [
      "AI Contract Review Platform",
      "CloudPantry",
      "MakanSimi",
      "HeartSync",
      "ClearPass",
      "AfterClass Hackathon UI",
    ],
  },
};
export const welcomeRoles = Object.keys(MENU);

const ZOOM = {
  Infoguard: 1.5,
  Artify: 1.5,
  "Cathay Cineplex Digital Transformation": 1.5,
};
/* The kind of work each project shows (colour-coded, see DESIGN.md). Awards
   show only in the project's own card (`achievement` in projects.js). */
const DISCIPLINE = {
  "AI Contract Review Platform": "ai",
  ClearPass: "ai",
  "A/B Test Analyser": "ai",
  "UAT Test Case Generator": "ai",
  MaritimeRiskCare: "ai",
  "AfterClass Hackathon UI": "design",
  Artify: "design",
  "Cathay Cineplex Digital Transformation": "design",
};
const all = projects.map((p) => ({
  ...p,
  kind: DISH[p.title],
  zoom: ZOOM[p.title],
  discipline: DISCIPLINE[p.title] || "eng",
}));
const named = (title) => all.find((p) => p.title === title);

/* A role's table: `featured` in the box, `sides` on the plates, `moreWork` only
   in the Projects list, and `all` of them in that order. Worked out once per
   role, so a project is the same object every time. */
const MENUS = Object.fromEntries(
  Object.entries(MENU).map(([role, { box, plates }]) => {
    const featured = Object.keys(box).map(named);
    const sides = plates.map(named);
    const moreWork = all.filter(
      (p) => !featured.includes(p) && !sides.includes(p),
    );
    return [
      role,
      {
        featured,
        sides,
        moreWork,
        all: [...featured, ...sides, ...moreWork],
        shows: Object.values(box),
      },
    ];
  }),
);
export const menuFor = (role) => MENUS[role] || MENUS[welcomeRoles[0]];

/* Skills are served as the two sauces. The Skills panel lists the groups in
   this order: the same order as ROLES, then data. */
export const sauces = [
  {
    name: "Sambal",
    groups: ["Product Management", "AI & Machine Learning"],
  },
  {
    name: "Curry",
    groups: ["Software Development", "Data & Analytics"],
  },
];

/* Stall voice clips. Put recordings in public/audio/ and set the paths here,
   e.g. "/audio/xiao-mei.mp3". While a slot is null a short chime plays instead. */
export const VOICE = { xiaomei: null, zhege: null, nage: null };
