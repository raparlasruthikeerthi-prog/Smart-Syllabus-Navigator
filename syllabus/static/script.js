function generatePlan() {

    let text = document.getElementById("textInput").value;
    let days = parseInt(document.getElementById("daysInput").value);

    if (!text || !days) {
        alert("Please enter topics and number of days");
        return;
    }

    let topics = text.split(",").map(t => t.trim());

    let topicsPerDay = Math.ceil(topics.length / days);
    let plan = [];

    let i = 0;
    for (let d = 1; d <= days; d++) {
        let dayTopics = topics.slice(i, i + topicsPerDay);
        if (dayTopics.length > 0) {
            plan.push(`Day ${d}: ${dayTopics.join(", ")}`);
        }
        i += topicsPerDay;
    }
    console.log(plan);
    // Generate YouTube links
let videosList = document.getElementById("videos");
videosList.innerHTML = "";

topics.forEach(t => {
    let li = document.createElement("li");

    let query = t.replace(/ /g, "+") + "+lecture";
    let url = "https://www.youtube.com/results?search_query=" + query;

    li.innerHTML = `<a href="${url}" target="_blank">${t} Video</a>`;
    videosList.appendChild(li);
});
    // show topics
    let topicsList = document.getElementById("topics");
    topicsList.innerHTML = "";
    topics.forEach(t => {
        let li = document.createElement("li");
        li.textContent = t;
        topicsList.appendChild(li);
    });

    // show plan
    document.getElementById("plan").innerHTML = plan.join("<br>");
}