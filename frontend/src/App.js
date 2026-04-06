import { useState } from "react";

function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [ended, setEnded] = useState(false);

  const sendMessage = async () => {
    if (!input.trim() || ended) return;

    const userMessage = { sender: "user", text: input };
    setMessages(prev => [...prev, userMessage]);

    try {
      const res = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: input })
      });

      const data = await res.json();

      const botMessage = { sender: "bot", text: data.response };
      setMessages(prev => [...prev, botMessage]);

      if (data.exit) {
        setEnded(true);
      }

    } catch (err) {
      const errorMessage = { sender: "bot", text: "Error connecting to server." };
      setMessages(prev => [...prev, errorMessage]);
    }

    setInput("");
  };

  const handleKeyPress = (e) => {
    if (e.key === "Enter") {
      sendMessage();
    }
  };

  const restartChat = () => {
    setMessages([]);
    setEnded(false);
  };

  return (
    <div style={{ maxWidth: 600, margin: "auto", padding: 20 }}>
      <h2>Medical Chatbot</h2>

      <div
        style={{
          height: 400,
          overflowY: "auto",
          border: "1px solid #ccc",
          padding: 10,
          marginBottom: 10
        }}
      >
        {messages.map((msg, i) => (
          <div key={i} style={{ marginBottom: 8 }}>
            <b>{msg.sender === "user" ? "You" : "Bot"}:</b> {msg.text}
          </div>
        ))}
      </div>

      <input
        value={input}
        onChange={(e) => setInput(e.target.value)}
        onKeyDown={handleKeyPress}
        placeholder="Type your message..."
        style={{ width: "75%", padding: 8 }}
        disabled={ended}
      />

      <button
        onClick={sendMessage}
        disabled={ended}
        style={{ padding: 8, marginLeft: 5 }}
      >
        Send
      </button>

      {ended && (
        <div style={{ marginTop: 10 }}>
          <button onClick={restartChat}>Start New Chat</button>
        </div>
      )}
    </div>
  );
}

export default App;