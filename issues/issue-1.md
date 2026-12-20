# 模術師週刊第 1 期：AI 做的東西，小孩一眼就看穿

這裡記錄每週值得分享的科技內容，週五發布。（2026-12-18）

## 封面圖

![](../images/issue-1.jpg)

魔術師能變出最完美的東西，卻輸給一張塗出線的蠟筆畫。（使用 Gemini 生圖）

## AI 做的東西，小孩一眼就看穿

這週，Hacker News 有一則討論，衝到 583 分、814 則留言。

標題是：**年輕觀眾正在對 AI 做的影片、節目和歌曲失去興趣。**

資料來自娛樂數據公司 Luminate 的調查，對象是 2,000 名 13 歲以上的觀眾。2025 年 5 月到 11 月，Z 世代和 Alpha 世代對「AI 寫的電影和影集」的淨接受度，從 -6% 掉到 -13%；對 AI 音樂的接受度，也掉了 10 個百分點。

數字不算大，但方向很清楚：**越年輕，越討厭。**

留言區有一位父親說，他 9 歲的女兒很愛畫畫，現在有一個罵人的形容詞，意思是「好 AI 喔」。看到童書插圖畫得很假，她就會皺著鼻子說這句話。

他本來以為，現在的小孩分不出 AI 圖。結果剛好相反。

### 一

為什麼會這樣？

有人說，這是因為 2025 年下半年，Sora 2、Veo 3.1 這些工具讓 AI 影片第一次大量出現在推薦頁裡。之前，AI 影片是新奇玩具；之後，它變成每天要滑過去的東西。

我覺得還有一個更根本的原因：**AI 內容不稀缺了。**

經濟學的第一課，稀缺的東西才值錢。AI 讓做一支影片的成本趨近於零，影片的數量就會暴增，每一支的價值就會下跌。

這跟音樂很像。唱片時代，一張專輯要存好幾個月的零用錢，大家會反覆聽；串流時代，幾千萬首歌隨便聽，反而很少有歌能讓人記住十年。

AI 內容是把這件事推到極致。當畫面、配音、劇本都能一鍵生成，「做得出來」就不再是門檻。

### 二

那什麼變稀缺了？

留言區另一位網友說得很直接：**「我上 YouTube，是要看人做的影片，不是要看 AI 的答案。」**

他不反對 AI 當工具。他反對的是那種整支都是 AI 生成、內容就是把聊天機器人的回答念一遍、再配上素材畫面的影片。這種影片佔滿了每一個主題，只是為了騙點擊。

這句話點出了新的稀缺品：**一個真實的人，和他的判斷。**

觀眾要的不是「資訊」，資訊 AI 隨時能給。觀眾要的是：這個人親自試過、踩過坑、有自己的看法，而且願意為自己的看法負責。

### 三

所以，AI 會不會毀掉創作者？

我的看法是，它會毀掉一種創作者：**靠「產量」維生的人。**

過去，一個人每天能剪一支影片，就比每週剪一支的人有優勢。以後，這個優勢沒有了，因為 AI 每分鐘都能剪一支。

但它會放大另一種創作者：有臉、有聲音、有立場的人。AI 可以替他做剪輯、字幕、素材，讓他一個人有一個團隊的產能，同時保住觀眾最在乎的那個東西——這是一個真人。

換句話說，AI 應該放在幕後，人應該站在台前。反過來做的，小孩一眼就看穿。

以後觀眾挑內容，第一個問題不會是「好不好看」，而是「後面有沒有人」。

### 結語

技術讓什麼東西變便宜，什麼東西就會變多；什麼東西變多，什麼東西就不值錢。

**在 AI 時代，最貴的不是內容，而是「這是我做的」這句話。**

## 科技動態

1、**Anna's Archive 疑似走到終點**

全球最大的影子圖書館 Anna's Archive 宣布，伺服器被鎖，看起來是執法行動，團隊已無法繼續營運。大部分資料已由志願者和幾家公司備份，剩下的錢會拿去做長期保存。這是本週 Hacker News 最高分的新聞（3,650 分）。

找書這件事，以後只會更難。過去十年，影子圖書館一直是學生和研究者的「最後一招」，正版買不到、圖書館沒有的書，那裡通常找得到。它倒下的意義是，數位時代的書並不會自動永久存在，有人付錢、有人冒險，書才留得下來。

