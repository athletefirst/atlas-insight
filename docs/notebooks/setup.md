これまでの構築内容（Windows + Intel Iris Xe + Ollama + Docker [Qdrant / Open WebUI / カスタムMCPサーバー] + VS Code Dev Container + Cline + Atlas of Insight サブモジュール + Android Studio）を、後から見返したり別環境で再現したりできるよう、1つのMarkdownドキュメントにまとめました。
そのままリポジトリ内の docs/setup_guide.md などに保存してご活用ください。
markdown
# ローカルAI（Ollama + Iris Xe）＋ 自律型エージェント（Cline + RAG）開発環境構築ガイド

本ドキュメントは、**Windows（Intel Iris Xe + RAM 32GB）** 環境において、ローカルLLM（Ollama）とナレッジベース（`Atlas of Insight` + Qdrant）を連携させ、VS Code上の自律型エージェント（Cline）でAndroidアプリ（Kotlin / Jetpack Compose）の設計・実装・テストを行うための構成・セットアップ手順書です。

Atlas of Insight のリポジトリルートは、開発環境によってワークスペース直下、`atlas/`、または `code/atlas/` になります。以降の `<atlas-root>` は、`README.md`、`docs/`、`src/` を含む Atlas リポジトリのルートを表します。パスを使うときは、実際の配置を確認して読み替えてください。

---

## 1. 全体アーキテクチャと役割分担

* **Windows ホスト（Ollama）**: Intel Iris Xe（Vulkan）を用いてLLM推論およびEmbedding（`bge-m3`）を実行。
* **Docker（`<atlas-root>/` 配下）**:
  * `dev`: Python 3 開発環境（VS Code Dev Container）
  * `qdrant`: ベクトルデータベース（ポート `6333`）
  * `open-webui`: ブラウザ上のナレッジ探索・PDF登録UI（ポート `3080`）
  * `mcp-qdrant`: Ollama（`bge-m3`）経由でQdrantを検索・保存する自作SSE MCPサーバー（ポート `8000`）
* **VS Code（Dev Container + Cline）**: 設計（Plan）、Kotlin/Compose実装・単体テスト実行（Act）、RAG検索・知見保存。
* **Android Studio（Windows ホスト）**: Gradleビルド、実機デプロイ、Profilerによる計測。

### ディレクトリ構成

```text
MyAndroidApp/                       # 親リポジトリ（VS Code / Android Studio で開く）
├── .gitmodules
├── .clinerules                     # Cline用開発・RAG運用ルール
├── atlas/                          # または code/atlas/。Atlas of Insight リポジトリ
│   ├── docker-compose.yml          # Dockerサービス定義
│   ├── mcp-qdrant/
│   │   └── server.py               # Ollama連携 Qdrant MCPサーバー
│   └── docs/                       # 原則・パターン・用語集・ADR・Notebook
├── docs/                           # Androidアプリ固有の仕様・画面設計書
└── app/                            # Androidアプリ本体（Kotlin / Jetpack Compose）
```

---

## 2. Windows ホスト側（Ollama）のセットアップ

### 2.1. Iris XeでGPUを有効にする
OllamaをWindowsホスト上で実行し、PowerShellでVulkanと統合GPUを有効にします。Iris XeがVulkanデバイスとして検出されても、Ollamaが既定で統合GPUを除外する場合があるため、`OLLAMA_IGPU_ENABLE` も設定します。

```powershell
# VulkanバックエンドとIntel Iris Xeなどの統合GPUを有効化
setx OLLAMA_VULKAN 1
setx OLLAMA_IGPU_ENABLE 1
```

`setx` は以降に起動するプロセスに反映されます。タスクトレイから **Quit Ollama** でOllamaを終了し、スタートメニューから起動し直してからモデルをロードしてください。

```powershell
# 新しく開いたPowerShellで設定値を確認
$env:OLLAMA_VULKAN
$env:OLLAMA_IGPU_ENABLE

# モデル実行中に別のPowerShellから確認
ollama ps
```

