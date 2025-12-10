import React, { useState } from "react";
import "./App.css";
import axios from "axios";

function App() {
  const [message, setMessage] = useState("");
  const [chat, setChat] = useState([]);

  const sendMessage = async () => {
    if (!message) return;
    const res = await axios.post("https://your-backend-url.onrender.com/chat", {
      telegram_id: "web_user",
      username: "WebUser",
      message,
      language: "auto",
      dialect: "egyptian_arabic"
    });
    setChat([...chat, { user: message, bot: res.data.response }]);
    setMessage("");
  };

  return (
    <div className="app-dark">
      <div className="chat-window">
        {chat.map((c, idx) => (
          <div key={idx}>
            <p><b>You:</b> {c.user}</p>
            <p><b>RAZ GPT:</b> {c.bot}</p>
          </div>
        ))}
      </div>
      <input
        type="text"
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        placeholder="اكتب هنا..."
      />
      <button onClick={sendMessage}>إرسال</button>
    </div>
  );
}

export default App;