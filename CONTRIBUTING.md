## 修改現有遊戲資訊

請修改 `games.json` 檔案，目前已有的鍵值為：

* `identifier`：遊戲標識符
* `name`：遊戲名稱
* `releaseYear`：遊戲發行年份
* `keymaps`：遊戲操作鍵位
* `executable`：遊戲執行檔
* `links`：遊戲連結
* `cheats`：作弊指令
* `coverFilename`：封面圖檔名
* `sha256`：遊戲壓縮檔（zip）的 `sha256` 值

範例：

``` json
"仙剑奇侠传": {
  "identifier": "仙剑奇侠传",
  "name": {
    "zh-Hans": "仙剑奇侠传",
    "zh-Hant": "仙劍奇俠傳",
    "en": "The Legend of Sword and Fairy"
  },
  "releaseYear": 1995,
  "executable": "PAL!.EXE",
  "keymaps": {
    "←→↑↓": "移動",
    "Alt": "顯示選單、取消操作",
    "Enter/Ctrl/Space": "對話、調查、選單選擇"
  },
  "cheats": {
    "cass": "得到金錢250元（15%的機率是災難）",
    "vers": "顯示版本",
    "memy": "記憶體檢查",
    "test": "記憶體測試",
    "joke": "海盜魷魚俱樂部圖片",
    "damn, darn,or heck": "住宅區的土地改劃為教會",
    "porn": "損失 $3,000"
  },
  "links": {
    "仙劍奇俠傳攻略": "https://chiuinan.github.io/game/game/intro/ch/c11/pal/"
  },
  "coverFilename": "cover.png",
  "sha256": "ef209d15734a9e2e533d9a73f2550b3524be5c4cfd5b0ed68c82df6638784adb"
}
```

## 新增遊戲
請在 `games.json` 中新增，具體可參考上面的 `json` 範例，其中 `identifier`、`executable`、`sha256` 為必填。

將遊戲封面圖片複製至 `img/<identifier>/cover.<suffix>`，將 `<identifier>` 修改為遊戲標識符，`<suffix>` 修改為圖片副檔名。

並將遊戲檔案打包為 zip，計算其 `sha256` 值；將其複製至 `bin/<identifier>.zip` 並測試執行。

若測試成功，請將 `zip` 檔發佈至網路，並提交 [Pull Request](https://github.com/rwv/chinese-dos-games/pulls)

