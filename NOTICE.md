# 署名与第三方许可

## 1. 作品署名

| 项目 | 内容 |
|---|---|
| 作品名 | 星光圣诞 · 2.0 高定自定义版 |
| 作者 | **芝士百宝盒**（抖音账号昵称：芝士百宝箱，经作者本人确认二者为同一人） |
| 原版出处 | <https://aizhishifenxiang.cn/starlight-tree.html> |
| 作者抖音号 | **66252400862** |
| 作者抖音主页 | <https://www.douyin.com/user/MS4wLjABAAAAYlRR6jMoUheqabFgAjm_LAPk6Sy-s-QMq3wI21V2LD8> |
| 本作品视频 | <https://www.douyin.com/video/7716123898002217408> |
| 页面内署名 | 定制面板下方固定显示「作者：芝士百宝盒」（`.atelier-credit`） |

要求：转发、镜像、二次分发时保留上述署名、原版链接与抖音号；不要删改页面内的作者署名。

## 2. 内置第三方组件

本单文件网页内嵌了以下开源组件，完整许可文本已随文件内嵌在
`index.html` 的 `<script type="text/plain" id="offline-licenses">` 段中（约 1.4 MB）：

| 组件 | 许可 |
|---|---|
| three.js r181 | MIT |
| @mediapipe/tasks-vision（含 wasm 与 hand_landmarker 模型） | Apache-2.0 |
| 其余 wasm/Emscripten 依赖项 | 各自许可，已一并收录在 licences 段 |

**请不要删除 `offline-licenses` 段**：它既是合规要求，也是离线运行的一部分。

字体方面内嵌了 Cormorant Garamond（SIL Open Font License）与 Noto Serif SC（SIL Open Font License）的分片，同样属于可自由分发的字体。

## 3. 著作权归属与许可

**本作品（`index.html` 及其中的全部代码、视觉设计、文案）的著作权归原作者「芝士百宝盒」所有。**

本仓库的角色是**经作者授权代为发布**，维护者**不享有该作品的著作权**：

- 复刻、反编译、格式化、拆包、去掉标题里的三个字——这些都不产生新的著作权，也不会让权利转移；
- 因此许可证由作者以本人名义给出（版权人一栏写作者），维护者只负责发布，不代替作者表态。

**当前许可：MIT + 附加署名要求**（全文见 [`LICENSE`](LICENSE)）

允许任何人免费使用、复制、修改、合并、发布、再许可、销售，**唯一条件**：

1. 保留版权声明与许可声明；
2. 保留作者署名「芝士百宝盒」与原版出处 <https://aizhishifenxiang.cn/starlight-tree.html>；
3. 不得删除或替换页面内固定的「作者：芝士百宝盒」。

换句话说：**随便用，标明是谁做的就行。**