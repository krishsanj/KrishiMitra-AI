const languageSelect = document.getElementById("language");
const cropSelect = document.getElementById("crop");
const questionInput = document.getElementById("question");

const askButton = document.getElementById("askButton");
const micButton = document.getElementById("micButton");
const speakButton = document.getElementById("speakButton");

const micStatus = document.getElementById("micStatus");
const loading = document.getElementById("loading");
const responseBox = document.getElementById("response");

const cropResult = document.getElementById("cropResult");
const answerText = document.getElementById("answerText");

let latestAnswer = "";
let recognition = null;

const speechLanguages = {
    en: "en-IN",
    kn: "kn-IN",
    hi: "hi-IN"
};

function showMessage(message) {
    micStatus.textContent = message;
}

async function askQuestion() {
    const question = questionInput.value.trim();

    if (!question) {
        showMessage("Please type or speak a farming question.");
        questionInput.focus();
        return;
    }

    askButton.disabled = true;
    loading.hidden = false;
    responseBox.hidden = true;
    showMessage("");

    if ("speechSynthesis" in window) {
        window.speechSynthesis.cancel();
    }

    try {
        const response = await fetch("/api/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question,
                language: languageSelect.value,
                crop: cropSelect.value
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to get an answer.");
        }

        latestAnswer = data.answer;

        cropResult.textContent = "Selected crop: " + data.crop_name;
        answerText.textContent = data.answer;

        responseBox.hidden = false;
        showMessage("Your answer is ready!");

    } catch (error) {
        showMessage("Error: " + error.message);
    } finally {
        askButton.disabled = false;
        loading.hidden = true;
    }
}

function startListening() {
    const SpeechRecognition =
        window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
        showMessage("Voice input is not supported in this browser. Please use Chrome.");
        return;
    }

    if (recognition) {
        recognition.stop();
    }

    recognition = new SpeechRecognition();
    recognition.lang = speechLanguages[languageSelect.value];
    recognition.interimResults = false;
    recognition.continuous = false;

    recognition.onstart = function () {
        micButton.classList.add("listening");
        micButton.innerHTML = "<span>🔴</span> Listening...";
        showMessage("Listening... Speak your farming question.");
    };

    recognition.onresult = function (event) {
        const transcript = event.results[0][0].transcript;
        questionInput.value = transcript;
        showMessage("Voice captured. Press Ask KrishiMitra to get guidance.");
    };

    recognition.onerror = function (event) {
        showMessage("Microphone message: " + event.error + ". Check browser microphone permission.");
    };

    recognition.onend = function () {
        micButton.classList.remove("listening");
        micButton.innerHTML = "<span>🎙️</span> Speak";
    };

    recognition.start();
}

function speakAnswer() {
    if (!latestAnswer) {
        showMessage("Please ask a question first.");
        return;
    }

    if (!("speechSynthesis" in window)) {
        showMessage("Spoken answers are not supported in this browser.");
        return;
    }

    window.speechSynthesis.cancel();

    const speech = new SpeechSynthesisUtterance(latestAnswer);
    speech.lang = speechLanguages[languageSelect.value];
    speech.rate = 0.9;

    window.speechSynthesis.speak(speech);
}

askButton.addEventListener("click", askQuestion);
micButton.addEventListener("click", startListening);
speakButton.addEventListener("click", speakAnswer);

languageSelect.addEventListener("change", function () {
    showMessage("Language changed. Voice input will use the selected language.");
});

document.querySelectorAll(".tip").forEach(function (tip) {
    tip.addEventListener("click", function () {
        questionInput.value = tip.dataset.question;
        questionInput.focus();
    });
});

questionInput.addEventListener("keydown", function (event) {
    if (event.key === "Enter" && (event.ctrlKey || event.metaKey)) {
        askQuestion();
    }
});