# 为 Midea Smart Home 做贡献

感谢你愿意参与这个项目。Midea Smart Home 是 Home Assistant 的美的设备自定义集成，支持局域网直连、Cloud V1 和 Cloud V2 三种接入方式，目前覆盖 39 类设备、17 个实体平台。

本文档按仓库当前的实际结构、脚本和 CI 编写。提交代码前请先阅读「本地检查」和「提交规范」。

本项目面向中国大陆地区的美居（Midea China）账号与设备；非中国大陆区账号/设备不在支持范围内。

## 反馈问题

请先搜索已有 [Issue](https://github.com/Cyborg2017/midea_smart_home/issues)，确认没有重复后再新建。

新建 Issue 时请尽量提供：

- 设备类型码（如 `0xB8`）、设备型号、SN8
- 接入方式：LAN / Cloud V1 / Cloud V2
- Home Assistant 版本、集成版本
- 复现步骤、预期结果、实际结果
- 相关截图或实体状态
- debug 级别日志

开启集成日志：

```yaml
# configuration.yaml
logger:
  default: warning
  logs:
    custom_components.midea_smart_home: debug
```

修改后重启 Home Assistant，复现问题，再把日志中与 `midea_smart_home` 相关的部分贴到 Issue 中。

> 请勿在 Issue、日志或截图中暴露美的账号、密码、LAN token/key、云端 access token、`local_data*` 目录内容。日志中的 SN、设备 ID 可以做脱敏处理。

## 请求支持新设备

如果设备能被发现、通信正常，但实体显示「待支持」，说明缺少对应的 `device_mapping`。

请在 Issue 中提供：

- 设备类型码（例如 `0xB8`）
- 设备型号、SN8、云端返回的品类
- 接入方式，以及是 LAN 可发现还是只能走云端
- 初始化、查询、控制时的 debug 日志
- 如果方便，提供该型号的 Lua 协议或云端属性 JSON

新设备适配主要是在 `custom_components/midea_smart_home/device_mapping/` 下新增或补全映射文件，具体规则见下文。

## 开发环境

- Home Assistant 2025.12.4 及以上（见 `hacs.json`）
- Python 版本跟随 Home Assistant；仓库脚本和 CI 使用 Python 3.10 / 3.x
- 运行依赖：`lupa>=2.0`、`pycryptodome>=3.15.0`（见 `manifest.json`）

本地调试通常有两种方式：

1. 把仓库放到 Home Assistant 配置目录的 `custom_components/midea_smart_home` 下，重启 Home Assistant。
2. 通过 HACS 安装正式版本，或手动覆盖 `custom_components/midea_smart_home` 下的文件。

仓库目前没有单元测试目录。合并前以「脚本检查 + 真机验证」为准，涉及协议或映射的改动请在真实设备上验证读值和下发。

## 项目结构

```text
custom_components/midea_smart_home/
├── __init__.py              # 集成入口、服务注册
├── config_flow.py           # 配置流程
├── coordinator.py           # 数据协调器
├── entity.py                # 实体基类、entity_id/unique_id 生成
├── sensor.py                # sensor 平台
├── water_heater.py          # water_heater 平台
├── vacuum.py                # vacuum 平台
├── ...                      # 其他平台
├── services.py              # 服务实现
├── services.yaml            # 服务描述
├── manifest.json
├── icons.json
├── translations/
│   ├── en.json
│   └── zh-Hans.json
├── device_mapping/
│   ├── _common.py           # 平台、单位、设备类等统一导入
│   ├── T0xAC.py             # 按设备类型码命名的映射文件
│   └── ...
└── midea_lib/               # 协议、云端、Lua、发现、安全等底层实现

scripts/
├── format_code.py           # Python/Lua 代码格式化
├── sort_device_mapping.py   # 映射文件 Platform.* 排序
└── sort_translations.py     # 翻译与 icons 排序

.github/workflows/
├── validate.yml             # hassfest / HACS / code style
├── auto_version_bump.yml    # 维护者手动触发
├── auto_prerelease.yml      # 维护者手动触发
└── stale.yml                # Issue/PR 自动 stale
```

## 设备映射开发

### 文件命名与查找顺序

映射文件放在 `custom_components/midea_smart_home/device_mapping/`，文件名格式为 `T0xXX.py`，其中 `XX` 是设备类型码的十六进制大写形式，例如：

- `T0xB8.py`：扫地机器人
- `T0xE3.py`：燃气热水器
- `T0xAC.py`：空调

每个文件导出 `DEVICE_MAPPING` 字典。运行时按以下优先级选择映射：

1. 型号（`model`，会转成小写、非字母数字替换为 `_`，例如 `JSLQ27-M10S GT` → `jslq27_m10s_gt`）
2. SN8
3. `default_<category>`（品类中的 `-` 会替换为 `_`）
4. `default`

同一个 key 也可以是元组，用于让多个型号/SN8 共用一份映射。

### 基本结构

```python
from custom_components.midea_smart_home.device_mapping._common import *

DEVICE_MAPPING = {
    "default": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.SENSOR: {
                "temperature": {
                    "device_class": SensorDeviceClass.TEMPERATURE,
                    "unit_of_measurement": UnitOfTemperature.CELSIUS,
                    "state_class": SensorStateClass.MEASUREMENT,
                }
            }
        },
    },
    "511018ZV": {  # SN8 专属映射
        "rationale": ["off", "on"],
        "entities": {
            # 机型专属实体
        },
    },
}
```

### 编写规则

- 统一从 `_common.py` 导入 `Platform`、单位、设备类、精度等，不要在映射文件里重复定义类型常量。
- `entities` 下的平台顺序由 `scripts/sort_device_mapping.py` 固定，提交前让脚本处理，不要手动打乱。
- 实体 key 会参与生成 `entity_id` 和 `unique_id`。已经发布的映射不要随意改 key；改 key 会导致实体 ID 变化，历史统计和已有自动化可能失效。如果确实需要改变读取字段，先评估是否为 sensor 增加读取覆盖（例如 `status_key`），否则应把改 key 视为破坏性变更并在 PR 中说明。
- 原始字段和派生字段要分开命名。不要在 `calculate.get` 里写 `[temperature] = [temperature] / 2` 这种就地转换，否则部分上报或重复计算会把值反复换算。推荐：
  - 原始字段：`temperature`
  - 派生字段：`temperature_half`
  - `get`：`[temperature_half] <= float([temperature]) / 2`
  - `set`：`[temperature] <= int(float([temperature_half]) * 2)`
- `calculate.get` 只负责读方向，`calculate.set` 只负责写方向。`set` 会把实体侧字段编码成设备原始字段，并从下发指令中移除实体侧字段。`calculate` 仅用于 LAN / Cloud V1，Cloud V2 走 Thing 属性映射。
- `initial_query` / `polling_query` 的查询片段要和设备 Lua 的约定一致。需要指定查询类型时要显式写 `query_type`，不要只写 `{"parts"}` 或 `{"disturb"}`；部分 Lua 会默认回退成 `"work"`。
- 新增或修改映射后，至少验证：正常上报、部分上报、字段缺失、0 值、重复上报、目标值下发。

### 服务开发

服务由 `services.py` 实现，`services.yaml` 提供界面描述。新增服务时：

- 在 `services.yaml` 中为每个服务增加 `device_id` 字段和 device selector：

  ```yaml
  fields:
    device_id:
      name: Device
      description: Robot vacuum to send the command to.
      required: true
      selector:
        device:
          integration: midea_smart_home
  ```

- **不要**使用 `target.device` 过滤器：

  ```yaml
  # hassfest 会报错，不要这样写
  target:
    device:
      integration: midea_smart_home
  ```

- 在 `services.py` 的 schema 中接受 `device_id`，通过 `TargetSelection` / `async_extract_referenced_entity_ids` 解析目标设备，并兼容不同 Home Assistant 版本。
- 在 `__init__.py` 的 `async_setup_services` / `async_remove_services` 中注册和注销服务。
- 在 `translations/en.json` 与 `translations/zh-Hans.json` 的 `services` 下补充服务名、字段名和描述。

## 翻译与图标

- 翻译文件：`custom_components/midea_smart_home/translations/en.json`、`zh-Hans.json`
- 图标文件：`custom_components/midea_smart_home/icons.json`
- 新增实体或服务时，同步补充中英文翻译；实体显示名优先使用 `translation_key`。
- 使用 `scripts/sort_translations.py` 排序，脚本会保留 `data` / `data_description` 中值映射的顺序，不要手动调整这些顺序。

## 本地检查

提交前依次运行：

```bash
pip install pyflakes
python scripts/check_undefined_names.py
python scripts/format_code.py
python scripts/sort_device_mapping.py
python scripts/sort_translations.py
```

CI 会用 `--check` 模式校验，等价于：

```bash
python scripts/check_undefined_names.py
python scripts/format_code.py --check
python scripts/sort_device_mapping.py --check
python scripts/sort_translations.py --check
```

四个脚本的作用：

- `check_undefined_names.py`：用 pyflakes 检查未定义的名字（只报告 `UndefinedName`）。
- `format_code.py`：格式化 Python/Lua，统一 4 空格缩进、空行、行尾空格和文件末尾换行。
- `sort_device_mapping.py`：排序映射文件 `entities` 下的 `Platform.*`，并规范末尾逗号。
- `sort_translations.py`：按自然顺序排序翻译和图标 JSON。

未定义名字单独列为检查项，是因为它会造成整条配置条目失败，而现有 CI 抓不到：Home Assistant 运行在 Python 3.13 上，函数注解会在类体执行时求值，注解里少写一个 `from typing import Any` 就会让整个平台模块导入失败；`async_forward_entry_setups` 又是一次性转发全部平台，一个模块炸掉就会让集成下所有实体变为不可用。`format_code.py` 只处理空白，CI 也不做类型检查，所以这类问题只能靠静态检查兜住。之所以不能依赖运行时自测：Python 3.14 起注解改为惰性求值，同样的代码在本地导入时不报错，只有 3.13 上才会炸。

建议每次提交前都运行一次，避免 CI 因格式或排序失败。

## 提交规范

### 分支

- 从 `staging` 切出功能分支，不要直接在 `staging` 上开发。
- 一个 PR 只解决一个问题或实现一个功能，避免混合无关改动。
- 提交前把本地改动控制在本次任务范围内，不要顺手格式化无关文件。
- 不要提交 `__pycache__`、`.pyc`、`local_data*`、日志或凭据文件。

### Commit Message

格式：

```text
<type>(<scope>): <subject>

<body>

<footer>
```

- `type`：`feat`、`fix`、`docs`、`style`、`refactor`、`perf`、`test`、`chore`、`revert`
- `scope`：可选，建议写模块或设备类型，例如 `T0xB8`、`services`、`mapping`
- `subject`：祈使句、小写开头、结尾不加句号
- `body`：说明改了什么、为什么改；除 `docs` 外必填
- `footer`：可选，关联 Issue 或 PR

示例：

```text
feat(T0xB8): add robot vacuum map services

Add zone, virtual wall, edge and spot cleaning services with device
selector based targets.

Closes #123
```

```text
fix(services): support HA target helper API change

Home Assistant moved async_extract_referenced_entity_ids to
homeassistant.helpers.target. Keep the legacy import as a fallback.
```

## CI

`.github/workflows/validate.yml` 在 push、PR 和每日定时任务中运行：

- **hassfest**：Home Assistant 集成规范校验
- **HACS**：HACS 集成结构校验
- **Code Style**：运行三个脚本的 `--check` 模式

`auto_version_bump.yml` 和 `auto_prerelease.yml` 由维护者手动触发，负责版本号和预发布，请不要手动修改 `manifest.json` 的版本号来替代发布流程。

`stale.yml` 会将 7 天无活动的 Issue/PR 标记为 stale，再过 3 天自动关闭；维护者可通过 `no-stale` 标签豁免。

## 代码风格与兼容性

- 遵循 [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)。
- 使用 4 空格缩进；提交前运行 `format_code.py`。
- 新代码注释使用英文；中文文档中英文混排时，中英文之间加空格。
- 提及 Home Assistant 时统一写「Home Assistant」，变量名可用 `hass` / `hass_xxx`。
- 保持对旧版 Home Assistant 的兼容。遇到被移动或改签名的 helper，优先用 `try/except ImportError` 做兼容，而不是直接要求用户升级。
- 不要在事件循环中执行阻塞导入或阻塞 I/O；自定义集成加载较慢时，HA 会记录 `Detected blocking call` 警告。
- 设备命名参考 README：Air Conditioner（0xAC）、Robot Vacuum（0xB8）、Water Heater（0xE2）、Range Hood（0xB6）等。

## 支持的设备

设备类型、接入方式和完整列表统一维护在 [README 的「支持的设备」章节](README.md#devices)。当前覆盖 39 类设备、17 个实体平台。

新增或修改设备映射前，先确认该型号在 README 中的类型码和接入方式；如果 README 还没有记录，请在同一个 PR 中同步更新 README。

## 调试工具

- `scripts/midea_map_probe.py`：只读的云端地图探测脚本，会登录美居、查找 0xB8、请求地图接口并把结果保存到临时目录。凭据通过环境变量 `MIDEA_ACCOUNT` / `MIDEA_PASSWORD` 传入，不要把账号密码写进脚本或提交到仓库。
- 局域网调试时请注意：不同型号的 TCP 端口可能不同，默认端口见 `midea_lib`；不要假设所有设备都用同一个端口。

## 许可

本项目采用 **MIT + No Capture License（MITNC-1.1）**，SPDX 标识 `LicenseRef-MITNC-1.1`，全文见 [LICENSE](LICENSE)。该许可允许自由使用、修改与分发，但不向「捕获型」AI 厂商及其代理、托管方授予任何权利（详见许可证第 2 节）。

在许可证之外，本项目的贡献政策是：不接受由 Anthropic 旗下 AI（Claude、Claude Code、Claude Agent SDK 及后续版本）生成或共同署名的 commit / PR，这类提交不视为本项目的 Contribution，维护者可直接关闭而不做审查。

参与贡献即表示你同意你的代码以该许可证授权。使用其他 AI 编程助手时，请确认其输出不含 Anthropic 模型生成的内容。
