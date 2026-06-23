use serde::{Deserialize, Serialize};

#[derive(Debug, Deserialize)]
#[serde(rename_all = "camelCase")]
struct QueryPayload {
  query: String,
  active_video: String,
  history: Vec<HistoryMessage>,
}

#[derive(Debug, Serialize, Deserialize)]
struct HistoryMessage {
  role: String,
  text: String,
}

#[derive(Debug, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
struct QueryResponse {
  answer: String,
  route: String,
  confidence: f32,
  needs_clarification: bool,
  clarification_options: Vec<String>,
}

#[tauri::command]
async fn run_query(payload: QueryPayload) -> Result<QueryResponse, String> {
  let client = reqwest::Client::new();
  let response = client
    .post("http://127.0.0.1:8000/api/query")
    .json(&serde_json::json!({
      "query": payload.query,
      "active_video": payload.active_video,
      "history": payload.history,
    }))
    .send()
    .await
    .map_err(|e| format!("Backend request failed: {}", e))?;

  let result = response
    .json::<QueryResponse>()
    .await
    .map_err(|e| format!("Failed to parse response: {}", e))?;

  Ok(result)
}

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
  tauri::Builder::default()
    .invoke_handler(tauri::generate_handler![run_query])
    .setup(|app| {
      if cfg!(debug_assertions) {
        app.handle().plugin(
          tauri_plugin_log::Builder::default()
            .level(log::LevelFilter::Info)
            .build(),
        )?;
      }
      Ok(())
    })
    .run(tauri::generate_context!())
    .expect("error while running tauri application");
}
