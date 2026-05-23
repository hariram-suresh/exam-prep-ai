const fileInput =
    document.getElementById("pdfFile");

const fileName =
    document.getElementById("fileName");

const loader =
    document.getElementById("loader");

const loaderText =
    document.getElementById("loaderText");

const resultsDiv =
    document.getElementById("results");

const toast =
    document.getElementById("toast");

function showToast(message){

    toast.textContent = message;

    toast.classList.remove("hidden");

    setTimeout(() => {

        toast.classList.add("hidden");

    }, 3000);
}


fileInput.addEventListener("change", () => {

    if(fileInput.files.length > 0){

        fileName.textContent =
            fileInput.files[0].name;
    }
});


// ---------------- UPLOAD PDF ---------------- //

async function uploadPDF(){

    if(!fileInput.files.length){

        alert("Select a PDF file.");

        return;
    }

    resultsDiv.innerHTML = "";

    loader.classList.remove("hidden");

    loaderText.textContent =
        "Extracting syllabus topics...";

    const formData = new FormData();

    formData.append(
        "file",
        fileInput.files[0]
    );

    try{

        const response = await fetch(
            "http://localhost:8000/upload",
            {
                method:"POST",
                body:formData
            }
        );

        const data = await response.json();

        loader.classList.add("hidden");

        if(data.status === "error"){

            alert(data.message);

            return;
        }

        renderTopics(data.topics);

    }

    catch(error){

        loader.classList.add("hidden");

        console.error(error);

        alert(error);
    }
}


// ---------------- RENDER TOPICS ---------------- //

function renderTopics(topics){

    resultsDiv.innerHTML = "";

    topics.forEach(topic => {

        const card =
            document.createElement("div");

        card.className = "result-card";

        card.innerHTML = `

            <h2>${topic}</h2>

            <button class="generate-btn">
                Study Topic
            </button>

        `;

        const button =
            card.querySelector("button");

        button.addEventListener(
            "click",
            () => generateNotes(topic, card)
        );

        resultsDiv.appendChild(card);
    });
}


// ---------------- GENERATE NOTES ---------------- //

async function generateNotes(topic, card){

    loader.classList.remove("hidden");

    loaderText.textContent =
        `Generating notes for ${topic}...`;

    try{

        const response = await fetch(
            "http://localhost:8000/generate_notes",
            {
                method:"POST",

                headers:{
                    "Content-Type":
                    "application/json"
                },

                body: JSON.stringify({
                    topic: topic
                })
            }
        );

        const data = await response.json();

        if(data.source === "vector_db"){

    showToast(
        "Retrieved from Vector Database ⚡"
    );
}

else{

    showToast(
        "Fetched from Live Web Search 🌐"
    );
}

        loader.classList.add("hidden");

        if(data.status === "error"){

            alert(data.message);

            return;
        }

        const sourceLabel =

    data.source === "vector_db"

    ? "Vector Database Cache ⚡"

    : "Live Web Search 🌐";


card.innerHTML = `

    <h2>${data.topic}</h2>

    <p style="
        margin-bottom:15px;
        color:#60a5fa;
        font-weight:600;
    ">

        Source:
        ${sourceLabel}

    </p>

    <div class="notes">
        ${data.notes}
    </div>

`;

    }

    catch(error){

        loader.classList.add("hidden");

        console.error(error);

        alert(error);
    }
}