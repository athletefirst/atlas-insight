【AI駆動開発】Qdrant MCPを「共有メモリ」にして、Copilotで構想・PoC・基本設計し、Clineで自動詳細設計・実装する開発基盤

📌 本ドキュメントの用途（人間 ＆ AIエージェント兼用）
• 開発者（人間）向け: ホストOllama ＋ Docker Compose（Dev Container / Qdrant / FastMCP / Open WebUI）を用いたAI駆動開発パイプラインの構築・運用ガイド（Qiita記事兼手順書）。
• AIエージェント（Copilot / Cline）向け: 本プロジェクトのインフラ構成、エンドポイント仕様、ナレッジ（法令の世代管理・商品の曖昧ランキング検索）の扱い、記憶（Qdrant MCP）の分類規約、および構想（Jupyter PoC）〜設計〜実装の自動連携ワークフローを定義したマスター構想書。

1. プロジェクト構想と全体アーキテクチャ


1.1 コンセプト：「範囲」と「深さ」の分離

アプリケーション開発において、「扱う範囲（対象の幅）」 と 「思考の深さ（具体化の粒度）」 を同時に処理しようとすると、設計の一貫性や非機能要件（エラー処理、セキュリティ、ログ、性能）が抜け落ちやすくなります。
これは人間の開発でもまったく同じであり、だからこそ実際の開発現場では「全体を見渡すアーキテクト」と「個別の機能を深く実装するエンジニア」に役割を分け、ドキュメントを介して認識を揃えます。AIエージェントも同様で、1つのエージェントに「構想から実装まで」を単発で丸投げすると、コンテキスト長の圧迫や注意の分散によって品質が低下します。
本構想では、人間の優れた開発体制をAIエージェントに適用し、以下の3つの柱でこれを解決します。
1. 「範囲」と「深さ」による役割分離:
	• GitHub Copilot（広さ・俯瞰・PoC担当）: システム全体の構想から、Jupyter Notebookを用いた実現可能性検証（PoC）、基本設計・非機能要件の策定までを担う。
	• Cline（深さ・実装担当）: 対象を「1機能」に絞った上で、詳細設計（Plan）から実装・テスト（Act）まで深く掘り下げて自律実行する。
2. Qdrant MCP による「共有メモリ（設計データベース）」: 両エージェントを Qdrant（ベクトルDB） をバックエンドとする MCPサーバー（FastMCP） に接続し、PoC結果・基本設計・非機能要件・詳細設計をタグ付きで保存・検索させることで、役割やセッションを跨いだ確実な引き継ぎを実現する。
3. ホストOllama ＋ Docker Compose ハイブリッド基盤: GPU/Metalの性能を最大限に活かすため OllamaはホストOSでネイティブ実行 し、開発環境（Dev Container）・Qdrant・MCPサーバー・検証用UI（Open WebUI）はすべて Docker Compose でコード化・隔離する。

1.2 システム全体構成図

```mermaid
flowchart TB
    subgraph Host["ホストOS（GPU / Apple Silicon Metal 直結）"]
        Ollama["Ollama (:11434)<br/>Embedding: bge-m3 (1024次元)<br/>LLM: qwen2.5:7b / qwen2.5-coder"]
    end

    subgraph Docker["Docker Compose ネットワーク"]
        subgraph Dev["dev コンテナ (VS Code Dev Container)"]
            Copilot["GitHub Copilot (Agent)<br/>構想 → Jupyter PoC → 基本設計・非機能要件"]
            Jupyter["Jupyter Notebook (docs/notebooks/poc_*.ipynb)<br/>検索精度・Tool Callingの実現性検証"]
            Cline["Cline (Plan / Act)<br/>機能別自動詳細設計 → 自動実装・pytest"]
            Copilot <--> Jupyter
        end

        MCP["mcp-qdrant (:8000)<br/>FastMCP (SSEトランスポート)<br/>qdrant_store / qdrant_find"]
        Qdrant[("qdrant (:6333)<br/>設計共有メモリ & RAGナレッジDB")]
        WebUI["open-webui (:3080)<br/>ナレッジ確認 & RAG動作検証UI"]
    end

    Copilot -- "MCP over SSE<br/>http://mcp-qdrant:8000/sse" --> MCP
    Cline -- "MCP over SSE<br/>http://mcp-qdrant:8000/sse" --> MCP
    MCP -- "http://qdrant:6333" --> Qdrant
    WebUI -- "http://qdrant:6333" --> Qdrant

    MCP -. "host.docker.internal:11434" .-> Ollama
    WebUI -. "host.docker.internal:11434" .-> Ollama
    Dev -. "host.docker.internal:11434" .-> Ollama

```


