<h1 align="center">Midea Smart Home</h1>

<p align="center">
  <b>Home Assistant 的美的设备集成</b><br/>
  局域网直连优先 · 云端 v1 / v2 自动兜底 · 用电 / 用水 / 用气统计
</p>

<p align="center">
  <a href="https://github.com/Cyborg2017/midea_smart_home/releases"><img src="https://img.shields.io/github/v/release/Cyborg2017/midea_smart_home?style=for-the-badge&logo=github&color=41BDF5" alt="Release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MITNC--1.1-3DA639?style=for-the-badge" alt="License: MITNC-1.1"></a>
  <a href="https://github.com/hacs/integration"><img src="https://img.shields.io/badge/HACS-Custom-orange?style=for-the-badge" alt="HACS"></a>
  <img src="https://img.shields.io/badge/Home%20Assistant-2025.12%2B-41BDF5?style=for-the-badge&logo=homeassistant&logoColor=white" alt="Home Assistant">
  <a href="https://github.com/Cyborg2017/midea_smart_home/stargazers"><img src="https://img.shields.io/github/stars/Cyborg2017/midea_smart_home?style=for-the-badge&logo=github&color=FFD700" alt="Stars"></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/%E6%8E%A5%E5%85%A5-3%20%E7%A7%8D-2EA043?style=flat-square" alt="3 种接入">
  <img src="https://img.shields.io/badge/%E8%AE%BE%E5%A4%87-41%20%E7%B1%BB-1F6FEB?style=flat-square" alt="41 类设备">
  <img src="https://img.shields.io/badge/%E5%AE%9E%E4%BD%93%E5%B9%B3%E5%8F%B0-17%20%E4%B8%AA-8957E5?style=flat-square" alt="17 个平台">
  <img src="https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E4%B8%AD%20%2F%20EN-D29922?style=flat-square" alt="中 / EN">
  <img src="https://img.shields.io/badge/%E9%80%82%E7%94%A8-%E4%B8%AD%E5%9B%BD%E5%A4%A7%E9%99%86-D73A4A?style=flat-square" alt="中国大陆">
</p>

<p align="center">
  <a href="#quickstart">快速开始</a> ·
  <a href="#features">功能特点</a> ·
  <a href="#connection">接入方式</a> ·
  <a href="#devices">设备支持</a> ·
  <a href="#options">集成选项</a> ·
  <a href="#docs">文档</a> ·
  <a href="#feedback">反馈</a>
</p>

> **适用范围**：本项目面向中国大陆地区的美居（Midea China）账号与设备；非中国大陆区账号/设备不在支持范围内。

---

<h2 id="quickstart">🚀 快速开始</h2>

三步接入：**HACS 安装 → 重启 Home Assistant → 添加集成**

1. **添加仓库**：HACS → 集成 → ⚙️ 自定义存储库 → 填入 `https://github.com/Cyborg2017/midea_smart_home` → 类别选「集成」
2. **安装并重启**：搜索 **Midea Smart Home** 下载，重启 Home Assistant
3. **添加集成**：设置 → 设备与服务 → 添加集成 → 搜索 **Midea Smart Home** → 输入中国大陆美居账号

