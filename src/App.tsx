import { FormEvent, useEffect, useMemo, useState } from 'react'
import './App.css'
import { ChatMessage, sendUserQuery } from './services/bridge'

const STORAGE_KEY = 'intel-query-ai-chat-history'
const VIDEO_KEY = 'intel-query-ai-active-video'

const quickPrompts = [
  'Transcribe the video.',
  'What objects are shown in the video?',
  'Are there any graphs in the video? If yes, describe them.',
  'Summarize our discussion so far and generate a PDF.',
  'Create a PowerPoint with the key points discussed in the video.',
]

function App() {
  const [activeVideo, setActiveVideo] = useState<string>('')
  const [messages, setMessages] = useState<ChatMessage[]>([])
  const [input, setInput] = useState('')
  const [isSending, setIsSending] = useState(false)

  useEffect(() => {
    const raw = localStorage.getItem(STORAGE_KEY)
    if (raw) {
      const parsed = JSON.parse(raw) as ChatMessage[]
      setMessages(parsed)
    } else {
      setMessages([
        {
          id: crypto.randomUUID(),
          role: 'assistant',
          text: 'Upload one MP4 and ask a question to begin local analysis.',
          timestamp: new Date().toISOString(),
        },
      ])
    }

    const savedVideo = localStorage.getItem(VIDEO_KEY)
    if (savedVideo) {
      setActiveVideo(savedVideo)
    }
  }, [])

  useEffect(() => {
    if (messages.length > 0) {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(messages))
    }
  }, [messages])

  useEffect(() => {
    if (activeVideo) {
      localStorage.setItem(VIDEO_KEY, activeVideo)
    }
  }, [activeVideo])

  const canSend = useMemo(
    () => input.trim().length > 0 && !isSending,
    [input, isSending],
  )

  const onSelectVideo: React.ChangeEventHandler<HTMLInputElement> = (event) => {
    const file = event.target.files?.[0]
    if (!file) return

    setActiveVideo(file.name)
    setMessages((prev) => [
      ...prev,
      {
        id: crypto.randomUUID(),
        role: 'assistant',
        text: `Active video set: ${file.name}`,
        timestamp: new Date().toISOString(),
      },
    ])
  }

  const submitPrompt = async (text: string) => {
    if (!text.trim()) return

    if (!activeVideo) {
      setMessages((prev) => [
        ...prev,
        {
          id: crypto.randomUUID(),
          role: 'assistant',
          text: 'Select an MP4 before sending a query.',
          timestamp: new Date().toISOString(),
        },
      ])
      return
    }

    const userMessage: ChatMessage = {
      id: crypto.randomUUID(),
      role: 'user',
      text,
      timestamp: new Date().toISOString(),
    }

    setMessages((prev) => [...prev, userMessage])
    setInput('')
    setIsSending(true)

    try {
      const response = await sendUserQuery({
        query: text,
        activeVideo,
        history: [...messages, userMessage],
      })

      const route = response.route ? `\nRoute: ${response.route}` : ''
      const confidence =
        typeof response.confidence === 'number'
          ? `\nConfidence: ${response.confidence.toFixed(2)}`
          : ''
      const clarifications =
        response.needsClarification && response.clarificationOptions?.length
          ? `\nClarify: ${response.clarificationOptions.join(' | ')}`
          : ''

      setMessages((prev) => [
        ...prev,
        {
          id: crypto.randomUUID(),
          role: 'assistant',
          text: `${response.answer}${route}${confidence}${clarifications}`,
          timestamp: new Date().toISOString(),
        },
      ])
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        {
          id: crypto.randomUUID(),
          role: 'assistant',
          text: `Request failed: ${(error as Error).message}`,
          timestamp: new Date().toISOString(),
        },
      ])
    } finally {
      setIsSending(false)
    }
  }

  const onSubmit = async (event: FormEvent) => {
    event.preventDefault()
    await submitPrompt(input)
  }

  return (
    <main className="app">
      <header className="topbar">
        <div>
          <h1>Intel Query AI</h1>
          <p>Local video reasoning desktop assistant</p>
        </div>
      </header>

      <section className="workspace">
        <aside className="panel left">
          <h2>Video</h2>
          <label className="file-picker">
            <span>Select MP4</span>
            <input type="file" accept="video/mp4" onChange={onSelectVideo} />
          </label>
          <div className="meta">
            <p>
              <strong>Active:</strong> {activeVideo || 'None'}
            </p>
          </div>
          <h3>Sample prompts</h3>
          <div className="quick-prompts">
            {quickPrompts.map((prompt) => (
              <button
                key={prompt}
                type="button"
                onClick={() => void submitPrompt(prompt)}
                disabled={isSending}
              >
                {prompt}
              </button>
            ))}
          </div>
        </aside>

        <section className="panel chat">
          <h2>Conversation</h2>
          <div className="messages" role="log" aria-live="polite">
            {messages.map((msg) => (
              <article key={msg.id} className={`bubble ${msg.role}`}>
                <p>{msg.text}</p>
                <time>{new Date(msg.timestamp).toLocaleTimeString()}</time>
              </article>
            ))}
          </div>
          <form className="composer" onSubmit={onSubmit}>
            <textarea
              placeholder="Ask about transcription, objects, graphs, PDF, or PPT..."
              value={input}
              onChange={(event) => setInput(event.target.value)}
              rows={3}
            />
            <button type="submit" disabled={!canSend}>
              {isSending ? 'Processing...' : 'Send'}
            </button>
          </form>
        </section>
      </section>
    </main>
  )
}

export default App
