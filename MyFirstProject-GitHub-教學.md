# MyFirstProject：Git 與 GitHub 入門教學

本教學以 `scliu0526/MyFirstProject` 為例。專案使用 Python，包含：

- `app.py`：命令列問候程式
- `test_app.py`：使用 Python `unittest` 的自動測試
- `main`：穩定版本分支
- `agent/add-chinese-greeting`：示範功能分支
- PR #1：將中文問候功能提交給 `main` 審查

## 1. 第一次取得專案

在你希望保存程式碼的目錄中執行：

```powershell
gh repo clone scliu0526/MyFirstProject
cd MyFirstProject
```

確認目前狀態：

```powershell
git status
git branch --show-current
git remote -v
```

## 2. 執行程式與測試

英文問候：

```powershell
python app.py Codex
```

中文問候（位於功能分支或 PR 合併後）：

```powershell
python app.py Codex --language zh
```

執行所有測試：

```powershell
python -m unittest -v
```

## 3. 開始一次新的程式碼變更

先切回 `main` 並同步遠端版本：

```powershell
git switch main
git pull
```

建立功能分支。分支名稱應簡短描述目的：

```powershell
git switch -c agent/my-new-feature
```

修改檔案後查看狀態與差異：

```powershell
git status
git diff
```

執行測試：

```powershell
python -m unittest -v
```

## 4. 建立提交

只加入本次需要的檔案：

```powershell
git add app.py test_app.py
```

再次確認即將提交的內容：

```powershell
git diff --staged
```

建立提交：

```powershell
git commit -m "Add my new feature"
```

提交是 Git 歷史中的一個版本節點。理想的提交應該目的單一、訊息清楚，而且測試通過。

## 5. 推送並建立草稿 PR

第一次推送新分支：

```powershell
git push -u origin agent/my-new-feature
```

建立草稿 PR：

```powershell
gh pr create --draft --base main --fill
```

草稿 PR 適合尚在整理或等待自我檢查的變更。PR 說明至少應包含：

- 改了什麼
- 為什麼要改
- 對使用者的影響
- 如何驗證

## 6. 審查 PR

在 GitHub PR 頁面依序查看：

1. **Conversation**：目的、討論與整體狀態。
2. **Commits**：這個分支包含哪些提交。
3. **Checks**：自動化檢查是否通過。
4. **Files changed**：逐行檢查實際差異。

若審查後需要修改，不必建立新的 PR。留在相同分支修改、測試、提交並推送即可：

```powershell
git add app.py test_app.py
git commit -m "Address review feedback"
git push
```

GitHub 會自動把新提交加入原本的 PR。

## 7. 合併後清理

PR 通過並合併後，在本機執行：

```powershell
git switch main
git pull
git branch -d agent/my-new-feature
```

如果 GitHub 沒有自動刪除遠端分支，可以執行：

```powershell
git push origin --delete agent/my-new-feature
```

## 常用診斷指令

```powershell
git status                 # 工作目錄狀態
git diff                   # 尚未暫存的差異
git diff --staged          # 即將提交的差異
git log --oneline --graph  # 簡潔的提交歷史
git branch -vv             # 分支與遠端追蹤關係
gh pr status               # 與目前帳號或分支有關的 PR
gh pr view --web           # 在瀏覽器開啟目前 PR
```

## 這次範例的實際結果

- 基準程式已提交到 `main`。
- 功能分支：`agent/add-chinese-greeting`
- 功能提交：`b00f878`（加入中文問候）
- 測試提交：`b11cf52`（加入中文測試）
- 驗證：4 項測試通過
- 草稿 PR：<https://github.com/scliu0526/MyFirstProject/pull/1>