`PROCESSOR` が `100% GPU` または `CPU/GPU` の割合表示ならGPUへオフロードされています。たとえば `6%/94% CPU/GPU` はモデルの配置割合であり、GPU使用率そのものではありません。`100% CPU` の場合は `%LOCALAPPDATA%\Ollama\server.log` を確認してください。`dropping integrated GPU; to enable, set OLLAMA_IGPU_ENABLE=1` と出ていれば、統合GPUの有効化設定が反映されていません。

### 2.2. メモリ使用量・Docker接続の設定（任意）
以下はGPUを有効にする設定ではありません。長いコンテキストのメモリ使用量や、複数モデルの同時ロード、Dockerからの接続を調整する場合に設定します。

```powershell
# Flash Attention対応時のメモリ使用量を抑える（対応状況による）
setx OLLAMA_FLASH_ATTENTION 1

# Flash Attention使用時のKVキャッシュ量を削減
setx OLLAMA_KV_CACHE_TYPE "q8_0"

# 同時ロードするモデル数を制限し、メモリ競合を避ける
setx OLLAMA_MAX_LOADED_MODELS 1

# Dockerコンテナ（host.docker.internal）からの接続を許可
setx OLLAMA_HOST "0.0.0.0:11434"
```

`OLLAMA_HOST` はDockerから接続する場合の設定で、推論速度を上げるものではありません。`0.0.0.0` は全ネットワークインターフェースで待ち受けるため、ファイアウォールで信頼できる接続元に制限してください。これらの値を変更した場合も、Ollamaを終了して再起動してください。

### 2.3. モデルのダウンロード
用途別に以下のモデルを取得します。

```powershell
# 設計・アルゴリズム検討・Planモード用（MoEモデルで高速）
ollama pull gpt-oss:20b

# Kotlinコーディング・Actモード用
ollama pull qwen2.5-coder:7b

# 日本語ドキュメント・ADR検索用 Embedding モデル
ollama pull bge-m3
```

---

## 3. リポジトリとサブモジュールの配置

Androidアプリのルートフォルダで `Atlas of Insight` を `atlas/` または `code/atlas/` にサブモジュールとして追加します。チーム内で配置を統一し、以降は選択した場所を `<atlas-root>` として扱います。

```powershell
cd C:\path\to\MyAndroidApp
# どちらか一方を選ぶ
git submodule add <atlas-of-insightのGitリポジトリURL> atlas
# または: git submodule add <atlas-of-insightのGitリポジトリURL> code/atlas
git add .gitmodules atlas
# または: git add .gitmodules code/atlas
git commit -m "Add Atlas of Insight as a git submodule"
```

---

## 4. Docker 環境（Qdrant + Open WebUI + MCPサーバー）

### 4.1. カスタムMCPサーバー（`<atlas-root>/mcp-qdrant/server.py`）
Windowsホスト上の Ollama（`http://docker.internal`）の `bge-m3` を使用してベクトル化し、Qdrant と通信するサーバーです。

```python
import os
import uuid
import httpx
from fastmcp import FastMCP
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

QDRANT_URL = os.getenv("QDRANT_URL", "http://qdrant:6333")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "atlas_of_insight")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://docker.internal")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "bge-m3")

mcp = FastMCP("atlas-qdrant")
qdrant = QdrantClient(url=QDRANT_URL)


def get_embedding(text: str) -> list[float]:
    resp = httpx.post(
        f"{OLLAMA_URL}/api/embed",
        json={"model": EMBEDDING_MODEL, "input": text},
        timeout=60.0,
    )
    resp.raise_for_status()
    return resp.json()["embeddings"]


def ensure_collection(vector_size: int) -> None:
    if not qdrant.collection_exists(COLLECTION_NAME):
        qdrant.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
        )


@mcp.tool()
def qdrant_find(query: str, limit: int = 5) -> str:
    vector = get_embedding(query)
    if not qdrant.collection_exists(COLLECTION_NAME):
        return "Collection is empty. No knowledge stored yet."

    hits = qdrant.query_points(
        collection_name=COLLECTION_NAME,
        query=vector,
        limit=limit,
    ).points

    if not hits:
        return "No matching documents found."

    results = []
    for i, hit in enumerate(hits, 1):
        payload = hit.payload or {}
        content = payload.get("document") or payload.get("text") or str(payload)
        meta = payload.get("metadata", {})
        results.append(f"[{i}] (score: {hit.score:.3f}) {meta}\n{content}")
    return "\n\n---\n\n".join(results)


@mcp.tool()
def qdrant_store(information: str, metadata: dict | None = None) -> str:
    vector = get_embedding(information)
    ensure_collection(len(vector))

    point = PointStruct(
        id=str(uuid.uuid4()),
        vector=vector,
        payload={
            "document": information,
            "metadata": metadata or {},
        },
    )
    qdrant.upsert(collection_name=COLLECTION_NAME, points=[point])
    return f"Successfully stored insight into '{COLLECTION_NAME}'."


if __name__ == "__main__":
    mcp.run(transport="sse", host="0.0.0.0", port=8000)
```

