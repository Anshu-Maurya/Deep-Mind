import Header from './components/Header.jsx'
import Chat from './components/Chat.jsx'

function App() {
  return (
    <div className="app-shell" id="top">
      <Header />
      <main className="main-container">
        <section className="hero">
          <h1>Indian Knowledge Assistant</h1>
          <p>Ask questions about the Indian Constitution.</p>
        </section>

        <section className="topic-card" aria-label="Available topic">
          <span className="topic-tag">Topic 1</span>
          <h2>Indian Constitution</h2>
          <p>
            Answers grounded strictly in the Constitution of India PDF, including Fundamental Rights, Articles, Directive Principles, and Fundamental Duties.
          </p>
        </section>

        <Chat />
      </main>
    </div>
  )
}

export default App
