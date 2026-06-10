const socket = io();

const joinPanel = document.querySelector("#joinPanel");
const chatPanel = document.querySelector("#chatPanel");
const joinForm = document.querySelector("#joinForm");
const usernameInput = document.querySelector("#usernameInput");
const joinError = document.querySelector("#joinError");
const messages = document.querySelector("#messages");
const messageForm = document.querySelector("#messageForm");
const messageInput = document.querySelector("#messageInput");
const userCount = document.querySelector("#userCount");
const typingStatus = document.querySelector("#typingStatus");

let currentUsername = "";
let typingTimer = null;

function escapeHtml(value) {
  return value
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function scrollToBottom() {
  messages.scrollTop = messages.scrollHeight;
}

function addSystemMessage(message, time) {
  const element = document.createElement("div");
  element.className = "system-message";
  element.textContent = `${message} ${time ? `(${time})` : ""}`;
  messages.appendChild(element);
  scrollToBottom();
}

function addChatMessage({ username, message, time }) {
  const element = document.createElement("article");
  element.className = username === currentUsername ? "message own" : "message";
  element.innerHTML = `
    <div class="message-meta">
      <span>${escapeHtml(username)}</span>
      <span>${escapeHtml(time)}</span>
    </div>
    <div class="message-text">${escapeHtml(message)}</div>
  `;
  messages.appendChild(element);
  scrollToBottom();
}

joinForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const username = usernameInput.value.trim();
  if (!username) {
    joinError.textContent = "Please enter your name.";
    return;
  }
  socket.emit("join", { username });
});

messageForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const message = messageInput.value.trim();
  if (!message) {
    return;
  }
  socket.emit("chat_message", { message });
  socket.emit("typing", { isTyping: false });
  messageInput.value = "";
  messageInput.focus();
});

messageInput.addEventListener("input", () => {
  socket.emit("typing", { isTyping: true });
  clearTimeout(typingTimer);
  typingTimer = setTimeout(() => {
    socket.emit("typing", { isTyping: false });
  }, 900);
});

socket.on("join_error", ({ message }) => {
  joinError.textContent = message;
});

socket.on("joined", ({ username, time }) => {
  currentUsername = username;
  joinPanel.classList.add("hidden");
  chatPanel.classList.remove("hidden");
  addSystemMessage(`You joined as ${username}.`, time);
  messageInput.focus();
});

socket.on("system_message", (payload) => {
  addSystemMessage(payload.message, payload.time);
});

socket.on("chat_message", (payload) => {
  addChatMessage(payload);
});

socket.on("user_count", ({ count }) => {
  userCount.textContent = count === 1 ? "1 online" : `${count} online`;
});

socket.on("typing", ({ username, isTyping }) => {
  typingStatus.textContent = isTyping ? `${username} is typing...` : "";
});
