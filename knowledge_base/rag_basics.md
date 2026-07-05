# RAG Basics

RAG 是 Retrieval-Augmented Generation 的縮寫，中文可以理解為檢索增強生成。它的核心概念是先從知識庫檢索相關資料，再把資料組成 context，最後交給模型生成回答。

Retrieval 負責從文件、資料庫或向量資料庫中找出與使用者問題相關的內容。這一步決定模型能不能拿到正確資料。

Augmentation 或 Context Assembly 負責把使用者問題、檢索結果、回答規則與限制條件組合成模型可使用的上下文。這一步會直接影響回答品質。

Generation 負責根據組好的 context 產生回答。在好的 RAG 系統中，模型不應該脫離 context 自由發揮。如果找不到足夠資料，系統應該明確回覆資料不足。