### 4.2. `<atlas-root>/docker-compose.yml`

次の例はコンテナ内で `code/atlas/` にマウントする構成です。`atlas/` を使う場合は、バインド先と Dev Container の `workspaceFolder` を同じレイアウトに合わせてください。

```yaml
services:
  # Python development environment for notebooks, scripts, and documentation
  dev:
    image: "dev:python3"
    build:
      context: "."
      dockerfile: ./dev/Dockerfile
      args:
        VARIANT: "3"
    volumes:
      - ..:/home/vscode/dev/code/atlas:cached
      # atlas/ を使う場合は上の行を次に置き換える:
      # - ..:/home/vscode/dev/atlas:cached
      - ./dev/.vscode:/home/vscode/dev/.vscode:cached
      - ./dev/.continue:/home/vscode/dev/.continue:cached
    extra_hosts:
      - "host.docker.internal:host-gateway"
    tty: true
    command: bash

  # Vector database for RAG knowledge storage
  qdrant:
    image: qdrant/qdrant
    container_name: qdrant
    ports:
      - "6333:6333"
    volumes:
      - qdrant:/qdrant/storage

  # Web UI for local LLM chat, PDF uploads, and knowledge exploration
  open-webui:
    image: ghcr.io/open-webui/open-webui:main
    container_name: open-webui
    ports:
      - "3080:8080"
    environment:
      - OLLAMA_BASE_URL=http://docker.internal
      - WEBUI_AUTH=false
      - VECTOR_DB=qdrant
      - QDRANT_URI=http://qdrant:6333
      - RAG_EMBEDDING_ENGINE=ollama
      - RAG_EMBEDDING_MODEL=bge-m3
      - RAG_OLLAMA_BASE_URL=http://docker.internal
    extra_hosts:
      - "host.docker.internal:host-gateway"
    depends_on:
      qdrant:
        condition: service_started

  # Standalone MCP server exposing Qdrant semantic search/store tools over SSE
  mcp-qdrant:
    image: python:3.12-slim
    container_name: mcp-qdrant
    working_dir: /app
    volumes:
      - ./mcp-qdrant:/app
    command: >
      sh -c "pip install --no-cache-dir fastmcp qdrant-client httpx &&
             python server.py"
    ports:
      - "8000:8000"
    environment:
      - QDRANT_URL=http://qdrant:6333
      - COLLECTION_NAME=atlas_of_insight
      - OLLAMA_URL=http://docker.internal
      - EMBEDDING_MODEL=bge-m3
    extra_hosts:
      - "host.docker.internal:host-gateway"
    depends_on:
      qdrant:
        condition: service_started

volumes:
  qdrant:
```

### 4.3. 起動と動作確認

```powershell
cd atlas
docker compose up -d

# 起動ログ確認（Uvicorn running on http://0.0.0 が表示されればOK）
docker logs --tail 10 mcp-qdrant

# Ollama + Qdrant 疎通テスト
docker exec mcp-qdrant python -c "import server; print(server.qdrant_store('加速度センサーのローパスフィルタテスト', {'type': 'test'})); print(server.qdrant_find('センサーのノイズ除去'))"
```

* **Open WebUI**: `http://localhost:3080`
* **Qdrant Dashboard**: `http://localhost:6333/dashboard`

---

## 5. VS Code（Cline）の設定

### 5.1. モデル設定（Settings）
Cline の初回画面で **「Bring my own API key」** を選択し、歯車アイコン（Settings）から以下を設定します。

