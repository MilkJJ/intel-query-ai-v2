export type ChatRole = 'user' | 'assistant'

export interface ChatMessage {
  id: string
  role: ChatRole
  text: string
  timestamp: string
}

interface BackendResponse {
  answer: string
  route?: string
  confidence?: number
  needsClarification?: boolean
  clarificationOptions?: string[]
}

interface QueryPayload {
  query: string
  activeVideo: string
  history: ChatMessage[]
}

const isTauriRuntime = () =>
  typeof window !== 'undefined' && '__TAURI_INTERNALS__' in window

export async function sendUserQuery(
  payload: QueryPayload,
): Promise<BackendResponse> {
  if (!isTauriRuntime()) {
    return {
      answer:
        'Running in web mode. Tauri backend bridge is not active yet, so this is a local placeholder response.',
      route: 'web-placeholder',
      confidence: 0.0,
      needsClarification: false,
      clarificationOptions: [],
    }
  }

  const { invoke } = await import('@tauri-apps/api/core')
  return invoke<BackendResponse>('run_query', { payload })
}
