"use strict";

const careers = [
  {name:"Backend Developer",description:"Build APIs, databases, and server-side applications.",skills:["Python","SQL","FastAPI","Git","Docker"],jobs:["Junior Backend Developer","API Developer"]},
  {name:"Frontend Developer",description:"Create interactive and accessible website interfaces.",skills:["HTML","CSS","JavaScript","React"],jobs:["Frontend Developer","Web Developer"]},
  {name:"Full Stack Developer",description:"Build both the user interface and server-side functionality of applications.",skills:["HTML","CSS","JavaScript","Python","SQL"],jobs:["Full Stack Developer","Web Application Developer"]},
  {name:"Data Analyst",description:"Transform data into useful insights, dashboards, and reports.",skills:["Excel","SQL","Python","Power BI"],jobs:["Data Analyst","Reporting Analyst"]},
  {name:"Data Scientist",description:"Apply statistics and programming to discover patterns in data.",skills:["Python","Statistics","Machine Learning"],jobs:["Junior Data Scientist","Data Science Associate"]},
  {name:"Machine Learning Engineer",description:"Develop and deploy systems that learn from data.",skills:["Python","Machine Learning","Statistics","Docker"],jobs:["Machine Learning Engineer","AI Developer"]},
  {name:"Cybersecurity Analyst",description:"Protect computer networks and investigate security threats.",skills:["Networking","Linux","Cybersecurity"],jobs:["Security Analyst","SOC Analyst"]},
  {name:"DevOps Engineer",description:"Automate software deployment and maintain infrastructure.",skills:["Linux","Docker","Kubernetes","Git"],jobs:["DevOps Engineer","Cloud Operations Associate"]},
  {name:"Embedded Systems Engineer",description:"Program microcontrollers and electronic devices.",skills:["Microcontrollers","Control Systems"],jobs:["Embedded Systems Engineer","Firmware Developer"]},
  {name:"Electrical Engineer",description:"Design and analyze electrical systems and equipment.",skills:["MATLAB","Control Systems"],jobs:["Electrical Design Engineer","Graduate Electrical Engineer"]},
  {name:"Automation Engineer",description:"Build and maintain automated industrial control systems.",skills:["PLC","Control Systems","MATLAB"],jobs:["Automation Engineer","Controls Engineer"]},
  {name:"UI/UX Designer",description:"Design intuitive interfaces and user experiences.",skills:["Figma"],jobs:["UI Designer","Junior UX Designer"]},
  {name:"Financial Analyst",description:"Analyze financial performance and support business decisions.",skills:["Excel","Statistics","Power BI"],jobs:["Junior Financial Analyst","Finance Analyst"]},
  {name:"Digital Marketing Specialist",description:"Plan online marketing campaigns and measure performance.",skills:["Excel","Data Analysis"],jobs:["Digital Marketing Specialist","Marketing Coordinator"]},
  {name:"Project Manager",description:"Plan projects, coordinate teams, and manage deadlines.",skills:["Project Management","Excel"],jobs:["Project Coordinator","Junior Project Analyst"]}
];

document.addEventListener("DOMContentLoaded", () => {
  const grid = document.getElementById("careerGrid");
  const intro = document.querySelector(".explore-intro");

  if (!grid || !intro) {
    console.error("Missing careerGrid or explore-intro.");
    return;
  }

  const search = document.createElement("input");
  search.type = "search";
  search.className = "career-search";
  search.placeholder = "Search careers or skills...";
  search.setAttribute("aria-label", "Search careers or skills");
  intro.after(search);

  function render(query = "") {
    grid.replaceChildren();
    const term = query.toLowerCase().trim();

    const matches = careers.filter(c =>
      [c.name, c.description, ...c.skills, ...c.jobs]
        .some(value => value.toLowerCase().includes(term))
    );

    matches.forEach(career => {
      const card = document.createElement("article");
      card.className = "career-item";

      const heading = document.createElement("h2");
      heading.textContent = career.name;

      const description = document.createElement("p");
      description.textContent = career.description;

      const details = document.createElement("details");
      const summary = document.createElement("summary");
      summary.textContent = "Explore this career";

      const skillsTitle = document.createElement("h3");
      skillsTitle.textContent = "Skills to learn";
      const skillsList = document.createElement("ul");
      career.skills.forEach(skill => {
        const li = document.createElement("li");
        li.textContent = skill;
        skillsList.appendChild(li);
      });

      const jobsTitle = document.createElement("h3");
      jobsTitle.textContent = "Possible job opportunities";
      const jobsList = document.createElement("ul");
      career.jobs.forEach(job => {
        const li = document.createElement("li");
        li.textContent = job;
        jobsList.appendChild(li);
      });

      details.append(summary, skillsTitle, skillsList, jobsTitle, jobsList);
      card.append(heading, description, details);
      grid.appendChild(card);
    });

    if (matches.length === 0) {
      const empty = document.createElement("p");
      empty.textContent = "No careers found. Try another search.";
      grid.appendChild(empty);
    }
  }

  search.addEventListener("input", () => render(search.value));
  render();
});