2. インフラ構成とナレッジデータ設計


2.1 ディレクトリ構成

基盤運用ガイドはリポジトリ直下の operations/ に置き、検証Notebook・RAGナレッジ元データなどのプロジェクト資料は docs/ 配下に集約して、プログラムコード（src/, tests/）と明確に分離します。
text
project-root/
├── .github/
│   └── copilot-instructions.md   # Copilot用指示書（構想・PoC・基本設計・非機能要件）
├── .clinerules                   # Cline用指示書（Plan:詳細設計 / Act:実装・テスト）
├── docker-compose.yml            # 全コンテナ定義（dev, qdrant, open-webui, mcp-qdrant）
├── dev/
│   ├── Dockerfile                # Dev Container用イメージ定義
│   ├── requirements_dev.txt      # 開発・Jupyter PoC用Pythonパッケージ
│   └── .vscode/
│       └── mcp.json              # Copilot用 MCP接続設定（SSE）
├── mcp-qdrant/
│   └── server.py                 # FastMCP + ホストOllama連携のQdrant MCPサーバー
├── operations/                   # 基盤・AIワークフロー・セットアップガイド
│   ├── ai_development_pipeline.md
│   ├── concept_and_setup.md      # 本ドキュメント（人間＆エージェント兼用マスター構想書）
│   └── setup_checklist.md
├── docs/                         # ドキュメント・検証・ナレッジ資産の集約フォルダ
│   ├── basic_design.md           # Copilotが出力する基本設計・非機能要件書
│   ├── details/                  # Clineが出力する機能別詳細設計書
│   ├── notebooks/                # Copilotとの構想段階で使う技術検証用Notebook
│   │   └── poc_*.ipynb
│   └── knowledge/                # RAG取り込み用の知識ソース置き場
│       ├── laws/                 # 法令・規程（時間軸・世代管理対象）
│       └── products/             # 商品マスタ・特性リスト（曖昧ランキング検索対象）
├── src/                          # Clineが自動生成するアプリケーション本体
└── tests/                        # Clineが自動生成するpytestテストコード
コードは注意してご使用ください。

2.2 サービス間エンドポイント一覧（エージェント実装時の参照規約）

コンテナ内（dev / mcp-qdrant / open-webui）から各基盤へアクセスする際は、必ず以下のエンドポイントを使用します。

サービス	役割	コンテナ間接続URL	ホスト側公開ポート	備考
Ollama	推論LLM / Embedding	http://docker.internal	11434	ホストOSネイティブ実行
Qdrant	ベクトルDB	http://qdrant:6333	6333	Web UI: http://localhost:6333/dashboard
mcp-qdrant	MCPサーバー（SSE）	http://mcp-qdrant:8000/sse	8000	共有メモリコレクション: atlas_of_insight
open-webui	RAG検証チャットUI	http://open-webui:8080	3080	ブラウザ: http://localhost:3080

2.2 サービス間エンドポイント一覧（エージェント実装時の参照規約）スプレッドシートにエクスポート

2.3 ドメイン別ナレッジ設計（docs/knowledge/ の扱い）

アプリ本体が検索するナレッジソースは、データの性質に応じて2つのパイプラインに分けてQdrantへ格納します（Point IDはすべて決定論的UUID uuid5 を使用し、再取り込み時の重複を防止します）。
1. 法令・規程（docs/knowledge/laws/）：時間軸・世代管理
	• 時間とともに改正・廃止されるため、MarkdownのYAML Frontmatterやメタデータで有効期間を管理します。
	• Payload設計: doc_type: "law", doc_id, version, effective_from (UNIX時間), effective_to (UNIX時間), status ("active" / "superseded" / "repealed").
	• 検索ルール: 通常時は status == "active" で絞り込み、過去時点の質問では effective_from <= 指定日 <= effective_to で時点検索を行います。
2. 商品マスタ・特性リスト（docs/knowledge/products/）：曖昧ランキング検索
	• 最終的に人間が候補リストから選択する前提のため、1商品（1レコード）＝ 1 Point として商品名・カテゴリ・特性・用途を自然な文章に整形してベクトル化します。
	• Payload設計: doc_type: "product_master", product_id, name, text, status ("active" / "discontinued").
	• 検索ルール: query_points() によるベクトル類似度検索を行い、スコア順のTop-Kランキング（上位5〜10件）を候補として提示します。

