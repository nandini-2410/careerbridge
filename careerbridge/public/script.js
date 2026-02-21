let logicScore=0;
let creativityScore=0;
let practiceScore=0;
let personalityScore=0;
let aptitudeScore=0;
let domainScore=0;
let technicalScore=0;

let currentDomain="AI";

let aptitudeAnswers=[4,2,3,3,3,1];

function submitTest(){

logicScore=7;
creativityScore=6;
practiceScore=5;
personalityScore=6;
aptitudeScore=5;
domainScore=7;
technicalScore=6;

let abilityScore=
logicScore+
creativityScore+
practiceScore+
personalityScore+
aptitudeScore+
domainScore+
technicalScore;

fetch("/analyseStudent",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
logic:logicScore,
creativity:creativityScore,
practice:practiceScore,
personality:personalityScore,
technical:technicalScore,
domainKnowledge:domainScore,
ability:abilityScore,
domain:currentDomain
})
})
.then(res=>res.json())
.then(data=>{

localStorage.setItem("analysis",JSON.stringify(data));

window.location="result.html";

});

}








/* =======================
 PART 1: PERSONALITY QUESTIONS
======================= */
let personalityQuestions = [
{
q:"When solving a problem, you prefer:",
options:["Logical step-by-step analysis","Creative brainstorming","Trying practical solutions","Asking others for opinions"]
},
{
q:"You make decisions mainly using:",
options:["Data and facts","Intuition and feelings","Past experience","Advice from others"]
},
{
q:"In a group project, you usually:",
options:["Analyze and plan","Generate ideas","Implement tasks","Coordinate team"]
},
{
q:"You prefer tasks that are:",
options:["Structured","Open-ended","Hands-on","Team-oriented"]
},
{
q:"Your brain works more like:",
options:["A logical machine","An imaginative artist","A practical engineer","A social leader"]
},
{
q:"When stressed, you:",
options:["Analyze the situation","Escape into creative work","Take action to fix it","Talk to others"]
},
{
q:"You feel most satisfied when:",
options:["Solving puzzles","Creating something new","Building something","Helping others"]
},
{
q:"Your strongest trait is:",
options:["Logic","Creativity","Practicality","Communication"]
},
{
q:"You prefer learning by:",
options:["Reading and analyzing","Visualizing ideas","Practicing","Discussing"]
},
{
q:"You enjoy working:",
options:["Alone","Independently but creatively","On real tasks","With people"]
},
{
q:"You prefer careers that involve:",
options:["Research and analysis","Design and innovation","Engineering and building","Teaching/Management"]
},
{
q:"Your motivation comes from:",
options:["Problem solving","Innovation","Achieving results","Social impact"]
}
];

/* =======================
 PART 2: APTITUDE QUESTIONS
======================= */
let aptitudeQuestions = [
{
q:"If all roses are flowers and some flowers are red, then:",
options:["All roses are red","Some roses are red","Some flowers are red","None of the above"]
},
{
q:"Find the next number: 2, 4, 8, 16, ?",
options:["18","20","24","32"]
},
{
q:"A is taller than B, B is taller than C. Who is shortest?",
options:["A","B","C","Cannot say"]
},
{
q:"Which is the odd one out?",
options:["CPU","RAM","Hard Disk","Monitor"]
},
{
q:"If CAT = 24, DOG = ? (A=1, B=2...)",
options:["26","24","20","26"]   // correct is 26
},
{
q:"If today is Monday, what day after 10 days?",
options:["Wednesday","Thursday","Friday","Saturday"]
},
{
q:"1, 4, 9, 16, 25, ?",
options:["30","36","40","49"]
},
{
q:"Which is NOT a prime number?",
options:["11","13","21","17"]
},
{
q:"If x = 5, what is x² + 2x?",
options:["35","25","15","30"]
},
{
q:"If all engineers are students and some students are artists, then:",
options:["All engineers are artists","Some engineers are artists","Some students are artists","None"]
}
];

