async function generatePlan() {

    const data = {

        exam_name:
            document.getElementById("exam_name").value,

        subjects:
            document.getElementById("subjects").value,

        exam_date:
            document.getElementById("exam_date").value,

        study_hours:
            document.getElementById("study_hours").value,

        weak_subjects:
            document.getElementById("weak_subjects").value
    };

    const response = await fetch("/generate", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify(data)
    });

    const result = await response.json();

    let output = "";

    let totalSubjects = 0;

    for (let key in result) {

        output += `
            <p>
                <strong>${key}</strong> :
                ${result[key]}
            </p>
        `;

        if (
            key !== "Revision" &&
            key !== "Mock Test" &&
            key !== "Days Left"
        ) {
            totalSubjects++;
        }
    }

    document.getElementById("output").innerHTML = output;
    document.getElementById("daysLeftCard")
.innerHTML = result["Days Left"];

document.getElementById("subjectsCard")
.innerHTML = totalSubjects;

document.getElementById("hoursCard")
.innerHTML = data.study_hours;

    // Progress Bar Logic

    let progress = Math.min(totalSubjects * 20, 100);

    let progressBar =
        document.getElementById("progressBar");

    progressBar.style.width = progress + "%";

    progressBar.innerHTML = progress + "%";
}