* **API Provider**: `Ollama`
* **Base URL**:
  * Dev Container 内で開いている場合: **`http://host.docker.internal:11434`**
  * Windows ホスト側で開いている場合: **`http://localhost:11434`**
* **Plan Mode（設計・RAG調査・ADR作成）**: `gpt-oss:20b`（Context Window: `16384`）
* **Act Mode（Kotlin実装・UI作成・テスト修正）**: `qwen2.5-coder:7b`（Context Window: `8192`）

### 5.2. MCP サーバー接続（`cline_mcp_settings.json`）
Cline 上部の **MCP Servers** ＞ **Configure MCP Servers** を開き、以下を記述します。

```json
{
  "mcpServers": {
    "atlas-qdrant": {
      "type": "sse",
      "url": "http://mcp-qdrant:8000/sse",
      "disabled": false,
      "autoApprove": [
        "qdrant_find"
      ]
    }
  }
}
```
*(※VS CodeをWindowsホスト側で開いている場合は `"url": "http://localhost:8000/sse"` を指定)*

保存後、MCP Servers 一覧で `atlas-qdrant` のランプが **緑色** になり、`qdrant_find` と `qdrant_store` が有効になっていることを確認します。

---

## 6. 開発ルール（`.clinerules`）

親リポジトリ直下に `.clinerules` を配置し、エージェントの行動を標準化します。

```markdown
# Atlas of Insight - Cline 開発ルール

## 1. ナレッジ検索・蓄積（Qdrant RAG）
- 設計・アルゴリズム選定・センサー実装を行う前に、必ず `atlas-qdrant` の `qdrant_find` ツールで過去の知見やADRを検索すること。
- 曖昧な表現（「手ブレ」「ズレ」「電池持ち」等）の相談を受けた場合は、専門用語（「ノイズ・ローパスフィルタ」「ドリフト補正」「サンプリングレート・省電力」等）に言い換えて検索すること。
- 実験や単体テストで重要な知見が得られた場合は、`qdrant_store` でQdrantへ保存し、あわせて `<atlas-root>/docs/adr/` にMarkdown形式でADRを作成すること。

## 2. アーキテクチャ・Kotlin / Jetpack Compose 規約
- Clean Architecture + MVVM + 単方向データフロー（UiState / UiEvent）を厳守すること。
- SensorManagerのコールバックは `callbackFlow` でラップし、ライフサイクル終了時に確実に解除すること。
- 100Hz以上のセンサー処理ループ内ではオブジェクト生成（Boxing含む）を避け、`FloatArray` 等のプリミティブ配列を使用すること。
- 実装後は必ず `app/src/test/` にJUnitテスト（UIはRobolectric + Compose UI Test）を作成し、`./gradlew testDebugUnitTest` を実行してパスさせること。
```

---

## 7. 日常の開発ワークフロー

1. **設計（VS Code / Cline `Plan` モード）**:
   * `qdrant_find` で Atlas の知見を検索し、Androidアプリ側の `docs/` や `<atlas-root>/docs/adr/` に設計案・アルゴリズム方針をまとめる。
2. **実装・自動検証（VS Code / Cline `Act` モード）**:
   * 設計書に基づき Kotlin / Jetpack Compose コードと JUnit テストを実装し、`./gradlew testDebugUnitTest` が通るまで自律修正させる。
3. **実機検証（Android Studio）**:
   * Android Studio に切り替えてビルドし、実機センサーでの動作・精度・メモリ負荷を計測。
4. **知見の還元**:
コードは注意してご使用ください。
• 実機テストで得られた最適パラメータや知見を qdrant_store と `<atlas-root>/docs/adr/` に記録し、サブモジュールをコミットする。

<FollowUp>
この構築ガイドをベースに、次に用意しておくと便利なツールも作成できます：
* `<atlas-root>/docs/` 配下の既存MarkdownやNotebookを一括で `atlas_of_insight` コレクションへ投入する **初期同期スクリプト（`sync_docs.py`）**
* 最初の開発タスクとして投げる **Androidセンサーアプリの要件定義書テンプレート**
</FollowUp>
