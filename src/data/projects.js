import littleIslandImg from "../assets/shots/littleisland.webp";
import littleIslandImg2 from "../assets/shots/littleisland-2.webp";
import littleIslandImg3 from "../assets/shots/littleisland-3.webp";
import littleIslandImg4 from "../assets/shots/littleisland-4.webp";
import portfolioImg from "../assets/shots/portfolio.webp";
import portfolioImg2 from "../assets/shots/portfolio-2.webp";
import portfolioImg3 from "../assets/shots/portfolio-3.webp";
import aithenaImg from "../assets/shots/aithena.webp";
import aithenaImg2 from "../assets/shots/aithena-2.webp";
import aithenaImg3 from "../assets/shots/aithena-3.webp";
import aithenaImg4 from "../assets/shots/aithena-4.webp";
import aithenaImg5 from "../assets/shots/aithena-5.webp";
import taskAllinOneImg from "../assets/shots/taskallinone.webp";
import taskAllinOneImg2 from "../assets/shots/taskallinone-2.webp";
import taskAllinOneImg3 from "../assets/shots/taskallinone-3.webp";
import maritimeRiskCareImg from "../assets/shots/maritimeriskcare.webp";
import maritimeRiskCareImg2 from "../assets/shots/maritimeriskcare-2.webp";
import maritimeRiskCareImg3 from "../assets/shots/maritimeriskcare-3.webp";
import heartSyncImg from "../assets/shots/heartsync.webp";
import heartSyncImg2 from "../assets/shots/heartsync-2.webp";
import heartSyncImg3 from "../assets/shots/heartsync-3.webp";
import heartSyncImg4 from "../assets/shots/heartsync-4.webp";
import makanSimiImg from "../assets/shots/makansimi.webp";
import makanSimiImg2 from "../assets/shots/makansimi-2.webp";
import makanSimiImg3 from "../assets/shots/makansimi-3.webp";
import makanSimiImg4 from "../assets/shots/makansimi-4.webp";
import makanSimiImg5 from "../assets/shots/makansimi-5.webp";
import cloudPantryImg from "../assets/shots/cloudpantry.webp";
import cloudPantryImg2 from "../assets/shots/cloudpantry-2.webp";
import cloudPantryImg3 from "../assets/shots/cloudpantry-3.webp";
import cloudPantryImg4 from "../assets/shots/cloudpantry-4.webp";
import cloudPantryImg5 from "../assets/shots/cloudpantry-5.webp";
import clearPassImg from "../assets/shots/clearpass.webp";
import clearPassImg2 from "../assets/shots/clearpass-2.webp";
import clearPassImg3 from "../assets/shots/clearpass-3.webp";
import clearPassImg4 from "../assets/shots/clearpass-4.webp";
import clearPassImg5 from "../assets/shots/clearpass-5.webp";
import infoguardImg from "../assets/shots/infoguard.webp";
import infoguardImg2 from "../assets/shots/infoguard-2.webp";
import infoguardImg3 from "../assets/shots/infoguard-3.webp";
import afterclassImg from "../assets/shots/afterclass.webp";
import afterclassImg2 from "../assets/shots/afterclass-2.webp";
import afterclassImg3 from "../assets/shots/afterclass-3.webp";
import afterclassImg4 from "../assets/shots/afterclass-4.webp";
import artifyImg from "../assets/shots/artify.webp";
import artifyImg2 from "../assets/shots/artify-2.webp";
import artifyImg3 from "../assets/shots/artify-3.webp";
import cathayImg from "../assets/shots/cathay.webp";
import cathayImg2 from "../assets/shots/cathay-2.webp";
import cathayImg3 from "../assets/shots/cathay-3.webp";
import cathayImg4 from "../assets/shots/cathay-4.webp";

/* `hidden`: kept here, but not shown anywhere on the site. To bring one back,
   remove the line, then give it a dish and a place on each role's table in
   site.js.
   `part`: what Xing Ying did, one line each.
   `images`: each picture and its caption. The first is the overview,
   with the project's main selling point as its headline; the rest show one
   feature each. */