3. 環境構築コード一式


3.1 ホストOS側：Ollama モデルの準備

**当初の案**

```bash
ollama pull bge-m3              # Embedding用（日本語高精度・次元数1024）
ollama pull qwen2.5:7b          # アプリ実行時の推論・Tool Calling用
ollama pull qwen2.5-coder:14b   # （任意）Clineの推論をローカルで回す場合
```

**intel iRISのGPUを使った案**

- **Plan：`gemma4:12b`** — 構想の整理、設計案やトレードオフの検討を担当。重ければ `gemma4:e4b` を比較候補に。
- **Act：`qwen3.5:9b`** — Notebook用コードの作成・修正を支援。実際の検証結果は、モデルの回答ではなく各Jupyterカーネルで確認します。

```bash
ollama pull bge-m3              # Embedding用（日本語高精度・次元数1024）
ollama pull gemma4:12b
ollama pull gemma4:e4b
ollama pull qwen3.5:9b

```


3.2 docker-compose.yml ＆ Dev Container設定

yaml
services:
  dev:
    image: "dev:python3"
    build:
      context: "."
      dockerfile: ./dev/Dockerfile
      args:
        VARIANT: "3"
    volumes:
      - ..:/home/vscode/dev/atlas:cached
      - ./dev/.vscode:/home/vscode/dev/.vscode:cached
    extra_hosts:
      - "host.docker.internal:host-gateway"
    tty: true
    command: bash

  qdrant:
    image: qdrant/qdrant
    container_name: qdrant
    ports:
      - "6333:6333"
    volumes:
      - qdrant:/qdrant/storage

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
コードは注意してご使用ください。

dev/Dockerfile ＆ dev/requirements_dev.txt

dockerfile
ARG VARIANT="3"
FROM ://microsoft.com{VARIANT}-bookworm

RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
    && apt-get -y install --no-install-recommends openjdk-17-jdk

RUN mkdir /home/vscode/dev \
    && chown -R vscode:vscode /home/vscode/dev

COPY ./dev/requirements_dev.txt /tmp/pip-tmp/
RUN pip3 --disable-pip-version-check --no-cache-dir install --upgrade -r /tmp/pip-tmp/requirements_dev.txt \
   && rm -rf /tmp/pip-tmp
コードは注意してご使用ください。
text
# dev/requirements_dev.txt
jupyter
ipykernel
qdrant-client
ollama
httpx
pydantic
rich
pytest
pyyaml
コードは注意してご使用ください。

3.3 mcp-qdrant/server.py（FastMCP ＋ ホストOllama連携）

python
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

mcp = FastMCP("qdrant-shared-memory")
qdrant = QdrantClient(url=QDRANT_URL)


def get_embedding(text: str) -> list[float]:
    """ホストのOllama APIを用いてテキストをベクトル化する"""
    res = httpx.post(
        f"{OLLAMA_URL}/api/embed",
        json={"model": EMBEDDING_MODEL, "input": text},
        timeout=30.0,
    )
    res.raise_for_status()
    return res.json()["embeddings"]


def ensure_collection(vector_size: int) -> None:
    """対象コレクションが存在しない場合は自動作成する"""
    if not qdrant.collection_exists(COLLECTION_NAME):
        qdrant.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
        )


@mcp.tool()
def qdrant_store(information: str, metadata: dict | None = None) -> str:
    """PoC結果・設計仕様・非機能要件・実装決定事項などのテキスト情報をQdrantに保存する。"""
    vector = get_embedding(information)
    ensure_collection(len(vector))
    payload = {"text": information, **(metadata or {})}
    point_id = str(uuid.uuid4())
    qdrant.upsert(
        collection_name=COLLECTION_NAME,
        points=[PointStruct(id=point_id, vector=vector, payload=payload)],
    )
    return f"Saved to Qdrant (collection={COLLECTION_NAME}, id={point_id})"


@mcp.tool()
def qdrant_find(query: str, limit: int = 5) -> str:
    """Qdrantから関連するPoC結果・設計仕様・過去の記憶を自然言語クエリで意味検索する。"""
    if not qdrant.collection_exists(COLLECTION_NAME):
        return "コレクションがまだ存在しません。"
    vector = get_embedding(query)
    hits = qdrant.query_points(
        collection_name=COLLECTION_NAME,
        query=vector,
        limit=limit,
    ).points
    if not hits:
        return "関連する情報は見つかりませんでした。"
    results = [f"[Score: {h.score:.3f}] {h.payload.get('text', '')}" for h in hits]
    return "\n---\n".join(results)


