# OMT FST & Bench Year End Party — 免費靜態桌號查詢

## 架構與費用
純 HTML/CSS/JavaScript + `data/seats.json`，可部署到 GitHub Pages 的公開 repository；無 Flask、SQLite、Railway、伺服器運算額度或每次查詢 API 費用。GitHub Pages 免費使用仍受 GitHub 的服務條款、用量限制及可用性影響，不提供活動日 SLA。

**重要資安警告：任何能開啟網站的人都能下載 `data/seats.json`，一次取得所有姓名及桌號。** `noindex` 不是安全機制。不得在未獲公司核准時上傳真實員工名單到公開 GitHub / GitHub Pages。若公司政策禁止公開名單，請改用具伺服器端驗證及權限控管的方案，不應使用本靜態版。請勿將工號、電話、信箱加入 JSON。

## 管理員更新 Excel（在管理員電腦本機執行）
1. Excel 第一列有 `姓名`、`桌號`，例如 `王小明,12`；重名會拒絕整份名單。支援 `.xlsx` 或 UTF-8 `.csv`，上限 5MB / 10,000 筆。
2. 在本機安裝 Python 3、執行 `python -m pip install -r requirements-local.txt`。
3. 將 Excel 放在**專案資料夾以外**（避免誤上傳），於專案根目錄執行：
   `python tools/convert_excel.py "/你的路徑/活動名單.xlsx"`
   Windows 範例：`py tools\convert_excel.py "C:\Users\你的帳號\Desktop\活動名單.xlsx"`
4. 檢查 `data/seats.json` 人數與內容，**確認公司同意公開**後，僅將 `data/seats.json` 更新到 GitHub repo，commit 後等待 GitHub Pages 部署完成。
5. 使用手機無痕視窗／行動網路開正式網址測試：已存在姓名、查無姓名、中文與手機版；建議每次更新後測試。
6. 本方案沒有公開 `/admin` 或線上 Excel 上傳；只有持有 GitHub repo 寫入權限的管理員能發布新名單。若需多位管理員，請透過 GitHub repo 權限管理，開啟 2FA。

## GitHub Pages 部署
1. 建立專用 repo，放入本資料夾的 `index.html`、`assets/`、`data/`、`tools/`、`README.md`；請勿把舊版 `app.py`、SQLite、Excel、`.env`、密碼或任何公司機密一同上傳。
2. GitHub repo → Settings → Pages → Build and deployment → Deploy from a branch → `main` / `(root)` → Save。
3. 公開網址通常為 `https://<username>.github.io/<repo>/`，以 Pages 設定顯示的正式 URL 為準。網站採相對路徑，支援 repo 子路徑。
4. 若你要繼續使用原 Railway 網址，必須另外設定網域轉址或自訂網域；GitHub Pages 不會直接沿用 Railway 的 `up.railway.app` 網址。重新製作指向 Pages 網址的 QR Code。
5. 部署前請先用空白 JSON 測試；未核准之前不要上傳真實名單。

## 本機測試
`python -m http.server 8000`，瀏覽 `http://localhost:8000/`。不要直接雙擊 `index.html`，因為 `file://` 可能無法載入 JSON。

## 活動前建議
在 2027/1/14 前至少一週先完成測試，模擬 300 人反覆查詢；以手機行動網路測試。瀏覽器載入一次名單後本機查詢，不會每次輸入姓名都打 API，但初次開頁仍需讀取 JSON。靜態主機仍可能遇到網路、平台或配額問題，建議準備紙本座位表與現場工作人員備援。活動結束後儘速刪除公開名單，並注意 Git 歷史與快取中仍可能殘留資料。


## 關鍵字查詢（新版）
使用者可輸入姓氏、名字或姓名任意連續字串查詢；若符合多人，最多顯示前 50 位並提示縮小搜尋。查詢不區分英文字母大小寫。注意：此功能可能讓使用者更容易列出其他來賓的姓名與桌號；靜態 JSON 原本也可公開讀取，請先確認公司允許公開名單。
