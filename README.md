# 🎮 中文 DOS 遊戲（子專案資料）

此目錄為 chinese-dos-games 子專案資料在本 Web 專案中的對應位置，主要包含遊戲清單（games.json）、封面、批次下載腳本等。

- 上游專案（原作者）：https://github.com/rwv/chinese-dos-games
- 本 Fork（anomixer）：https://github.com/anomixer/chinese-dos-games
- 線上清單：https://dos.lol/games

## 目錄結構
- `games.json`：遊戲清單與中/英名稱、SHA256、封面檔名、可執行檔等資訊。
- `download_data.py`：批次下載所有遊戲 zip（選用；本分支預設走按需下載）。
- `convert_zh_hant.py`：一次性繁體化腳本（OpenCC `s2twp`），將缺少或未繁化的 `name.zh-Hant` 寫回。
- `img/`：遊戲封面圖片（`img/<identifier>/cover.*`）。
- `bin/`：遊戲 zip 快取目錄（由上層 Web 伺服器「按需下載」產生；不建議提交版控）。

## 使用方式
### 1) 按需下載（本分支預設）
- 上層 Flask 路由 `GET /bin/<identifier>.zip` 會：
  1. 檢查 `static/games/bin/<identifier>.zip` 是否存在且 SHA256 正確；
  2. 若無，從遠端下載並驗證後快取至 `bin/`；
  3. 前端以 Emularity 的 `mountZip` 直接掛載 zip（不做伺服器端解壓）。
  4. 若 zip 結構壞掉，可在管理頁將該 identifier 標記為缺檔（寫入 `missing.json` 的 `manual`）。

### 2) 批次下載（選用）
```bash
python download_data.py
```
- 若下載遇到問題，可參考上游 Issue： https://github.com/rwv/chinese-dos-games/issues/26

### 3) 一次性繁體化（建議）
```bash
# 需先安裝 OpenCC：
# python -m pip install opencc-python-reimplemented
python convert_zh_hant.py
```
- 會以 `s2twp`（臺灣用語）將 `name.zh-Hans` 轉成 `name.zh-Hant`，先建立備份再寫回 `games.json`。
- 若要排除特定壞檔，亦可手動維護 `missing.json` 的 `manual` 欄位。

## 與上游比較（rwv vs anomixer）

| 項目 | 上游 rwv/chinese-dos-games | 本 fork anomixer/chinese-dos-games |
| --- | --- | --- |
| 名稱資料（繁體 zh-Hant） | 以 `zh-Hans`（簡體）為主，`zh-Hant` 覆蓋不完整 | 提供 `convert_zh_hant.py`（OpenCC `s2twp`）一次性補齊 `zh-Hant` 並寫回 `games.json` |
| 批次下載 | `download_data.py` | 同上（保留），可與 Web 子專案的按需下載並存 |
| 遠端檔可用性檢查 | 無 | `update_list.py` 逐一檢查遠端 zip 是否存在，輸出 `missing.json` |
| 缺檔管理 | 無 | `missing.json` 支援 `missing`（掃描）與 `manual`（人工標記）兩類，Web 子專案啟動時會過濾 |
| 文件 | 簡體為主 | README 繁體化，補充與 Web 子專案整合之使用說明 |

> 提示：本子專案與 anomixer/chinese-dos-games-web 整合時，Web 會在啟動時讀取 `missing.json`（含 `manual`）過濾清單，並在管理頁支援一鍵標記缺檔。

## 鳴謝（Credits）
- [dreamlayers/em-dosbox: An Emscripten port of DOSBox](https://github.com/dreamlayers/em-dosbox)
- [db48x/emularity: easily embed emulators](https://github.com/db48x/emularity)
- [衡蘭若芷製作的 DOS 遊戲合集](https://tieba.baidu.com/p/3962261741)