/* =======================
 PART 3: DOMAIN QUESTIONS
======================= */
let domainQuestions = {
AI:[
"I am interested in creating intelligent systems.",
"I like machine learning algorithms.",
"I enjoy mathematics and statistics.",
"I want to build AI models.",
"I like Python programming.",
"I want to research AI.",
"I like robotics and automation.",
"I want to work in AI industry."
],

Cloud:[
"I like working with AWS/Azure/GCP.",
"I want to deploy applications on cloud.",
"I like DevOps tools.",
"I want to manage servers.",
"I like distributed systems.",
"I want to become cloud engineer.",
"I like virtualization.",
"I like cloud security."
],

Cyber:[
"I like ethical hacking.",
"I want to learn penetration testing.",
"I like cryptography.",
"I want to protect systems.",
"I like cyber forensics.",
"I enjoy security tools.",
"I want cybersecurity job.",
"I like network security."
],

Data:[
"I like analyzing data.",
"I enjoy statistics.",
"I like Python/Excel.",
"I want to build predictive models.",
"I like dashboards.",
"I want to become data scientist.",
"I like SQL queries.",
"I enjoy research."
],

Software:[
"I like coding.",
"I enjoy debugging.",
"I like OOP concepts.",
"I want software engineering job.",
"I like teamwork coding.",
"I want to build applications.",
"I like learning new languages.",
"I enjoy programming challenges."
],

FullStack:[
"I like HTML CSS JS.",
"I want backend development.",
"I like UI design.",
"I want to build websites.",
"I like databases.",
"I enjoy React/Angular.",
"I like REST APIs.",
"I want full stack job."
],

IoT:[
"I like sensors and hardware.",
"I want Arduino projects.",
"I like smart devices.",
"I enjoy embedded systems.",
"I want IoT career.",
"I like robotics.",
"I enjoy hardware programming.",
"I like automation."
],

Mobile:[
"I like Android/iOS development.",
"I want to build mobile apps.",
"I like Flutter/React Native.",
"I like mobile UI design.",
"I want to publish apps.",
"I like debugging apps.",
"I enjoy mobile coding.",
"I want mobile developer job."
]
};

/* =======================
 ALERT FUNCTION
======================= */
function showAlert(msg){
document.getElementById("alertMsg").innerText = msg;
document.getElementById("customAlert").style.display = "block";
}
function closeAlert(){
document.getElementById("customAlert").style.display = "none";
}

/* =======================
 START TEST
======================= */
function startTest(domain){
let name = document.getElementById("userName").value;
if(name==""){
showAlert("Please enter your name!");
return;
}

currentDomain = domain;
document.getElementById("homePage").classList.add("hidden");
document.getElementById("questionPage").classList.remove("hidden");
document.getElementById("domainTitle").innerText = domain + " Career Test";

let qDiv = document.getElementById("questions");
qDiv.innerHTML = "";

let allQuestions = [...personalityQuestions, ...aptitudeQuestions];
allQuestions.forEach((obj,i)=>{
qDiv.innerHTML += createMCQ(obj.q, obj.options, i);
});

domainQuestions[domain].forEach((q,i)=>{
let index = allQuestions.length + i;
qDiv.innerHTML += createMCQ(q, ["Strongly Agree","Agree","Neutral","Disagree"], index);
});
}

/* =======================
 QUESTION TEMPLATE
======================= */
function createMCQ(question, options, index){
let html = `<p>${index+1}. ${question}</p>`;
options.forEach((opt,j)=>{
html += `
<label>
<input type="radio" name="q${index}" value="${j+1}">
${String.fromCharCode(65+j)}) ${opt}
</label>
`;
});
html += "<br>";
return html;
}

/* =======================
 SUBMIT TEST
======================= */
function submitTest(){

logicScore=0;
creativityScore=0;
practiceScore=0;
personalityScore=0;
aptitudeScore=0;
domainScore=0;
technicalScore=0;

// PERSONALITY
for(let i=0;i<personalityQuestions.length;i++){

let opts=document.getElementsByName("q"+i);

for(let o of opts){

if(o.checked){

if(o.value=="1") logicScore+=2;
if(o.value=="2") creativityScore+=2;
if(o.value=="3") practiceScore+=2;
if(o.value=="4") personalityScore+=2;

}

}
}

// APTITUDE
for(let i=0;i<aptitudeQuestions.length;i++){

let index=personalityQuestions.length+i;
let opts=document.getElementsByName("q"+index);

for(let o of opts){

if(o.checked){

if(parseInt(o.value)==aptitudeAnswers[i]){
aptitudeScore+=3;
}

}

}
}

// DOMAIN
let startIndex=personalityQuestions.length+aptitudeQuestions.length;
let dAns=domainAnswers[currentDomain];

for(let i=0;i<dAns.length;i++){

let index=startIndex+i;
let opts=document.getElementsByName("q"+index);

for(let o of opts){

if(o.checked){

if(parseInt(o.value)==dAns[i]){
domainScore+=3;
technicalScore+=2;
}

}

}
}

let abilityScore =
logicScore +
creativityScore +
practiceScore +
personalityScore +
aptitudeScore +
domainScore +
technicalScore;

fetch("/analyseStudent", {
    method: "POST",
    headers: {
        "Content-Type": "application/json"
    },
    body: JSON.stringify({
        domain: currentDomain,
        logic: logicScore,
        creativity: creativityScore,
        practice: practiceScore,
        personality: personalityScore,
        technical: technicalScore,
        domainKnowledge: domainScore,
        ability: abilityScore
    })
})
.then(res => res.json())
.then(data => {

    // store response in localStorage
    localStorage.setItem("analysis", JSON.stringify(data));

    // go to result page
    window.location = "result.html";

});
}