if __name__ == "__main__":
    mcp.run(transport="sse", host="0.0.0.0", port=8000)
コードは注意してご使用ください。

3.4 VS Code（Dev Container内）の MCP 接続設定

• GitHub Copilot 用（dev/.vscode/mcp.json）:json
{
  "servers": {
    "qdrant": {
      "type": "sse",
      "url": "http://mcp-qdrant:8000/sse"
    }
  }
}
コードは注意してご使用ください。
• Cline 用（cline_mcp_settings.json）:json
{
  "mcpServers": {
    "qdrant": {
      "url": "http://mcp-qdrant:8000/sse",
      "disabled": false
    }
  }
}
コードは注意してご使用ください。

4. エージェント連携プロトコル（記憶タグ規約とルールファイル）


4.1 記憶（Qdrant MCP）の分類タグ規約

CopilotとClineが同じコレクション（atlas_of_insight）内で情報の粒度を混同しないよう、保存テキストの先頭に必ず以下のプレフィックスを付与します。
• 【PoC検証結果: テーマ名】（Copilotが保存：Jupyter実験で確認されたパラメータ・精度・制約）
• 【基本設計: トピック名】（Copilotが保存：全体構造、DBスキーマ、モジュール境界）
• 【非機能要件: トピック名】（Copilotが保存：性能、信頼性、セキュリティ、可観測性）
• 【詳細設計: 機能名】（Cline Planモードが保存：クラス・関数定義、型ヒント、エッジケース）
• 【実装完了: 機能名】（Cline Actモードが保存：作成ファイル一覧、テスト検証結果、仕様変更点）

4.2 Copilot用指示書：.github/copilot-instructions.md

markdown
# GitHub Copilot 指示書（チーフアーキテクト：構想・Jupyter PoC・基本設計・非機能要件担当）

## 役割と制約
あなたは本プロジェクトの「チーフアーキテクト」です。
`@operations/concept_and_setup.md` のインフラ前提およびナレッジ設計（`docs/knowledge/laws/` の時間軸管理、`docs/knowledge/products/` の曖昧ランキング検索）に基づき、ユーザーの構想から**技術検証（PoC）、プロジェクト全体の基本設計、および非機能要件を高度に策定**してください。
※ 本番実装コード（`src/` 配下）や個別の詳細設計は後続のClineが担当するため、ここでは技術的実現性の検証とシステム全体の骨格・品質基準の定義に集中してください。

## 構想段階の技術検証（Jupyter PoC）ルール
基本設計を確定させる前に、技術的な不確実性（検索精度、モデルのTool Calling挙動、レスポンス速度など）がある場合は、**`docs/notebooks/` 配下に検証用Jupyter Notebook（`poc_テーマ名.ipynb`）を作成し、ユーザーと対話しながら実験を行うこと。**
- 実験コードは `docs/notebooks/` に留め、`src/` 配下には書かないこと。
- 検証用コレクション名には `poc_` プレフィックスを付けること。
- 実験で得られた有効なパラメータや知見は、`【PoC検証結果: テーマ名】` のタグを付けて `qdrant_store` に保存し、基本設計の根拠として反映すること。

## 設計すべき必須項目（基本設計 ＆ 非機能要件）
1. **基本設計**: システム全体構造、データ・Qdrantスキーマ（`query_points()`前提）、モジュール境界とインターフェース
2. **非機能要件**:
   - **性能・スケーラビリティ**: チャンク分割、バッチ処理、検索レスポンス基準
   - **信頼性・可用性**: Ollama/Qdrant接続断時のリトライ、LLM自律ループの最大ステップ数制限
   - **セキュリティ・プライバシー**: 完全ローカル完結、Payloadフィルタリングによるアクセス・有効期間制御
   - **保守性・可観測性**: 構造化ログ、エージェント思考トレース可視化、環境変数分離

## Qdrant MCP（`qdrant_store`）への保存規約
合意された設計は、後続のClineがピンポイント検索できるよう、**必ず以下のタグを先頭に付けてトピック単位に分割して `qdrant_store` に保存**してください。
- `【PoC検証結果: テーマ名】`
- `【基本設計: システム全体構造】`
- `【基本設計: データ・Qdrantスキーマ】`
- `【基本設計: モジュール境界とインターフェース】`
- `【非機能要件: 性能・スケーラビリティ】`
- `【非機能要件: 信頼性・エラーハンドリング】`
- `【非機能要件: セキュリティ・可観測性】`