[![打开您的 Home Assistant 实例并添加此 HACS 仓库。](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Cyborg2017&repository=midea_smart_home&category=integration)

<h2 id="features">✨ 功能特点</h2>

| 能力 | 说明 |
| --- | --- |
| 🖥️ 三通道探测 | 按 `本地 > cloud_v1 > cloud_v2` 优先级选择通道，设备列表用徽标标注实际接入方式 |
| 📥 协议下载 | 首次添加自动下载对应 Lua 协议脚本与 App 插件包 |
| 🧺 多筒洗衣 | 0xD9 复式洗衣机按筒位区分，左右双筒 / 上下双筒 / 三筒均可用 |
| 📊 云端统计 | 油烟机、空调、洗衣机、洗碗机、燃气热水器可读用电 / 用水 / 用气 / 清洁度，默认 6 小时刷新 |
| ⏱️ 轮询可调 | 本地轮询、云端查询、0xD9 双筒轮询可按设备单独配置（三筒由推送驱动） |
| 🔔 在线通知 | 设备离线、恢复在线时可选择发送通知 |
| 🔄 更新提醒 | 内置 update 实体，可配置 12 / 24 小时检查 Release，并在 HA 内直接安装 |
| 🧩 灵活扩展 | 通过 `device_mapping` 映射文件自定义实体，便于适配新机型 |
| ⏳ 待支持 | 通信正常但缺少映射的设备标记「待支持」，并提示提交 Issue |
| 🌐 多语言 | 简体中文、English |

**实体平台**：binary_sensor、button、climate、cover、fan、humidifier、light、lock、number、select、sensor、switch、text、time、update、vacuum、water_heater

<h2 id="connection">🔌 接入方式</h2>

| 接入方式 | 状态与控制 | 适用场景 |
| --- | --- | --- |
| 🖥️ LAN | 设备推送 + 定时轮询；本地 TCP 直连 | 首选，快且不依赖外网 |
| ☁️ Cloud&nbsp;V1 | 云端 Lua 查询；控制走 Lua 接口 | 本地不可达时首选，需有该型号 Lua |
| ☁️ Cloud&nbsp;V2 | 云端 Thing 属性查询；控制写属性 | 云端无该型号 Lua 时使用 |

```mermaid
flowchart LR
    A([添加设备]) --> B{局域网可发现?}
    B -- 是 --> C[🖥️ LAN 直连]
    B -- 否 --> D{云端提供该型号 Lua?}
    D -- 是 --> E[☁️ Cloud V1]
    D -- 否 --> F[☁️ Cloud V2]
```

> 探测结果会记录在设备配置中，设备信息页的型号后会显示对应徽标；云端设备的查询间隔可在「配置轮询间隔时间」中单独调整。

<h2 id="flow">🔄 工作流程</h2>

<table>
  <tr>
    <th align="left">配置</th>
    <th align="left">发现</th>
    <th align="left">运行</th>
  </tr>
  <tr>
    <td valign="top">
      1. 输入美的账号密码<br/>
      2. 登录云端 API，拉取设备列表与详情（ID、型号、SN8、品类）
    </td>
    <td valign="top">
      1. 按 <code>本地 → cloud_v1 → cloud_v2</code> 顺序探测<br/>
      2. 无映射的设备标记「待支持」<br/>
      3. 自动下载 Lua 与 App 插件包<br/>
      4. 获取本地设备 Token / Key（仅 V3）
    </td>
    <td valign="top">
      1. 本地：Lua 解析，推送驱动，按需轮询<br/>
      2. 云端：按间隔查询，控制走云端下发<br/>
      3. 云端统计独立 6 小时拉取<br/>
      4. 离线 / 恢复在线可通知
    </td>
  </tr>
</table>

**发现阶段细节**

- **本地**：局域网广播可发现设备、能下载对应 Lua，并完成一次初始化查询
- **cloud_v1**：本地不可达、账号内存在该设备且美居云端提供该型号 Lua
- **cloud_v2**：云端没有该型号 Lua 时改用 Thing 属性查询，账号内存在该设备且属性查询有响应

**运行阶段数据流**

```mermaid
flowchart LR
    D[美的设备] -->|TCP 6444 推送 / 轮询| L[Lua 协议解析]
    L --> CO[集成 Coordinator]
    CO --> E[HA 实体]
    CO -.云端兜底.-> M[美居云 API]
```

<h2 id="stats">📊 云端统计传感器</h2>

云端统计不受接入方式影响，只要集成里配置过美居账号，LAN 与云端设备都会创建。

| 设备类型 | 设备 | 统计指标 | 单位 |
| --- | --- | --- | --- |
| `0xB6` | 油烟机 | ✨ 风机清洁度、油盒清洁度、滤网清洁度 | % |
| `0xAC` | 空调 | ⚡ 昨日用电量、月度用电量、年度用电量 | kWh |
| `0xD9` | 复式洗衣机（已验证多筒机型） | ⚡ 每个筒位的今日 / 本周 / 月度用电量、💧 用水量 | kWh、L |
| `0xDB` | 滚筒洗衣机 | ⚡ 今日 / 本周 / 月度用电量、💧 用水量 | kWh、L |
| `0xE1` | 洗碗机 | ⚡ 今日 / 本周 / 月度 / 年度用电量、💧 用水量 | L、kWh |
| `0xE3` | 燃气热水器 | 💧 今日 / 月度用水量、🔥 用气量 | L、m³ |

> - 统计值来自美的云端，部分指标（例如空调当日用电量）需等云端结算后才会有数据，因此空调展示「昨日用电量」。
> - 油烟机仅开放清洁度类统计，云端暂未提供用电量接口。
> - 复式洗衣机仅对已验证支持云统计的多筒机型（三筒 13363、双筒 13368）提供统计，实体名带 `_l` / `_r`（三筒另有 `_b`）后缀区分左筒、右筒、下筒；其他型号不创建。

<h2 id="devices">📱 支持的设备</h2>

共 **41** 类设备，按品类分组，点击展开：

<details>
<summary><b>🧹 清洁电器</b>（1）</summary>

| 代码 | 设备类型 |
| --- | --- |
| `0xB8` | 扫地机器人 |

</details>

<details>
<summary><b>🍳 厨卫电器</b>（20）</summary>

| 代码 | 设备类型 |
| --- | --- |
| `0x26` | 浴霸 |
| `0x40` | 凉霸 |
| `0x5D` | 制冰机 |
| `0x9B` | 烤箱 |
| `0x9C` | 集成灶 |
| `0xB0` | 微波炉 |
| `0xB3` | 消毒柜 |
| `0xB6` | 油烟机 |
| `0xBF` | 微蒸烤一体机 |
| `0xC2` | 智能马桶 |
| `0xCA` | 多开门冰箱 |
| `0xCD` | 空气能热水器 |
| `0xE1` | 洗碗机 |
| `0xE2` | 电热水器 |
| `0xE3` | 燃气热水器 |
| `0xE6` | 壁挂炉 |
| `0xEA` | 电饭煲 |
| `0xEC` | 电压力锅 |
| `0xED` | 净饮机 / 净水机 / 管线机 / 软水机 / 前置过滤器 |
| `0xF1` | 破壁机 |

</details>

<details>
<summary><b>🌡️ 温控电器</b>（6）</summary>

| 代码 | 设备类型 |
| --- | --- |
| `0xAC` | 柜式 / 壁挂 / 中央空调、风管机、新风、迷你新风 |
| `0xCC` | WiFi 线控器（中央空调 / 风管机） |
| `0xCE` | 新风 |
| `0xCF` | 中央空调（水力） |
| `0xFA` | 风扇 |
| `0xFB` | 取暖器 |

</details>

<details>
<summary><b>📡 环境监测</b>（2）</summary>

| 代码 | 设备类型 |
| --- | --- |
| `0xAD` | 空气魔方（检测仪） |
| `0xBC` | 空气检测仪（温度 / 湿度 / CO₂ / PM2.5 / PM10） |

</details>

<details>
<summary><b>🌬️ 环境调控</b>（3）</summary>

| 代码 | 设备类型 |
| --- | --- |
| `0xA1` | 除湿机 |
| `0xFC` | 空气净化器 |
| `0xFD` | 加湿器 |

</details>

<details>
<summary><b>👕 洗护电器</b>（4）</summary>

| 代码 | 设备类型 |
| --- | --- |
| `0xD9` | 复式洗衣机（左右双筒 / 上下双筒 / 三筒） |
| `0xDA` | 波轮洗衣机 |
| `0xDB` | 滚筒洗衣机 |
| `0xDC` | 干衣机 |

</details>

<details>
<summary><b>💡 智能照明</b>（1）</summary>

| 代码 | 设备类型 |
| --- | --- |
| `0x13` | 智能灯 / 风扇灯 / 鱼缸灯 |

</details>

<details>
<summary><b>🏠 其他设备</b>（4）</summary>

| 代码 | 设备类型 |
| --- | --- |
| `0x14` | 电动窗帘 |
| `0x17` | 晾衣架 |
| `0x30` | 宠物喂食器 |
| `0x58` | 智能鱼缸（仅云端接入） |

</details>

> `0x58` 智能鱼缸走 Cloud V2 云端属性，不支持本地 TCP 控制，需在含云端的接入模式下添加。
>
> 其他类型正在适配中，欢迎贡献代码。

<h2 id="install">📦 安装</h2>

**环境要求**：Home Assistant ≥ 2025.12.4

### 一键安装（推荐）

[![打开您的 Home Assistant 实例并添加此 HACS 仓库。](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=Cyborg2017&repository=midea_smart_home&category=integration)

<details>
<summary><b>HACS 自定义仓库</b></summary>

1. 在 Home Assistant 中打开 **HACS**
2. 进入 **集成**
3. 点击右上角 **+** 按钮
4. 点击 **⚙️ 自定义存储库**（3 点菜单 > 自定义存储库）
5. 输入：`https://github.com/Cyborg2017/midea_smart_home`
6. 类别选择 **集成**
7. 点击 **添加**
8. 搜索 **Midea Smart Home** 并点击 **下载**

</details>

<details>
<summary><b>手动安装</b></summary>

1. 将 `custom_components/midea_smart_home` 目录复制到 Home Assistant 的 `custom_components` 文件夹
2. 重启 Home Assistant
3. 进入 **设置 > 设备与服务**
4. 点击 **添加集成**
5. 搜索 **Midea Smart Home**

</details>

<h2 id="options">⚙️ 集成选项</h2>

进入 **设置 > 设备与服务 > Midea Smart Home > 配置**，可执行：

| 选项 | 说明 |
| --- | --- |
| 添加设备（本地 / 自动 / 手动） | 本地方式仅扫描局域网；自动方式登录账号后按优先级探测；手动方式不联网，直接填写设备信息 |
| 更新账号 | 修改美的账号密码并重新拉取设备列表 |
| 同步云端 | 从云端刷新设备信息（名称、房间、型号等） |
| 备份配置 | 备份集成配置与设备映射 |
| 获取诊断 | 导出诊断信息，便于排查问题或提交 Issue |
| 清除缓存 | 清除 Lua 脚本与 JSON 缓存，重新从云端下载 |
| 配置轮询间隔时间 | 按设备设置本地轮询间隔（关闭 / 1s\~30s）、云端查询间隔（3s\~30s）、0xD9 双筒轮询间隔（1s\~5s） |
| 配置通知 | 设置设备离线、恢复在线是否发送通知 |
| 配置更新检查 | 关闭 / 12 小时 / 24 小时检查 GitHub Release |

<h2 id="troubleshooting">🩺 日志与排查</h2>

日志统一带模块前缀（如 `[cloud]`、`[device]`、`[coord]`），设备相关日志会带上设备名称（如 `[双筒洗衣机]`），便于过滤。排查问题时在 `configuration.yaml` 中开启调试日志：

```yaml
logger:
  default: warning
  logs:
    custom_components.midea_smart_home: debug
```

如需反馈问题，请附上「获取诊断」导出的文件与对应时间段日志。

<h2 id="docs">📚 文档与指南</h2>

| 文档 | 内容 |
| --- | --- |
| 📖 **[配置指南](docs/guides/SETUP_GUIDE.md)** | 集成安装、添加设备、选项功能与常见问题的图文教程 |
| 🤖 **[借助 AI 适配 / 调试设备指南](docs/guides/AI_DEVICE_GUIDE.md)** | 让「待支持」的新设备尽快可用，或排查实体缺失、数值异常、Lua 协议解析问题。内含数据链路说明、`device_mapping` 配置速查、CI 格式规则与提示词模板 |

<h2 id="feedback">💬 反馈与交流</h2>

- 🐛 **Bug / 新设备适配**：[提交 Issue](https://github.com/Cyborg2017/midea_smart_home/issues)
- ⭐ **觉得好用**：点一个 Star，让更多人发现这个项目
- 💬 **日常交流**：欢迎加入 QQ 群获取最新更新与帮助

<p align="center">
  <img src="docs/images/8.png" alt="加入QQ群" width="320">
</p>

<h2 id="credits">🙏 致谢</h2>

本项目参考 / 使用了以下项目的部分代码：

- [midea_auto_cloud](https://github.com/sususweet/midea_auto_cloud)
- [midea_ac_lan](https://github.com/wuwentao/midea_ac_lan)
- [midea-local](https://github.com/midea-lan/midea-local)

<p align="center">
  <img src="https://img.shields.io/github/contributors/Cyborg2017/midea_smart_home?style=flat-square&color=8957E5" alt="Contributors">
</p>

<h2 id="license">📄 许可</h2>

本项目采用 **MIT + No Capture License（MITNC-1.1）**，SPDX 标识 `LicenseRef-MITNC-1.1`，全文见 [LICENSE](LICENSE)。它是 source-available 许可，不属于 OSI 定义的开源许可：

- 对非受限方，使用、修改、分发、商用均不受限制；
- 不向「捕获型」AI 厂商（对研究施加不对称限制，或只对受邀群体开放前沿能力的机构）及其代理、托管方授予任何权利，禁止其抓取、训练、评测、蒸馏或以其他方式利用本项目（详见许可证第 2 节）。

在此之外，本项目的贡献政策是：不接受由 Anthropic 旗下 AI（Claude、Claude Code、Claude Agent SDK 及后续版本）生成或共同署名的 commit / PR，这类提交会被直接关闭。

其他 AI 编程助手（Trae、ChatGPT、Cursor 等）不受限制，但适配代码仍需遵守 [AI 适配指南](docs/guides/AI_DEVICE_GUIDE.md) 中的规则。

---

<p align="center"><sub>如果这个项目对你有帮助，欢迎点一个 ⭐ Star</sub></p>

<p align="center"><a href="#midea-smart-home">⬆ 回到顶部</a></p>
