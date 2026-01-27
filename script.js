const chatBody = document.querySelector(".chat-body");
const messageInput = document.querySelector(".message-input");
const sendMessage = document.querySelector("#send-message");
const chatbotToggler = document.querySelector("#chatbot-toggler");
const closeChatbot = document.querySelector("#close-chatbot");

// Scroll en alta
const scrollToBottom = () => {
  chatBody.scrollTop = chatBody.scrollHeight;
};

// Markdown linklerini <a> etiketine dönüştür
const parseMarkdownLinks = (text) => {
  const markdownLinkRegex = /\[([^\]]+)]\((https?:\/\/[^\s)]+)\)/g;
  return text.replace(
    markdownLinkRegex,
    '<a href="$2" target="_blank" rel="noopener noreferrer">$1</a>'
  );
};

// Rasa sunucusuna istek gönder
const sendMessageToRasa = async (message) => {
  try {
    const response = await fetch("http://localhost:5005/webhooks/rest/webhook", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        sender: "user",
        message: message,
      }),
    });

    const data = await response.json();
    return data;
  } catch (error) {
    return [{ text: "🛑 Sunucuya ulaşılamadı." }];
  }
};

// Mesaj oluşturucu
const createMessageElement = (text, sender = "bot") => {
  const div = document.createElement("div");
  div.classList.add("message", sender === "user" ? "user-message" : "bot-message");

  const messageText = document.createElement("div");
  messageText.classList.add("message-text");

  // Markdown linkleri dönüştür
  if (sender === "bot") {
    messageText.innerHTML = parseMarkdownLinks(text);
  } else {
    messageText.innerText = text;
  }

  if (sender === "bot") {
    const avatar = document.createElement("svg");
    avatar.classList.add("bot-avatar");
    avatar.setAttribute("xmlns", "http://www.w3.org/2000/svg");
    avatar.setAttribute("viewBox", "0 0 1024 1024");
    avatar.setAttribute("width", "35");
    avatar.setAttribute("height", "35");
    avatar.innerHTML = `<path d="M738.3 287.6H285.7c-59 0-106.8 47.8-106.8 106.8v303.1c0 59 
    47.8 106.8 106.8 106.8h81.5v111.1c0 .7.8 1.1 
    1.4.7l166.9-110.6 41.8-.8h117.4l43.6-.4c59 
    0 106.8-47.8 106.8-106.8V394.5c0-59-47.8-106.9-106.8-106.9z"/>`;
    div.appendChild(avatar);
  }

  div.appendChild(messageText);
  return div;
};

// Kullanıcı mesajı işleme
const handleOutgoingMessage = async (e) => {
  e.preventDefault();

  const message = messageInput.value.trim();
  if (!message) return;

  // Kullanıcı mesajını göster
  const userMessageDiv = createMessageElement(message, "user");
  chatBody.appendChild(userMessageDiv);
  messageInput.value = "";
  scrollToBottom();

  // Bot "yazıyor" efekti
  const thinkingDiv = createMessageElement("Yazıyor...", "bot");
  thinkingDiv.classList.add("thinking");
  chatBody.appendChild(thinkingDiv);
  scrollToBottom();

  // Cevap al
  const responses = await sendMessageToRasa(message);
  thinkingDiv.remove();

  responses.forEach((r) => {
    // 1. Cevap metni
    let responseText = r.text || (r.custom && r.custom.text);
    if (!responseText) responseText = "❓ Bot bu mesajı anlayamadı.";
  
    const botDiv = createMessageElement(responseText, "bot");
    chatBody.appendChild(botDiv);
  
    // 2. Görsel varsa ekle
    const imageUrl = r.image || (r.custom && r.custom.image);
    if (imageUrl) {
      const imageElem = document.createElement("img");
      imageElem.src = imageUrl;
      imageElem.alt = "Görsel";
      imageElem.style.maxWidth = "100%";
      imageElem.style.borderRadius = "10px";
      imageElem.style.marginTop = "10px";
      botDiv.querySelector(".message-text").appendChild(document.createElement("br"));
      botDiv.querySelector(".message-text").appendChild(imageElem);
    }
  
    scrollToBottom();
  });
};

// Mesaj gönder butonu
sendMessage.addEventListener("click", handleOutgoingMessage);

// Enter tuşuyla gönder
messageInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    sendMessage.click();
  }
});

// Chatbot toggle (mobilde kullanılır)
chatbotToggler?.addEventListener("click", () => {
  document.body.classList.toggle("show-chatbot");
});
closeChatbot?.addEventListener("click", () => {
  document.body.classList.remove("show-chatbot");
});