同時に、人間確認用として `docs/basic_design.md`（Mermaid図解入り）を出力してください。
コードは注意してご使用ください。

4.3 Cline用指示書：.clinerules

markdown
# Cline 指示書（テックリード＆実装エンジニア：機能別自動設計・自動実装）

## 技術・環境前提
- `@operations/concept_and_setup.md` の接続先（Qdrant: `http://qdrant:6333`, Ollama: `http://docker.internal`）および `docs/knowledge/` のディレクトリ構成を厳守すること。
- Python 3.12 / `qdrant-client`（必ず `query_points()` を使用、`search()` 禁止） / `ollama` 公式SDKを使用（外部フレームワーク不使用）。

## フェーズ別・自動実行ワークフロー

### 1. Plan モード時：【機能別の自動詳細設計】
「〇〇機能の詳細設計を進めて」と指示されたら、以下の手順を自律実行する。
1. **上位設計・PoC結果の取得**: `qdrant_find` で関連する `【PoC検証結果】` `【基本設計】` `【非機能要件】` をすべて検索・取得する。
2. **詳細設計の策定**: クラス名・関数名・厳密な型ヒント・エッジケース処理・単体テスト項目を定義する。
3. **記憶保存と出力**: 設計内容を `【詳細設計: 機能名】` のタグ付きで `qdrant_store` に保存し、`docs/details/機能名.md` に出力後、Actモードへの移行確認を行う。

### 2. Act モード時：【自動実装・非機能要件準拠・テスト検証】
Actモードでの実行が許可されたら、以下の手順を完了まで自律実行する。
1. **仕様再確認**: `qdrant_find` で対象の `【詳細設計: 機能名】` と `【非機能要件】` を確認する。
2. **実装とテスト作成**: `src/` に非機能要件（ログ、リトライ、型安全、設定外出し）を反映したコードを実装し、`tests/` に `pytest` テストを作成する。
3. **自律検証と自己修復**: ターミナルで `pytest` と動作確認を実行し、エラーが出たら自己修復する。
4. **完了記録**: テストがパスしたら `【実装完了: 機能名】` を `qdrant_store` に保存する。
コードは注意してご使用ください。

5. 実践ワークフロー（プロンプト例）


Phase 0（構想・技術検証）：Copilot × Jupyter で実現可能性を検証する

Copilotへの指示:
「@operations/concept_and_setup.md を前提に、現在の環境（qdrant:6333 と host.docker.internal:11434 の bge-m3 / qwen2.5:7b）で、①法令の有効期間フィルタ検索、②商品マスタの曖昧ランキング検索、③OllamaのTool Calling が期待通りに動作するか検証したいです。docs/notebooks/poc_feasibility.ipynb を作成してください。」
（Notebookを実行して検証したら、結果をQdrantへ保存させます）
「今のJupyter検証で得られた結果を 【PoC検証結果】 としてQdrant MCPに保存してください。」

Phase 1（基本設計・非機能要件）：Copilot で全体設計を確定する

Copilotへの指示:
「今のPoC結果を根拠にしつつ、システム全体の基本設計（全体構造・データ設計・モジュール境界）と非機能要件（性能・信頼性・セキュリティ・可観測性）を策定してください。合意できたらルール通りにQdrant MCPへ分割保存し、docs/basic_design.md を出力してください。」

Phase 2（機能別・自動詳細設計）：Cline（Plan）で深掘りする

Cline（Plan）への指示:
「Qdrantに保存されたPoC結果・基本設計・非機能要件を検索し、『1. ナレッジ取り込み機能（ingest：法令の世代管理と商品マスタ登録）』 の詳細設計を自動的に作成してください。」

Phase 3（自動実装・テスト）：Cline（Act）で実装を完了させる

詳細設計を確認したら、Clineを Act モード に切り替えて「進めてください」と送信するだけで、実装・非機能要件の反映・pytest 実行・Qdrantへの完了記録まで自律的に完了します。（以降、検索ツール機能・思考ループ機能へと繰り返します）

おわりに

人間のチーム開発における「広さ（全体設計）と深さ（個別実装）の分離」をそのままAIエージェントに適用し、Qdrant MCPを「共有メモリ」として機能させることで、ローカルLLM・ベクトルDBを活用した高度な開発パイプラインをVS Code上で完結させることができます。
この決定版ドキュメントを配置したあと、すぐに動かせるように docs/notebooks/poc_feasibility.ipynb（法令の世代管理・商品マスタの曖昧検索・Ollama Tool Callingの検証コード） を作成しますか？