const projects = [
  {
    title: "A/B Test Analyser",
    category: "Shopee Internal Tool",
    description:
      "An AI tool that turns uploaded A/B test data into a full rollout analysis with insights. Product managers used to do this by hand with pivot tables in 1 to 2 hours, and now it takes about 2 minutes. Completed and integrated with the company's internal tools.",
    part: [
      "Built it as a Claude skill: a product manager uploads the test data and answers a few questions",
      "Turns the results into a full rollout analysis, with the insights behind it",
      "Connected it to the team's internal sites through MCP",
    ],
    tech: ["Claude Skills", "MCP", "A/B Testing"],
  },
  {
    title: "UAT Test Case Generator",
    category: "Shopee Internal Tool",
    description:
      "An AI tool that turns a Product Requirements Document (PRD) into UAT test cases, with Figma screenshots of the expected behaviour. Previously, writing them took 1 to 2 hours and it now takes about 3 minutes. Completed and integrated with the company's internal tools.",
    part: [
      "Built it as a Claude skill that reads the PRD and a few details about the feature",
      "Writes the test cases needed before a rollout",
      "Adds screenshots of the expected behaviour from Figma, through MCP",
    ],
    tech: ["Claude Skills", "MCP", "Figma"],
  },
  {
    title: "Little Island",
    category: "Game",
    status: "In progress",
    description:
      "A cosy island game for short daily sessions on a phone or laptop: harvest wood, complete daily quests, decorate, expand the land and welcome animals.",
    part: [
      "My own project, from the game design document to the live game",
      "Designed the daily loop: three quests, a shop and a growing island, with no penalty for missing a day",
      "Built the 3D world: day and night, water, and animals that find their own way around",
    ],
    images: [
      [
        littleIslandImg,
        "A small island that gives you something to do each day",
      ],
      [littleIslandImg2, "Three new quests a day, with a gift for finishing"],
      [littleIslandImg3, "Spend stars on trees, decor, buildings and land"],
      [littleIslandImg4, "Edit mode: move things around to design the island"],
    ],
    tech: ["React", "TypeScript", "Three.js", "Zustand", "Vite"],
    playUrl: "https://little-island-swart.vercel.app",
  },
  {
    title: "Portfolio Website",
    hidden: true,
    category: "Web App",
    description:
      "This website, designed and built as one interactive 3D scene that works with a mouse, a keyboard or touch.",
    images: [
      [portfolioImg, "A cai fan box you can walk around in 3D"],
      [portfolioImg2, "Pick a role, and the box fills with matching projects"],
      [portfolioImg3, "Each part of the box opens a section"],
    ],
    tech: ["React", "Three.js", "React Three Fiber", "Tailwind CSS"],
    githubUrl: "https://github.com/xingyinggg/lauxingying",
  },
  {
    title: "AI Contract Review Platform",
    category: "Final Year Project",
    sponsor: "AITHENA",
    description:
      "An AI-powered contract review platform with document ingestion, OCR, classification and structured clause extraction, combining rule-based validation with LLM analysis and masking PII before external LLM calls.",
    part: [
      "Defined the product requirements and the UI, and analysed the user testing survey",
      "Built LLM checks for pay, leave and missing terms, and measured them on labelled contracts",
      "Worked on extraction: reading Word files and splitting a contract into clauses",
      "Found and masked personal data before anything reaches the LLM",
    ],
    images: [
      [aithenaImg, "The contract, with every problem listed beside it"],
      [aithenaImg2, "Finds a clause that breaks the law and suggests a fix"],
      [aithenaImg3, "Spots what is missing and drafts the clause to add"],
      [aithenaImg4, "Scores the contract on pay, leave, notice and hours"],
      [aithenaImg5, "Exports the contract with comments and fixes"],
    ],
    tech: [
      "React",
      "TypeScript",
      "Express",
      "Python",
      "PostgreSQL",
      "Docker",
      "AWS",
      "OpenRouter",
    ],
  },
  {
    title: "TaskAllinOne",
    category: "Web App",
    description:
      "A full-stack task and project management platform for HR, Manager and Staffs to manage their work and collaborate effectively.",
    part: [
      "Scrum Master: led how the team planned and delivered the work",
      "Projects: creating and managing them, from the database to the screen",
      "Assignment: who each task belongs to, with unassigned ones flagged",
      "Notifications: an alert when a task is assigned, and before it is due",
      "Deadlines: overdue and upcoming tasks highlighted",
      "Testing: unit and integration tests, with 86% unit test coverage",
    ],
    images: [
      [taskAllinOneImg, "The dashboard: what is active, overdue and coming up"],
      [taskAllinOneImg2, "The month's tasks on one calendar"],
      [taskAllinOneImg3, "One task: who, what and by when"],
    ],
    tech: ["Next.js", "Express", "Supabase", "Jira"],
    githubUrl: "https://github.com/xingyinggg/ColdStorage",
  },
  {
    title: "MaritimeRiskCare",
    category: "Data Analytics",
    description:
      "A data mining project to examine maritime risk in terms of weather, piracy incidents and vessel collisions.",
    part: [
      "Weather data pipeline: matched ship positions with waves, currents and wind",
      "Exploratory analysis: cleaning, clustering, and patterns by time and place",
      "Models: compared Random Forest, XGBoost, Logistic Regression and Decision Tree to classify weather risk",
    ],
    images: [
      [maritimeRiskCareImg, "Where: three zones had 78% of all pirate attacks"],
      [maritimeRiskCareImg2, "When: attacks peaked in 2000 and 2010"],
      [maritimeRiskCareImg3, "How: ships at anchor were attacked most"],
    ],
    tech: ["Python", "Pandas", "Matplotlib", "Seaborn", "Jupyter Notebook"],
    githubUrl: "https://github.com/zuweii/datamining",
  },
  {
    title: "HeartSync",
    hidden: true,
    category: "Web App",
    description:
      "An AWS cloud-based health monitoring system that collects, analyses, and visualizes real-time heart rate data from wearable devices to provide insights and alerts for users.",
    images: [
      [heartSyncImg, "All critical alerts at a glance"],
      [heartSyncImg2, "One patient's alert, with their vital signs"],
      [heartSyncImg3, "Heart rate over the day"],
      [heartSyncImg4, "Every patient's vital signs in one list"],
    ],
    tech: ["React", "Node.js", "AWS Lambda", "DynamoDB", "IoT"],
  },
  {
    title: "MakanSimi",
    hidden: true,
    category: "Web App",
    description:
      "A full-stack platform that helps friend groups plan and coordinate makan outings with ease, no more messy group chats.",
    images: [
      [makanSimiImg, "A group food planner for friends in Singapore"],
      [makanSimiImg2, "Everyone picks when they are free"],
      [makanSimiImg3, "Then the areas they can meet in"],
      [makanSimiImg4, "And the food they feel like eating"],
      [makanSimiImg5, "Search places by budget, cuisine and area"],
    ],
    tech: ["Vue.js", "Bootstrap", "Firebase", "Node.js"],
    demoVideo: "https://youtu.be/6YhSaUao1f4?si=dSnTL5-3waReyAkA",
  },
  {
    title: "CloudPantry",
    category: "Web App",
    description:
      "A donation logistics system that automates food allocation between donors, charities, and recipients to reduce waste and improve outreach.",
    part: [
      "Built the route service, from a list of households to one delivery order",
      "Turned addresses into map points, then compared driving distances using OneMap",
      "Ordered the stops from the charity outwards, always to the nearest one next",
    ],
    images: [
      [cloudPantryImg, "Each household's food, in the best delivery order"],
      [cloudPantryImg2, "Who needs food, and what they can eat"],
      [cloudPantryImg3, "What is in stock, soonest to expire first"],
      [cloudPantryImg4, "What partner charities have to spare"],
      [
        cloudPantryImg5,
        "Charities ask each other for food, and accept or reject",
      ],
    ],
    tech: [
      "React",
      "Tailwind CSS",
      "Docker",
      "Flask",
      "OutSystems",
      "Supabase",
    ],
    demoVideo: "https://youtu.be/UKpQZBsyxBs",
  },
  {
    title: "ClearPass",
    hidden: true,
    category: "Web App",
    description:
      "Upload, crop, and auto-remove photo backgrounds to create ICA-compliant passport photos using OpenCV and U2-Net.",
    part: [
      "Face detection, to place the crop",
      "Plain background colours",
      "Cropping to official passport sizes",
      "Downloading the finished photo",
    ],
    images: [
      [clearPassImg, "Before and after: a real result from the app"],
      [clearPassImg2, "Removes the background and adds a new colour"],
      [clearPassImg3, "Adjust brightness, contrast and saturation"],
      [clearPassImg4, "Crop to the official passport size"],
      [clearPassImg5, "Download the finished 35 × 45 mm photo"],
    ],
    tech: [
      "React",
      "Spring Boot",
      "OpenCV",
      "U2-Net",
      "Haar Classifier",
      "OOP",
    ],
    demoVideo: "https://youtu.be/YMXRGslnNRk",
  },
  {
    title: "Infoguard",
    category: "Hackathon",
    description:
      "An all-in-one platform to detect scams and misinformation, combining content analysis, scam alerts, and educational tools.",
    part: [
      "Notifications: asking permission, registering the phone and receiving alerts",
      "Set up the app's first screens, routing and navigation bar",
    ],
    images: [
      [infoguardImg, "Paste a headline or message to check it"],
      [infoguardImg2, "Home: latest alerts, scanner, quiz and reports"],
      [infoguardImg3, "Checks fake news and deepfakes"],
    ],
    tech: ["React Native", "Node.js", "Expo Go", "Firebase"],
    figmaUrl:
      "https://www.figma.com/proto/J7PYb6tOpbcfvtnhfij8r8/CODE_EXP-2025?node-id=134-3320&p=f&t=dtikBaHDJSUxFu3G-1&scaling=scale-down&content-scaling=fixed&page-id=11%3A4&starting-point-node-id=134%3A3320",
    demoVideo: "https://youtu.be/p4sRmddvLgw",
    achievement: "DSTA CODE_EXP 2025 Finalist",
  },
  {
    title: "AfterClass Hackathon UI",
    category: "Hackathon",
    description:
      "A redesign of SMU’s bidding system with features like strategy toggles and mascot-assisted UX to help students manage their e$ more effectively.",
    part: [
      "Redesigned the bidding screens in Figma",
      "Saved bid plans, from safe to balanced, each with a confidence level",
      "A graph that shows how long the e$ will last",
      "A bid history that compares suggested and actual bids",
    ],
    images: [
      [afterclassImg, "Saved bid plans, from safe to balanced"],
      [afterclassImg2, "See how long your e$ will last"],
      [afterclassImg3, "Past bids: suggested against actual"],
      [afterclassImg4, "Find courses by name, basket or past searches"],
    ],
    tech: ["Figma", "UI/UX", "Product Design"],
    figmaUrl:
      "https://www.figma.com/proto/iUvrAvpnF1U8KagkvcCxGD/beforeclass-AfterClass-Design-Submission?node-id=3488-1582&p=f&t=IL3NEacPWlzX7nW6-1&scaling=min-zoom&content-scaling=fixed&page-id=1%3A593&starting-point-node-id=3488%3A1582&show-proto-sidebar=1",
    achievement: "6th Place",
  },
  {
    title: "Artify",
    hidden: true,
    category: "Mobile App Design",
    description:
      "A mobile app that connects creative professionals in Singapore, enabling them to collaborate, showcase work, and find new opportunities.",
    images: [
      [artifyImg, "Find creatives, then see their work"],
      [artifyImg2, "Events to join and creatives to discover"],
      [artifyImg3, "Chat to start working together"],
    ],
    tech: ["Figma", "UI/UX", "Product Design"],
    demoVideo: "https://youtube.com/shorts/NQrLds2fOOs?feature=share",
    figmaUrl:
      "https://www.figma.com/proto/ZzZ2zc9C6Lr2Yy3u7KmWcD/Artify?node-id=135-344&p=f&t=gyaueMlr1mLVk290-1&scaling=scale-down&content-scaling=fixed&page-id=3%3A2&starting-point-node-id=135%3A344&show-proto-sidebar=1",
  },
  {
    title: "Cathay Cineplex Digital Transformation",
    hidden: true,
    category: "Mobile App Design",
    description:
      "A conceptual revamp of Cathay's mobile app to improve booking experience, streamline membership, and adapt to changing user behaviors.",
    images: [
      [cathayImg, "Home and student deals"],
      [cathayImg2, "Cheaper weekday tickets for students"],
      [cathayImg3, "Swipe right on films to pick one with friends"],
      [cathayImg4, "Play a game with your ticket to win vouchers"],
    ],
    tech: ["Figma", "UI/UX", "Product Design"],
    figmaUrl:
      "https://www.figma.com/proto/lWnMS45ZyJqTSjPf2r5ndo/Cathay?node-id=354-4650&p=f&t=VjfJ2ptRR5YfCP05-1&scaling=scale-down&content-scaling=fixed&page-id=1%3A6&starting-point-node-id=354%3A4650",
  },
];

export default projects;