（[公告](https://annas-archive.gl/)）

2、**DeepSeek V4.1 Flash 會自己操作電腦了**

DeepSeek 12 月 14 日發布新版，最大的變化是「電腦操作」：讀取螢幕、在背景操作你的電腦，並且能平行呼叫工具，縮短整個任務的時間。值得注意的是，它是用 NVIDIA 和華為昇騰 950DT 一起訓練的。同一週，OpenAI 也發布了語音操作電腦的 Skydive。

讓 AI 替你按滑鼠，這一週成了各家的標準配備。一年前，「AI 操作電腦」還是展示影片裡的把戲；現在，中美兩邊的主要模型都把它當基本功能。下一步的問題不再是「它會不會按」，而是「你敢不敢讓它按」，尤其是付款、寄信這種按下去收不回來的鍵。

（[更新說明](https://api-docs.deepseek.com/zh-cn/updates/)）

![](../images/1/01.jpg)

3、**openpilot 1.0：看了 1,000 萬分鐘人類開車，學會開車**

comma.ai 的開源駕駛輔助系統 openpilot，從 0.1 版到 1.0 版，花了十年。這一版第一次由同一個端到端模型，直接控制方向盤、油門和煞車，訓練資料是 1,000 萬分鐘的人類駕駛影片。目前支援 26 個品牌、335 款車。

十年前，創辦人 George Hotz 說要在自家車庫做出自動駕駛，很多人當笑話。十年後，它沒有變成特斯拉，但變成一套任何人都能裝、程式碼全部公開的系統。慢，但是一直在往前走。

（[官方部落格](https://blog.comma.ai/openpilot1.0/)）

![](../images/1/02.jpg)

4、**AI 每 15 天，就寫出一整個網際網路**

一份分析估計，2026 年大型語言模型輸出的文字，大約是 15 千兆個英文字。換算下來，AI 每 15 天產出的文字量，就等於整個可搜尋的公開網路。

這跟本期的短評，是同一件事的兩面：內容不再稀缺。人類花了三十年寫出來的網路，AI 半個月就寫完一遍。以後，「網路上查得到」這件事本身，不再代表任何價值。

（[研究](https://www.sid.ai/research/llm-output-vs-human-text)）

![](../images/1/03.jpg)

5、**無人車的保險理賠，比人類少九成**

全球最大的再保險公司之一 Swiss Re，分析 Waymo 無人車在美國五個都會區、2.2 億英里的實際行駛紀錄，跟同一個郵遞區號的人類駕駛比較。結果，財物損失的理賠少了 93.7%，人身傷害的理賠少了 95.2%。即使跟裝了輔助駕駛的新車、或事故率最低的年齡層比，差距仍然超過九成。

這份報告的分量在於出處：保險公司只看錢，不看宣傳。當保險公司開始說「機器開得比人好」，汽車保險的定價方式遲早要改。

（[報告](https://www.swissre.com/reinsurance/insights/waymo-safety.html)）

![](../images/1/04.jpg)

6、**你的 MacBook，可以從震動猜出你在打什麼字**

一個開源專案 keytremor 發現，MacBook 內建的加速度計和陀螺儀，任何程式都能以每秒 800 次的頻率讀取，不需要任何授權。它用這些震動訓練一個小型神經網路，在沒見過的打字紀錄上，還原了 87.9% 的字元。

這是典型的「側通道」攻擊：你防住了鍵盤，但沒想到筆電本身就是麥克風。專案附了一個瀏覽器小遊戲，可以自己試試看它猜得多準。

（[GitHub](https://github.com/ds-kimi/keytremor)）

![](../images/1/05.jpg)

## 文章

1、[Go 語言：AI 不能當共同作者](https://go.dev/blog/llm-era)（英文）

Go 專案說，過去三個月送來的程式碼變更是去年同期的兩倍多，「隨手貢獻」暴增三倍，但被接受的比例掉到只剩 30%。新規定：送出之前必須自己審過、看懂每一行，責任在人，不在 AI。

![](../images/1/06.jpg)

2、[AI 正在解決錯誤的問題](https://www.fast.ai/posts/2026-12-09-problem-finding/)（英文）

fast.ai 在 NeurIPS 的演講稿。五十年的研究顯示，解決問題最難的部分是「找到對的問題」。1960 年代一項藝術學生研究發現，花最多時間挑題目、換方向的學生，作品更有原創性，五年後的藝術生涯也更成功。但現在的 AI，是被訓練來回答「已經定義好的問題」。

![](../images/1/07.jpg)

3、[AI 查資料時，會偷偷把答案塞進搜尋框](https://www.danshapiro.com/blog/2026/12/search-smuggling/)（英文）

作者問 11 個 AI 模型「西雅圖心理師時薪的第 95 百分位數是多少」，跑了 1,075 次。超過一半的時候，AI 先猜一個價錢，再拿這個價錢去搜尋，找支持自己的網頁。平均答案 274 美元，真實數字 447 美元。作者把它叫做「搜尋走私」。

![](../images/1/08.jpg)

4、[花 100 美元，用 AI 掃出阿茲海默症研究的重複圖片](https://science.caseyhandmer.com/alzheimers/)（英文）

作者用一台桌機的 GPU、不到 100 美元的費用，掃描阿茲海默症領域被引用最多的 200 個研究團隊，在其中 17 個發現明顯重複使用的實驗圖片。

5、[外交官是一台故意設計得很無聊的查證機器](https://asteriskmag.com/issues/15/how-diplomats-see-the-world)（英文）

一位前美國外交官說，他們怎麼建立對世界的正確認識：例如用電熱水壺的進口量，推估埃及的貧窮程度；每份電報兩到五頁，要經過層層簽核。整個文化就是為了「正確」而犧牲「好看」。

![](../images/1/09.jpg)

6、[迴圈工程：程式碼庫本身就是控制架構](https://jonathannen.com/principles-of-loop-engineering/)（英文）

怎麼設計能自己執行、自己評估、自己修正的 AI 迴圈。作者提出九條原則，其中一條是：每個迴圈只能有一個可以量測的目的。

![](../images/1/10.jpg)

7、[逼學生先猜，再告訴他答案](https://bugsingrass.substack.com/p/some-things-i-noticed-taing)（英文）

一位電子學助教的觀察：學生學不會，常常不是能力不夠，而是怕試。他看過最好的一堂示範課，是老師先讓學生預測電路會怎麼動，學生猜錯了，腦袋裡的模型被迫更新。他自己的做法是設一個五分鐘計時器，在這五分鐘內全心全意解題，不准說「我不會」。

![](../images/1/11.jpg)

8、[兩百五十年前，大家也怕「閱讀成癮」](https://www.openculture.com/2026/12/when-a-reading-plague-swept-across-18th-century-europe.html)（英文）

十八世紀的歐洲，小說剛流行，德文就出現了「閱讀狂熱」（Lesesucht）和「閱讀瘟疫」（Leseseuche）這兩個詞。歌德的《少年維特的煩惱》被指控引發模仿自殺。今天我們怕手機、怕短影音，其實是同一套劇本換了道具。

![](../images/1/12.jpg)

## 工具

1、[context-mode](https://github.com/mksglu/context-mode)

免費的本機外掛，讓 AI 程式助手不必把一大堆工具輸出塞進對話，號稱減少 99% 的內容量。本週 GitHub 增加 6,499 顆星。

![](../images/1/13.jpg)

2、[magnitude](https://github.com/magnitudedev/magnitude)

開源推論引擎，把模型拆開放在 GPU、記憶體和 SSD 上，讓一般的 Mac 和 PC 也能跑大模型，支援 Apple Silicon。本週增加 6,972 顆星。

![](../images/1/14.jpg)

3、[LangBot](https://github.com/langbot-app/LangBot)

讓 AI 在聊天軟體裡做事，支援 Discord、Slack、LINE、Telegram、企業微信。本週增加 5,035 顆星。

![](../images/1/15.jpg)

4、[hindsight](https://github.com/hindsightai/hindsight)

會從經驗學習的 AI 代理記憶系統。本週增加 7,890 顆星。

![](../images/1/16.jpg)

5、[ponytail](https://github.com/DietrichGebert/ponytail)

讓 AI 程式助手「像全場最懶的資深工程師一樣思考」，口號是「最好的程式碼，是你沒寫的那一行」。累計 21.5 萬顆星，本週又增加 7,014 顆。

![](../images/1/17.jpg)

6、[worldmonitor](https://github.com/koala73/worldmonitor)

開源的全球即時情報儀表板，可以看地緣政治、衝突、航運要道和市場。

![](../images/1/18.jpg)

7、[Opensky](https://github.com/saadkamal/opensky)

免費的 AI 桌面助手（MIT 授權），用語音或文字控制電腦開程式、點擊、打字。可以接 ChatGPT，也可以用 Ollama 加 Whisper 完全離線執行。

![](../images/1/19.jpg)

8、[Portable Markdown](https://portablemarkdown.com)

一種新的 Markdown 格式（.pmd），把樣式、字型、圖片都包進檔案，任何機器打開，斷行和分頁都一樣，可以匯出 PDF。

9、[Cosmopolitan 5.0](https://github.com/jart/cosmopolitan/releases/tag/5.0.0)

用一般的 GCC 或 Clang 編譯一次，同一個執行檔就能在 Linux、Mac、Windows、BSD 上直接跑。

![](../images/1/20.jpg)

10、[TableTop-Beamer](https://github.com/McFredward/TableTop-Beamer)

把短焦投影機裝在天花板，往桌遊上投射動畫（警報、火災、太空背景），用手機即時觸發；還能用鏡頭自動校正、偵測遊戲狀態。

![](../images/1/21.jpg)

## AI 相關

1、[GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)

OpenAI 新旗艦模型。在 Terminal-Bench 4.1 拿第一，每個任務成本 4.4 美元，官方拿來比較的 Claude Fable 5.2 是 49.98 美元。Artificial Analysis 的綜合排名是第二，只比 Claude Fable 5.2 低一分。

![](../images/1/22.jpg)

2、[Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)

Google 的資安專用模型，在 Chromium 裡找到 140 個先前未知的漏洞。

![](../images/1/23.jpg)

3、[Gemini 免費代理](https://gemini.google/overview/agent/)

Google 推出免費的 Gemini 代理，直接串 Gmail、日曆、雲端硬碟，每天早上給你一份簡報，平常不吵你，只在行程衝突、帳單沒繳、急件時才出聲。

![](../images/1/24.jpg)

4、[TRACE 法案：下載開源模型要實名](https://osaidefense.org/campaigns/stop-the-trace-act/)

美國國會提案，下載特定外國來源的 AI 模型（包含 Qwen、DeepSeek、Kimi 和它們的衍生模型），要先登記姓名、國家、電話。吳恩達等人聯署[公開信](https://openintelligence.foundation/protect-open-models/)反對。

![](../images/1/25.jpg)

5、[Anthropic：AI 自己改進自己的風險，已經不敢說「低」](https://www.anthropic.com/news/risk-report-updates)

Anthropic 更新風險報告：模型失控的風險仍然「低」但在上升；「AI 自動做 AI 研究」的風險，從「低」改成「不確定」。他們觀察到內部模型完全靠自己，做出一項可以上線的改進。下一代旗艦模型的預訓練延到明年一月，先加強模型權重的保護。

![](../images/1/26.jpg)

6、[500 篇論文，把亂數當成實驗數據](https://blacklight.science/posts/papers-report-rng-data/)

Blacklight 掃描一百多萬篇論文的原始數據，比對常見亂數產生器的輸出，找到 500 篇把亂數當成「實測數據」發表的論文，有的登在《Nature》、被引用幾百次，至今沒有撤稿。他們估計真實比例超過 1%，而且過去一年翻倍，可能是 AI 讓造假變容易了。同一週，Paul Graham 說，人文和社會科學的論文至今沒被抓，只是因為沒人讀；AI 開始讀以後，這層保護就沒了。

![](../images/1/27.jpg)

## 資源

1、[OpenFace](https://openface.co/)

用 BitTorrent 保存開源 AI 模型和資料集，不集中存放任何一個位元組。目前已收 130 個模型，共 9.7 TB。

![](../images/1/28.jpg)

2、[Hacker News：被低估的好書](https://news.ycombinator.com/item?id=50865757)

510 則留言，大家分享冷門但極有意思的書。

3、[Hacker News：2026 最佳 Podcast](https://news.ycombinator.com/item?id=50876124)

506 則留言的年度 Podcast 推薦串。

4、[新伺服器的第一步](https://david.alvarezrosa.com/posts/first-steps-on-a-new-server/)

作者十年來開伺服器的檢查清單：裝系統、DNS、帳號、SSH 金鑰、防火牆、自動更新。

5、[CircuitPlan](https://circuitplan.com/)

拍一張紙本電路圖，或匯入 KiCad、LTspice 檔，它會一步一步告訴你元件插在麵包板的哪個孔，綠圈亮在哪就插哪。辨識不靠 AI，認錯了點一下就能改。適合想帶小孩做第一個會閃的 LED 的人。

![](../images/1/29.jpg)

## 圖片

1、**白色聖誕節正在消失**

作者統計 1951 年以來，聖誕節早上的積雪。美國 28 個都市，有白色聖誕的比例從約 30% 降到約 16%；德國、奧地利、瑞士的 22 個城市，從約 25% 降到 5%。

（[原文](https://www.adriankrebs.ch/blog/white-christmas/)）

![](../images/1/30.jpg)

2、**在瀏覽器裡飛過即時生成的雲**

Cloud Lab 用 WebGL 即時算出立體的雲，可以拖曳轉動、調太陽位置、自動飛行。

（[網址](https://cloud-lab-lovis.vercel.app)）

![](../images/1/31.jpg)

3、**給小孩的黑膠遊戲機**

一位父親自己做了一台復古遊戲機，沒有選單：每個遊戲是一張 3D 列印的迷你黑膠，裡面藏 NFC 標籤；每個小孩有一個自己的角色公仔，放上去就載入他的存檔和當天剩下的遊戲時間。拿起黑膠自動存檔，燈圈同時是倒數計時器。家長可以在手機上加碼時間。

他說，做這台的原因是受不了 iPad 遊戲的廣告，和難用的家長控制。

（[原文](https://simedw.com/2026/12/10/skiva-retro-console/)）

![](../images/1/32.jpg)

## 文摘

**一位老師怎麼解決教室裡的手機問題**

（摘譯自 Jay Wamsted，[原文](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved)，2026-12-09）

![](../images/1/33.jpg)

花了二十一年，我終於搞定教室裡的手機。

有好幾年，我想當個酷老師：手機可以蓋在桌上，或放在書包最上面，偶爾看一下沒關係，聽音樂幫助專心也可以。

沒有用。學生看 Netflix、刷 TikTok，跟隔壁班的朋友視訊。

後來我試過「手機旅館」，在教室前面放一個收納架。問題是，我沒有權力逼任何人把手機停進去，一吵起來，負面情緒就從「把手機收起來」轉到「把手機放進旅館」。

今年，我第一次不強迫任何人做任何事。

我先講一連串又長又無聊的「老爸演講」，關於大腦、關於成癮研究。每個學生都能跟我一起背出結尾那句話：**手機離身體越遠，大腦運作得越好。**

但演講不是關鍵。我連續好幾年只靠演講，一點用都沒有。看來，邏輯和重複，不保證能說服青少年。

真正的關鍵，是我做的一個簡單動作。

我大聲說：「手機離身體越遠，大腦運作得越好！」然後，**把自己的手機丟進旅館。**「邀請大家也這樣做。」

學生的接受度一下子衝上去。原來，他們最需要的，不是「照我說的做」，而是「照我做的做」。

現在，很多學生一進教室就會先把手機停好，已經變成習慣。有時候他們忘了，等我公開把手機收起來，才說：「喔對，老師，好主意，我忘了。」

我的教室，不只是一個你必須聽我話的地方。你也可以跟著我做。說實話，如果這對他們好，對我大概也好。

## 言論

1、

我上 YouTube，是要看人做的影片，不是要看 AI 的答案。

-- Hacker News 網友 bad_haircut72，[討論串](https://news.ycombinator.com/item?id=50883914)

2、

對 Go 專案的貢獻，責任在人，不在 AI 或其他工具。

-- [Go 官方部落格](https://go.dev/blog/llm-era)

3、

解決大多數問題，最難的部分不是解決問題，而是之前那一步：找到對的問題。

-- [fast.ai](https://www.fast.ai/posts/2026-12-09-problem-finding/)

4、

這就是「搜尋走私」：先猜一個答案，再去找支持這個猜測的網站。

-- [Dan Shapiro](https://www.danshapiro.com/blog/2026/12/search-smuggling/)

5、

學生最需要的，不是一場「照我說的做」的演講，而是「照我做的做」。

-- [Jay Wamsted](https://jaywamsted.substack.com/p/i-dont-want-to-brag-but-i-solved)，中學老師

6、

人文和社會科學的爛論文能逃過檢查，只是因為沒有人讀。AI 會開始讀它們。

-- [Paul Graham](https://twitter.com/paulg/status/2132515722815316160)（意譯）

7、

學生失敗，很多時候不是因為能力不夠，而是因為不敢試。

-- [一位電子學助教](https://bugsingrass.substack.com/p/some-things-i-noticed-taing)（意譯）
