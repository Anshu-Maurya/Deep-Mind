import { useState } from 'react'

const EXAMPLE_QUESTIONS = [
  'What are Fundamental Rights?',
  'Explain Article 21.',
  'What are Fundamental Duties?',
]

function Chat() {
  const [question, setQuestion] = useState('')
  const [messages, setMessages] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  async function askQuestion(rawQuestion) {
    const trimmed = rawQuestion.trim()
    if (!trimmed || loading) return

    setLoading(true)
    setError('')
    setQuestion('')

    try {
      const response = await fetch('/api/ask/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question: trimmed }),
      })
      const data = await response.json()
      if (!response.ok) {
        throw new Error(data.error || 'Could not get an answer right now.')
      }

      setMessages((prev) => [
        ...prev,
        {
          question: trimmed,
          answer: data.answer,
          sourceDocument: data.source_document,
          pageNumber: data.page_number,
          relevance: data.relevance,
          sources: Array.isArray(data.sources) ? data.sources : [],
        },
      ])
    } catch (requestError) {
      setError(requestError.message)
      setQuestion(trimmed)
    } finally {
      setLoading(false)
    }
  }

  function handleSubmit(event) {
    event.preventDefault()
    askQuestion(question)
  }

  return (
    <section className="chat-card" id="chat">
      <div className="chat-header">
        <div>
          <span className="chat-eyebrow">Constitution Chat</span>
          <h2>Ask a question</h2>
        </div>
        {messages.length > 0 && (
          <button
            type="button"
            onClick={() => {
              setMessages([])
              setError('')
            }}
            disabled={loading}
            className="clear-btn"
          >
            Clear chat
          </button>
        )}
      </div>

      <div className="suggestions">
        {EXAMPLE_QUESTIONS.map((suggestion) => (
          <button
            key={suggestion}
            type="button"
            onClick={() => askQuestion(suggestion)}
            disabled={loading}
            className="suggestion-btn"
          >
            {suggestion}
          </button>
        ))}
      </div>

      <div className="messages-area" aria-live="polite">
        {messages.length === 0 && !loading ? (
          <div className="empty-state">
            <strong>Ask anything about the Indian Constitution</strong>
            <span>
              Answers are grounded strictly in the indexed Constitution of India PDF and include source and page references.
            </span>
          </div>
        ) : (
          messages.map((msg, index) => (
            <div key={`${index}-${msg.question}`} className="message-pair">
              <div className="bubble-row user">
                <div className="bubble-user">{msg.question}</div>
              </div>

              <div className="bubble-row assistant">
                <div className="bubble-assistant">
                  <p className="answer-text">{msg.answer}</p>

                  {msg.sourceDocument && (
                    <div className="source-bar">
                      <span className="source-chip">Source: {msg.sourceDocument}</span>
                      {msg.pageNumber !== null && msg.pageNumber !== undefined && (
                        <span className="source-chip">Page {msg.pageNumber}</span>
                      )}
                      {msg.relevance !== null && msg.relevance !== undefined && (
                        <span className="relevance-chip">
                          Relevance {(msg.relevance * 100).toFixed(0)}%
                        </span>
                      )}
                    </div>
                  )}

                  {msg.sources.length > 1 && (
                    <details className="passages-details">
                      <summary>View {msg.sources.length} retrieved passages</summary>
                      <div className="passages-list">
                        {msg.sources.map((src, srcIdx) => (
                          <div key={srcIdx} className="passage-item">
                            <p>{src.text}</p>
                            <div className="passage-meta">
                              {src.document_name} · Page {src.page_number}
                              {src.relevance !== undefined && ` · Relevance ${(src.relevance * 100).toFixed(0)}%`}
                            </div>
                          </div>
                        ))}
                      </div>
                    </details>
                  )}
                </div>
              </div>
            </div>
          ))
        )}

        {loading && (
          <div className="bubble-row assistant">
            <div className="loading-bubble">
              <span className="spinner" aria-hidden="true" />
              <span>Searching Constitution &amp; generating answer…</span>
            </div>
          </div>
        )}
      </div>

      {error && (
        <p className="error-banner" role="alert">
          {error}
        </p>
      )}

      <form onSubmit={handleSubmit} className="ask-form">
        <input
          type="text"
          value={question}
          onChange={(event) => setQuestion(event.target.value)}
          placeholder="Ask about Articles, Fundamental Rights, Duties..."
          aria-label="Ask a question"
          disabled={loading}
          className="ask-input"
        />
        <button
          type="submit"
          disabled={!question.trim() || loading}
          className="ask-submit"
        >
          {loading ? 'Thinking…' : 'Ask'}
        </button>
      </form>
    </section>
  )
}

export default Chat
