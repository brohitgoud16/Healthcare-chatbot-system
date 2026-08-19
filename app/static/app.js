const input = document.getElementById("messageInput");
const sendBtn = document.getElementById("sendBtn");
const messages = document.getElementById("messages");
const micBtn = document.getElementById("micBtn");
const voiceStatus = document.getElementById("voiceStatus");

function addMessage(text, sender) {
  const wrapper = document.createElement("div");
  wrapper.className = `message ${sender}`;
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;
  wrapper.appendChild(bubble);
  messages.appendChild(wrapper);
  messages.scrollTop = messages.scrollHeight;
}

function speak(text) {
  if ("speechSynthesis" in window) {
    window.speechSynthesis.cancel();
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.rate = 0.95;
    window.speechSynthesis.speak(utterance);
  }
}

async function sendMessage(textFromButton = null) {
  const message = (textFromButton || input.value).trim();
  if (!message) return;

  addMessage(message, "user");
  input.value = "";

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({message})
    });
    const data = await response.json();

    if (!response.ok) {
      addMessage(data.error || "Something went wrong.", "bot");
      return;
    }

    addMessage(data.response, "bot");
    speak(data.response);
  } catch (error) {
    addMessage("The server could not be reached. Please try again.", "bot");
  }
}

sendBtn.addEventListener("click", () => sendMessage());
input.addEventListener("keydown", (event) => {
  if (event.key === "Enter") sendMessage();
});

document.querySelectorAll(".quick").forEach(button => {
  button.addEventListener("click", () => sendMessage(button.dataset.message));
});

const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

if (SpeechRecognition) {
  const recognition = new SpeechRecognition();
  recognition.lang = "en-IN";
  recognition.interimResults = false;
  recognition.continuous = false;

  micBtn.addEventListener("click", () => {
    voiceStatus.textContent = "Listening...";
    recognition.start();
  });

  recognition.onresult = (event) => {
    const transcript = event.results[0][0].transcript;
    input.value = transcript;
    voiceStatus.textContent = "Voice input captured.";
    sendMessage();
  };

  recognition.onerror = () => {
    voiceStatus.textContent = "Voice input was unavailable. You can type your message instead.";
  };

  recognition.onend = () => {
    if (voiceStatus.textContent === "Listening...") {
      voiceStatus.textContent = "";
    }
  };
} else {
  micBtn.disabled = true;
  voiceStatus.textContent = "Voice input is not supported by this browser.";
}
